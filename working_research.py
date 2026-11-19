"""Fetch original manufacturer files once. Ordinary catalogue builds work offline."""
import argparse
from io import BytesIO
from pathlib import Path
from tempfile import NamedTemporaryFile

import requests
from PIL import Image

from working_populate import build_oomp_id, get_options


def main(**kwargs):
    refresh = kwargs.get("refresh", False)
    source_root = Path(kwargs.get("source_root", "source_file/research"))
    timeout = kwargs.get("timeout", 30)
    part_filter = kwargs.get("part_filter", "")

    for option in get_options(**kwargs):
        folder = source_root / build_oomp_id(option)
        if part_filter not in folder.name:
            continue
        for filename, asset in option.get("assets", {}).items():
            path = folder / filename
            if path.is_file() and not refresh:
                continue
            response = requests.get(asset["url"], timeout=timeout)
            response.raise_for_status()
            data = response.content
            if path.suffix == ".pdf":
                if not data.startswith(b"%PDF-"):
                    raise ValueError(f"Expected a PDF from {asset['url']}")
            elif path.suffix in (".png", ".jpg"):
                with Image.open(BytesIO(data)) as picture:
                    if picture.format != Image.registered_extensions()[path.suffix]:
                        raise ValueError(f"Unexpected image format for {path}")
                    picture.verify()

            path.parent.mkdir(parents=True, exist_ok=True)
            with NamedTemporaryFile(dir=folder, delete=False) as temporary:
                temporary.write(data)
            Path(temporary.name).replace(path)
            print(path)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", help="Replace cached originals.")
    parser.add_argument("--filter", dest="part_filter", default="", help="Part ID substring.")
    main(**vars(parser.parse_args()))
