"""Materialize the catalogue with the shared OOMP identifiers and taxonomy fields."""
import shutil
from pathlib import Path

import oomp
import yaml
from working_populate import set_envelope_details, set_fan_details, set_mother_board_details


def main(**kwargs):
    source_root = Path(kwargs.get("source_root", "parts_source"))
    parts_root = Path(kwargs.get("parts_root", "parts"))
    research_root = Path(kwargs.get("research_root", "source_file/research"))
    part_filter = kwargs.get("part_filter", "")

    for path in sorted(source_root.glob("*/working.yaml")):
        part_id = path.parent.name
        if part_filter not in part_id:
            continue
        source = yaml.safe_load(path.read_text(encoding="utf-8"))
        folder = parts_root / part_id
        manual = folder / "working_manual.yaml"
        if manual.is_file():
            overrides = yaml.safe_load(manual.read_text(encoding="utf-8")) or {}
            for key, value in overrides.items():
                if isinstance(value, dict) and isinstance(source.get(key), dict):
                    source[key].update(value)
                else:
                    source[key] = value
            if source.get("fan_dimensions") and overrides.keys() & {"fan_dimensions", "run_scad", "run_solidcraft"}:
                set_fan_details(option=source, part_id=part_id)
            elif source.get("mother_board_dimensions") and overrides.keys() & {"mother_board_dimensions", "run_scad", "run_solidcraft"}:
                set_mother_board_details(option=source, part_id=part_id)
            elif source.get("envelope") and overrides.keys() & {"envelope", "run_scad", "run_solidcraft"}:
                set_envelope_details(option=source, part_id=part_id)

        part = oomp.add_part(**source, make_files=False)
        if part["id"] != part_id:
            raise ValueError(f"Taxonomy and source directory disagree at {path}")

        part.pop("make_files", None)
        # The shared library's default links point to the legacy aggregate repo.
        part.pop("link_github", None)
        part["link_main"] = next(iter(source.get("sources", {}).values()), "")
        part["link_redirect"] = part["link_main"]
        part["directory"] = folder.as_posix()
        part["name_proper"] = source.get("display_name", part["name"])
        part["name_space"] = part["name"]
        folder.mkdir(parents=True, exist_ok=True)
        for filename in source.get("assets", {}):
            original = research_root / part_id / filename
            if not original.is_file():
                raise FileNotFoundError(f"Missing {original}. Fetch originals with python working_research.py")
            if filename in ("image.png", "image.jpg"):
                shutil.copyfile(original, folder / filename)

        with (folder / "working.yaml").open("w", encoding="utf-8") as handle:
            yaml.safe_dump(part, handle, allow_unicode=True, sort_keys=False)
        print(f"Materialized {part_id}")


if __name__ == "__main__":
    main()
