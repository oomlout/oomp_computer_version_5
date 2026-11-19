"""Collect family declarations and write the standard parts_source records."""
import re
from pathlib import Path

import yaml
from oomp_populate_helper import build_oomp_id, write_extras

import working_populate_charge
import working_populate_network
import working_oomp_populate_extra_detail


def get_options(**kwargs):
    classification = kwargs.get("classification", "computer")
    manual_path = Path(kwargs.get("manual_path", "working_manual.yaml"))

    options = []
    options.extend(working_populate_charge.main(**kwargs))
    options.extend(working_populate_network.main(**kwargs))
    if manual_path.is_file():
        manual = yaml.safe_load(manual_path.read_text(encoding="utf-8")) or {}
        options.extend(manual.get("options", []))

    seen = set()
    for option in options:
        option["taxonomy_1"] = classification
        option["taxonomy_2"] = option["family"]
        option["taxonomy_3"] = option["device_type"]
        option["taxonomy_4"] = option.get("variant_slug", "")
        option["taxonomy_14"] = option["manufacturer"]
        option["taxonomy_15"] = option["part_number"]
        working_oomp_populate_extra_detail.main(extras=[option], **kwargs)
        for level in range(1, 16):
            value = option.get(f"taxonomy_{level}", "")
            if value and not re.fullmatch(r"[a-z0-9]+(?:_[a-z0-9]+)*", value):
                raise ValueError(f"Use a lowercase underscore slug for taxonomy_{level}: {value!r}")
        part_id = build_oomp_id(option)
        if part_id in seen:
            raise ValueError(f"Duplicate computer part: {part_id}")
        seen.add(part_id)

        if option.get("envelope"):
            set_envelope_details(option=option, part_id=part_id)

    return options


def set_envelope_details(**kwargs):
    option = kwargs["option"]
    part_id = kwargs["part_id"]
    envelope = option["envelope"]
    resolution = kwargs.get("resolution", 128)
    if envelope["shape"] not in ("rectangular", "round"):
        raise ValueError(f"Unknown envelope shape for {part_id}")
    for axis in ("width_mm", "depth_mm", "height_mm"):
        if envelope[axis] <= 0:
            raise ValueError(f"{part_id} needs a positive {axis}")
    if envelope["shape"] == "round" and envelope["width_mm"] != envelope["depth_mm"]:
        raise ValueError(f"{part_id} needs equal width and depth for a circular footprint")
    option["oobb_type"] = "device_envelope"
    option["oobb_details"] = {
        "oobb_type": option["oobb_type"],
        "oobb_name": "device_envelope",
        "envelope": dict(envelope),
        "resolution": resolution,
        "run_scad": option.get("run_scad", True),
        "run_solidcraft": option.get("run_solidcraft", "working_scad"),
    }


def main(**kwargs):
    part_filter = kwargs.get("part_filter", "")
    options = get_options(**kwargs)
    if part_filter:
        options = [option for option in options if part_filter in build_oomp_id(option)]
    write_extras(options)
    print(f"Populated {len(options)} computer parts in parts_source.")


if __name__ == "__main__":
    main()
