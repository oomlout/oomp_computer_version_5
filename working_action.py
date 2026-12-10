"""Render a catalogue page and the stock OOMP label from materialized YAML."""
from pathlib import Path

from jinja2 import Environment, FileSystemLoader
import yaml


def main(**kwargs):
    parts_root = Path(kwargs.get("parts_root", "parts"))
    template_root = kwargs.get("template_root", "source_file/template_jinja")
    part_filter = kwargs.get("part_filter", "")
    environment = Environment(loader=FileSystemLoader(template_root), autoescape=True)
    label = environment.get_template("template_jinja_label_oomlout_76_2_mm_50_8_mm/working.svg.j2")
    page = environment.get_template("computer_part.md.j2")

    for path in sorted(parts_root.glob("*/working.yaml")):
        if part_filter not in path.parent.name:
            continue
        part = yaml.safe_load(path.read_text(encoding="utf-8"))
        folder = path.parent
        files = [item.name for item in folder.iterdir()]
        label_fields = dict(part)
        label_fields["name_no_class"] = part.get("display_name", part["name"])
        (folder / "label_oomp.svg").write_text(label.render(p=label_fields), encoding="utf-8")
        (folder / "README.md").write_text(page.render(p=part, files=files).strip() + "\n", encoding="utf-8")

    index = ["# Computer parts", ""]
    fans = []
    other_parts = []
    for page_path in sorted(parts_root.glob("*/README.md")):
        with page_path.open(encoding="utf-8") as handle:
            title = handle.readline().removeprefix("# ").strip()
        link = f"[{title}]({page_path.parent.name}/README.md)"
        data_path = page_path.with_name("working.yaml")
        part = (yaml.safe_load(data_path.read_text(encoding="utf-8")) or {}) if data_path.is_file() else {}
        fan = part.get("fan_dimensions")
        if fan:
            fans.append((fan["size_mm"], link, fan["hole_pitch_mm"], fan["thickness_mm"]))
        else:
            other_parts.append(f"- {link}")
    if fans:
        index.extend([
            "## Square case fans", "",
            "| Fan | Hole centres (mm) | Frame thickness (mm) |",
            "| --- | ---: | ---: |",
        ])
        for _, link, pitch, thickness in sorted(fans):
            index.append(f"| {link} | {pitch:g} × {pitch:g} | {thickness:g} |")
        index.extend(["", "## Other computer parts", ""])
    index.extend(other_parts)
    parts_root.mkdir(parents=True, exist_ok=True)
    (parts_root / "README.md").write_text("\n".join(index) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
