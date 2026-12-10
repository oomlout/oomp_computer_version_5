"""Build presentation sheets, raster drawings and thumbnails from the canonical files."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

from PIL import Image
import trimesh
import yaml


def main(**kwargs):
    root = Path(kwargs.get("root", Path(__file__).resolve().parent))
    parts_root = Path(kwargs.get("parts_root", root / "parts"))
    part_filter = kwargs.get("part_filter", "")
    scripts = Path(kwargs.get("oobb_root", root.parent / "oomlout_oobb_version_5")) / "presentation/scripts"
    cache = root / "build" / "documentation-images"
    inkscape = kwargs.get("inkscape") or shutil.which("inkscape.com") or "inkscape"
    thumbnail_size = kwargs.get("thumbnail_size", 480)
    export_env = os.environ.copy()
    # Cairo treats a zero epoch as the current time. A fixed positive epoch
    # keeps repeated exports of the same page byte-for-byte reproducible.
    export_env.setdefault("SOURCE_DATE_EPOCH", "946684800")

    folders = [path.parent for path in sorted(parts_root.glob("*/working.yaml"))
               if part_filter in path.parent.name]
    meshes = [folder for folder in folders if (folder / "3dpr.stl").is_file()]
    if meshes:
        spec = importlib.util.spec_from_file_location("oobb_catalogue_images", scripts / "catalogue.py")
        catalogue = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(catalogue)
        worker = scripts / "render_catalogue.py"
        renderer_hash = catalogue.sha(worker)
        jobs = []
        views_by_folder = {}
        for folder in meshes:
            mesh = folder / "3dpr.stl"
            key = hashlib.sha256((catalogue.sha(mesh) + renderer_hash).encode()).hexdigest()
            views = cache / key
            views_by_folder[folder] = views
            if not (views / "angle.png").is_file() or not (views / "top.png").is_file():
                views.mkdir(parents=True, exist_ok=True)
                jobs.append({
                    "source": str(mesh.resolve()),
                    "key": key,
                    "directory": str(views.resolve()),
                })
        if jobs:
            with TemporaryDirectory(dir=cache) as staging:
                manifest = Path(staging) / "jobs.json"
                manifest.write_text(json.dumps(jobs), encoding="utf-8")
                subprocess.run([catalogue.find_blender(kwargs.get("blender")), "--background",
                                "--python-exit-code", "1", "--python", str(worker), "--", str(manifest)], check=True)
        for folder in meshes:
            data = yaml.safe_load((folder / "working.yaml").read_text(encoding="utf-8"))
            dimensions = trimesh.load_mesh(folder / "3dpr.stl").extents.round(3)
            catalogue.sheet(views_by_folder[folder], folder / "3dpr_presentation.png",
                            data.get("display_name") or data["name"], dimensions)

    for folder in folders:
        for stem in ("working_svg", "label_oomp"):
            source = folder / f"{stem}.svg"
            if source.is_file():
                if stem == "working_svg":
                    with TemporaryDirectory(dir=folder) as staging:
                        pdf = Path(staging) / "working_svg.pdf"
                        subprocess.run([inkscape, str(source), "--export-area-page", f"--export-filename={pdf}"],
                                       check=True, env=export_env)
                        pdf.replace(folder / pdf.name)
                target = folder / f"{stem}.png"
                subprocess.run([inkscape, str(source), "--export-width=1200", "--export-background=white",
                                "--export-background-opacity=1", f"--export-filename={target}"], check=True)
        for name in ("image.jpg", "image.png", "3dpr_presentation.png", "label_oomp.png"):
            source = folder / name
            if source.is_file():
                with Image.open(source) as picture:
                    picture.thumbnail((thumbnail_size, thumbnail_size), Image.Resampling.LANCZOS)
                    picture.save(folder / "preview_480.png", optimize=True)
                break
    print(f"Prepared images for {len(folders)} records including {len(meshes)} model sheets.")


if __name__ == "__main__":
    main()
