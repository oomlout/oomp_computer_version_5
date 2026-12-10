"""Render stock labels and refresh the computer catalogue after the asset stages."""
from pathlib import Path

from jinja2 import Environment, FileSystemLoader
import yaml

import action_documentation


def main(**kwargs):
    parts_root = Path(kwargs.get("parts_root", "parts"))
    template_root = kwargs.get("template_root", "source_file/template_jinja")
    part_filter = kwargs.get("part_filter", "")
    images = kwargs.get("images", kwargs.get("generate_stl", False))
    environment = Environment(loader=FileSystemLoader(template_root), autoescape=True)
    label = environment.get_template("template_jinja_label_oomlout_76_2_mm_50_8_mm/working.svg.j2")
    for path in sorted(parts_root.glob("*/working.yaml")):
        if part_filter not in path.parent.name:
            continue
        part = yaml.safe_load(path.read_text(encoding="utf-8"))
        label_fields = dict(part)
        label_fields["name_no_class"] = part.get("display_name", part["name"])
        (path.parent / "label_oomp.svg").write_text(label.render(p=label_fields), encoding="utf-8")
    kwargs["images"] = images
    action_documentation.main(**kwargs)


if __name__ == "__main__":
    main()
