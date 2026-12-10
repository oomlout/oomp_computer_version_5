"""Refresh the catalogue, index and canonical pages using local OOMP records."""
import argparse
from collections import defaultdict
import json
import re
from pathlib import Path

from jinja2 import Environment, FileSystemLoader
import yaml

from oomp_documentation import link, managed, text
from working_dimensions import dimension, dimensions, housing_dimension


def main(**kwargs):
    root = Path(kwargs.get("root", Path(__file__).resolve().parent))
    parts_root = Path(kwargs.get("parts_root", root / "parts"))
    part_filter = kwargs.get("part_filter", "")
    images = kwargs.get("images", False)
    template_root = kwargs.get("template_root", root / "source_file/template_jinja")
    config = json.loads((root / "documentation.json").read_text(encoding="utf-8"))
    if images:
        import working_images
        working_images.main(**kwargs)

    env = Environment(loader=FileSystemLoader(template_root), autoescape=False,
                      trim_blocks=True, lstrip_blocks=True, keep_trailing_newline=True)
    env.filters["cell"] = text
    env.filters["dimension"] = dimension
    env.filters["housing_dimension"] = housing_dimension
    env.globals["dimensions"] = dimensions
    template = env.get_template("computer_part.md.j2")
    records = []
    groups = defaultdict(list)
    for source in sorted(parts_root.glob("*/working.yaml")):
        folder = source.parent
        metadata = source.read_text(encoding="utf-8")
        part = yaml.safe_load(metadata)
        if part["id"] != folder.name:
            raise ValueError(f"Catalogue ID differs from folder at {source}")
        title = config["titles"].get(folder.name) or part.get("display_name") or part["name"]
        group_key = part.get("device_type") or part["taxonomy_3"]
        group = config["groups"].get(group_key, group_key.replace("_", " ").title())
        files = {path.name for path in folder.iterdir() if path.is_file()}
        preview = ""
        caption = ""
        for filename in ("image.jpg", "image.png", "3dpr_presentation.png", "label_oomp.svg"):
            if filename in files:
                preview = filename
                caption = part.get("assets", {}).get(filename, {}).get("title", "")
                if filename == "3dpr_presentation.png":
                    caption = "Nominal CAD model, angled and top views"
                elif filename == "label_oomp.svg":
                    caption = "OOMP inventory label"
                break
        record = {
            "folder": folder,
            "title": title,
            "group": group,
            "preview": preview,
            "caption": caption,
            "thumbnail": "preview_480.png" if "preview_480.png" in files else preview,
            "fan": part.get("fan_dimensions", {}),
            "drawing_pdf": "working_svg.pdf" in files,
        }
        records.append(record)
        groups[group].append(record)
        if part_filter in folder.name:
            fence = "`" * max(3, max((len(s) + 1 for s in re.findall(r"`+", metadata)), default=3))
            body = template.render(p=part, r=record, files=files, metadata=metadata.rstrip(), fence=fence)
            managed(folder / "README.md", body)
    for entries in groups.values():
        entries.sort(key=lambda r: (r["fan"].get("size_mm", 0), r["title"].casefold()))

    index = parts_root / "README.md"
    lines = ["# Computer parts", "", "[Catalogue overview](../README.md)", ""]
    overview = root / "README.md"
    root_lines = [f'# {config["title"]}', "", "## Summary", "", config["summary"], ""]
    hero = next((r for r in records if r["folder"].name == config["representative"]), None)
    if hero and hero["preview"]:
        root_lines.extend([
            f'[![{text(hero["title"])}]({link(hero["folder"] / hero["thumbnail"], overview)})]'
            f'({link(hero["folder"] / hero["preview"], overview)})',
            "", f'{hero["caption"]}. [Open the {text(hero["title"])} record]({link(hero["folder"] / "README.md", overview)}).', "",
        ])
    root_lines.extend([
        "## Details", "",
        "Each record carries its full OOMP ID. Dimensioned records include a printable PDF, an editable SVG and downloadable models. "
        "The network and charging records also link the original manufacturer documents or images.", "",
        "[OOMP base directory](https://github.com/oomlout/oomlout_oomp_version_5) · "
        "[Generator and maintenance guide](README_GENERATOR.md)", "",
        "## Parts", "", f"[Browse all {len(records)} records](parts/README.md).", "",
        "| Family | Records |", "| --- | ---: |",
    ])
    for group, entries in sorted(groups.items()):
        anchor = group.lower().replace(" ", "-")
        root_lines.append(f"| [{text(group)}](parts/README.md#{anchor}) | {len(entries)} |")
        lines.extend([f"## {group}", ""])
        fans = all(r["fan"] for r in entries)
        drawings = any(r["drawing_pdf"] for r in entries)
        header = "| Part | Preview |"
        divider = "| --- | --- |"
        if fans:
            header += " Hole centres (mm) | Frame thickness (mm) |"
            divider += " ---: | ---: |"
        if drawings:
            header += " Dimension drawing |"
            divider += " --- |"
        lines.extend([header, divider])
        for r in entries:
            target = link(r["folder"] / "README.md", index)
            picture = ""
            if r["preview"]:
                thumb = link(r["folder"] / r["thumbnail"], index)
                picture = f'[<img src="{thumb}" width="145" alt="{text(r["caption"])}">]({target})'
            row = f'| [{text(r["title"])}]({target}) | {picture} |'
            if fans:
                pitch = r["fan"]["hole_pitch_mm"]
                row += f' {pitch:g} × {pitch:g} | {r["fan"]["thickness_mm"]:g} |'
            if drawings:
                row += f' [PDF]({link(r["folder"] / "working_svg.pdf", index)}) |' if r["drawing_pdf"] else " — |"
            lines.append(row)
        lines.append("")
    root_lines.extend(["", "## Assembly", "",
                       "For a fan or motherboard, compare its hole-centre drawing with the chassis. "
                       "For purchased equipment, match the model and hardware revision on the unit to its part page. "
                       "The page links installation material where the catalogue has a source."])
    managed(index, "\n".join(lines))
    managed(overview, "\n".join(root_lines))
    print(f"Indexed {len(records)} computer records across {len(groups)} families.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--images", action="store_true", help="Rebuild drawing PDFs, image sheets and PNG previews first.")
    parser.add_argument("--filter", dest="part_filter", default="", help="Part ID substring.")
    main(**vars(parser.parse_args()))
