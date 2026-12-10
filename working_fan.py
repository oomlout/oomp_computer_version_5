"""Simplified square axial fan for mechanical layout and mounting checks."""
import copy
import math


def draw(thing, **kwargs):
    oobb = kwargs["oobb"]
    fan = kwargs["fan_dimensions"]
    pos = kwargs.get("pos", [0, 0, 0])
    overhang = kwargs.get("overhang", True)
    cut_overlap_mm = kwargs.get("cut_overlap_mm", 0.1)
    hub_fraction = kwargs.get("hub_fraction", 0.37)
    blade_count = kwargs.get("blade_count", 7)
    blade_width_fraction = kwargs.get("blade_width_fraction", 0.21)
    blade_sweep_deg = kwargs.get("blade_sweep_deg", 25)
    size = fan["size_mm"]
    thickness = fan["thickness_mm"]
    opening_radius = fan["opening_diameter_mm"] / 2
    corner = fan["hole_pitch_mm"] / 2
    support_width = max(2, size * 0.035)
    support_height = min(3, thickness * 0.2)
    hub_radius = opening_radius * hub_fraction
    support_z = thickness * 0.025
    hub_z = 2 * support_z

    # Subtract the shroud opening before adding the hub and its supports.
    frame = oobb.get_default_thing(type="fan_frame")
    oobb.append_full(frame, type="p", shape="oobb_cube", size=[size, size, thickness],
                     pos=[0, 0, 0], zz="bottom", overhang=overhang)
    oobb.append_full(frame, type="n", shape="oobb_hole", radius=opening_radius,
                     depth=thickness + 2 * cut_overlap_mm,
                     pos=[0, 0, -cut_overlap_mm], overhang=overhang)

    rotor = oobb.get_default_thing(type="fan_rotor")
    oobb.append_full(rotor, type="p", shape="oobb_cylinder", radius=hub_radius,
                     depth=thickness * 0.8 - hub_z, pos=[0, 0, hub_z], zz="bottom", overhang=overhang)

    # These angled paddles show rotor occupancy without modelling an airfoil.
    blade_root = hub_radius * 0.8
    blade_tip = opening_radius * 0.92
    sweep = math.radians(blade_sweep_deg)
    tip = complex(blade_tip * math.cos(sweep), blade_tip * math.sin(sweep))
    midpoint = (blade_root + tip) / 2
    span = tip - blade_root
    span_bearing = math.degrees(math.atan2(span.imag, span.real))
    blade = oobb.get_default_thing(type="fan_blade")
    oobb.append_full(blade, type="p", shape="oobb_cube",
                     size=[abs(span), opening_radius * blade_width_fraction, thickness * 0.14],
                     pos=[0, 0, 0], zz="bottom", overhang=overhang)
    for index in range(blade_count):
        angle = math.tau * index / blade_count
        centre = midpoint * complex(math.cos(angle), math.sin(angle))
        rotor["components"].append({
            "type": "rotation", "typetype": "p", "objects": copy.deepcopy(blade["components"]),
            "pos": [centre.real, centre.imag, thickness * 0.54],
            "rot": [0, 0, span_bearing + math.degrees(angle)],
        })

    supports = oobb.get_default_thing(type="fan_supports")
    support_span = opening_radius * 2 + 1
    for index, footprint in enumerate(([support_span, support_width], [support_width, support_span])):
        # Offset the intersecting support surfaces to give the joins overlap.
        oobb.append_full(supports, type="p", shape="oobb_cube",
                         size=[*footprint, support_height],
                         pos=[0, 0, support_z + index * support_z / 3], zz="bottom",
                         overhang=overhang)
    supports["components"].append({
        "type": "rotation", "typetype": "p", "objects": rotor["components"],
        "pos": [0, 0, 0], "rot": [0, 0, 0],
    })
    for assembly in (frame, supports):
        thing["components"].append({
            "type": "rotation", "typetype": "p", "objects": assembly["components"],
            "pos": list(pos), "rot": [0, 0, 0],
        })

    for x in (-corner, corner):
        for y in (-corner, corner):
            oobb.append_full(thing, type="n", shape="oobb_hole", radius=fan["hole_diameter_mm"] / 2,
                             depth=thickness + 2 * cut_overlap_mm,
                             pos=[pos[0] + x, pos[1] + y, pos[2] - cut_overlap_mm],
                             overhang=overhang)
