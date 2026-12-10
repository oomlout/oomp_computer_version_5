"""Computer components. Append one option dictionary per catalogue identity."""
import copy


def fan_option(**kwargs):
    family = kwargs.get("family", "component")
    size_mm = kwargs["size_mm"]
    thickness_mm = kwargs.get("thickness_mm", 25)
    hole_pitch_mm = kwargs["hole_pitch_mm"]
    hole_diameter_mm = kwargs.get("hole_diameter_mm", 4.3)
    opening_diameter_mm = kwargs["opening_diameter_mm"]
    reference_model = kwargs["reference_model"]
    source_url = kwargs["source_url"]
    source_checked = kwargs.get("source_checked", "2026-12-10")
    return {
        "family": family,
        "device_type": "fan",
        "variant_slug_1": f"{size_mm}_mm",
        "manufacturer": "",
        "part_number": "",
        "display_name": f"{size_mm} mm square case fan",
        "variant": "Generic square axial PC fan",
        "fan_dimensions": {
            "size_mm": size_mm,
            "thickness_mm": thickness_mm,
            "hole_pitch_mm": hole_pitch_mm,
            "hole_diameter_mm": hole_diameter_mm,
            "opening_diameter_mm": opening_diameter_mm,
        },
        "source_checked": source_checked,
        "sources": {f"Noctua {reference_model}, mechanical specifications and drawing (page 2)": source_url},
        "research_notes": [
            "Reference dimensions are nominal for the bare square frame. Fan thickness, corner details and mounting hardware can vary by supplier.",
            "The circular opening, hub and impeller are simplified for layout. Cable, connector and anti-vibration pads are omitted.",
        ],
    }


def micro_atx_mother_board(**kwargs):
    family = kwargs.get("family", "component")
    width_mm = kwargs.get("width_mm", 243.84)
    depth_mm = kwargs.get("depth_mm", 243.84)
    thickness_mm = kwargs.get("thickness_mm", 1.57)
    hole_diameter_mm = kwargs.get("hole_diameter_mm", 3.96)
    source_url = kwargs.get("source_url", "https://xdevs.com/doc/_PC_HW/Form_factors/matxspe1.2.pdf#page=12")
    source_checked = kwargs.get("source_checked", "2026-12-10")
    # Figure 3 uses hole B as its datum. Convert to left and rear board edges
    # using the 34.29 mm and 10.16 mm offsets shown in the same drawing.
    ddict_mounts = []
    ddict_mounts.append({"label": "B", "x_from_left_mm": 34.29, "y_from_rear_mm": 10.16})
    ddict_mounts.append({"label": "C", "x_from_left_mm": 80.01, "y_from_rear_mm": 10.16})
    ddict_mounts.append({"label": "F", "x_from_left_mm": 237.49, "y_from_rear_mm": 33.02})
    ddict_mounts.append({"label": "H", "x_from_left_mm": 80.01, "y_from_rear_mm": 165.10})
    ddict_mounts.append({"label": "J", "x_from_left_mm": 237.49, "y_from_rear_mm": 165.10})
    ddict_mounts.append({"label": "L", "x_from_left_mm": 80.01, "y_from_rear_mm": 237.49})
    ddict_mounts.append({"label": "M", "x_from_left_mm": 237.49, "y_from_rear_mm": 237.49})
    ddict_mounts.append({"label": "R", "x_from_left_mm": 13.97, "y_from_rear_mm": 165.10})
    ddict_mounts.append({"label": "S", "x_from_left_mm": 34.29, "y_from_rear_mm": 165.10})
    return {
        "family": family,
        "device_type": "mother_board",
        "variant_slug_1": "micro_atx",
        "manufacturer": "",
        "part_number": "",
        "display_name": "MicroATX motherboard",
        "variant": "Generic full-size MicroATX PCB",
        "mother_board_dimensions": {
            "width_mm": width_mm,
            "depth_mm": depth_mm,
            "thickness_mm": thickness_mm,
            "hole_diameter_mm": hole_diameter_mm,
            "mounts": ddict_mounts,
        },
        "source_checked": source_checked,
        "sources": {"microATX Motherboard Interface Specification v1.2, Figures 2 and 3": source_url},
        "research_notes": [
            "Figure 3 gives a 9.600-inch square outline and nine chassis mounting centres. Dimensions are recorded in millimetres from the left and rear PCB edges in the top view.",
            "The 1.57 mm PCB thickness is the typical value assumed by the specification. The model represents the bare PCB and its mounting holes.",
            "The drawing shows all nine chassis mounting positions. Use standoffs only where the actual PCB has matching holes. Full-width boards require R and may also have S, while narrower boards require S of those two locations.",
        ],
    }


def main(**kwargs):
    family = kwargs.get("component_family", "component")
    ddict_parts = []


    #case
    if True:
        option = {}
        option["family"] = family
        option["device_type"] = "case"
        option["variant_slug_1"] = "atx_mid_tower"
        option["manufacturer"] = ""
        option["part_number"] = ""
        ddict_parts.append(copy.deepcopy(option))

        option = {}
        option["family"] = family
        option["device_type"] = "case"
        option["variant_slug_1"] = "atx_mid_tower"
        option["manufacturer"] = "nzxt"
        option["part_number"] = "ca_h500b_w1"
        ddict_parts.append(copy.deepcopy(option))

    ddict_parts.append(fan_option(
        family=family,
        size_mm=40,
        thickness_mm=10,
        hole_pitch_mm=32,
        opening_diameter_mm=36,
        reference_model="NF-A4x10 FLX",
        source_url="https://cdn.noctua.at/media/26bc7ca5/Noctua%20NF-A4x10%20FLX%20Specification.pdf#page=2",
    ))
    ddict_parts.append(fan_option(
        family=family,
        size_mm=60,
        hole_pitch_mm=50,
        opening_diameter_mm=55,
        reference_model="NF-A6x25 FLX",
        source_url="https://cdn.noctua.at/media/67bd8681/5417d575-00ef-4c60-a2d4-f9a38c038abb/Noctua%20NF-A6x25%20FLX%20Specification.pdf#page=2",
    ))
    ddict_parts.append(fan_option(
        family=family,
        size_mm=80,
        hole_pitch_mm=71.5,
        opening_diameter_mm=74,
        reference_model="NF-A8 PWM",
        source_url="https://cdn.noctua.at/media/800cb82a/Noctua%20NF-A8%20PWM%20Specification.pdf#page=2",
    ))
    ddict_parts.append(fan_option(
        family=family,
        size_mm=92,
        hole_pitch_mm=82.5,
        opening_diameter_mm=86,
        reference_model="NF-A9 5V",
        source_url="https://cdn.noctua.at/media/189ab891/Noctua%20NF-A9%205V%20Specification.pdf#page=2",
    ))
    ddict_parts.append(fan_option(
        family=family,
        size_mm=120,
        hole_pitch_mm=105,
        opening_diameter_mm=114,
        reference_model="NF-A12x25 PWM",
        source_url="https://cdn.noctua.at/media/72046e88/Noctua%20NF-A12x25%20PWM%20Specification.pdf#page=2",
    ))
    ddict_parts.append(fan_option(
        family=family,
        size_mm=140,
        hole_pitch_mm=124.5,
        opening_diameter_mm=134,
        reference_model="NF-A14x25 G2 PWM",
        source_url="https://cdn.noctua.at/media/56b5552c/Noctua%20NF-A14x25%20G2%20PWM%20Specification.pdf#page=2",
    ))

    #hard drive
    if True:
        option = {}
        option["family"] = family
        option["device_type"] = "hard_drive"
        option["variant_slug_1"] = "2_5_inch"
        option["manufacturer"] = ""
        option["part_number"] = ""
        ddict_parts.append(copy.deepcopy(option))

        option = {}
        option["family"] = family
        option["device_type"] = "hard_drive"
        option["variant_slug_1"] = "3_5_inch"
        option["manufacturer"] = ""
        option["part_number"] = ""
        ddict_parts.append(copy.deepcopy(option))

    #mother board
    if True:
        option = {}
        option["family"] = family
        option["device_type"] = "mother_board"
        option["variant_slug_1"] = "atx"
        option["manufacturer"] = ""
        option["part_number"] = ""
        ddict_parts.append(copy.deepcopy(option))

        ddict_parts.append(micro_atx_mother_board(family=family))

    return ddict_parts
