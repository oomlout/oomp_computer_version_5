"""USB chargers. Append similar devices below the first declaration."""


def main(**kwargs):
    family = kwargs.get("charge_family", "charge")
    options = []

    charger = {
        "family": family,
        "device_type": "usb",
        "variant_slug": "4_port_usb_a",
        "manufacturer": "ravpower",
        "part_number": "rp_uc07",
        "display_name": "RAVPower RP-UC07",
        "manufacturer_model": "RP-UC07",
        "variant": "Black 40 W iSmart desktop charger, Japan listing",
        "envelope": {
            "shape": "rectangular",
            "width_mm": 59,
            "depth_mm": 90,
            "height_mm": 25,
        },
        "interface": {
            "count": 4,
            "connector": "USB-A",
            "function": "5 V charging outputs",
        },
        "connection_diagram": {
            "input": "AC mains via cord",
            "output": "4 USB-A charging outputs",
            "bidirectional_output": False,
        },
        "specifications": {
            "Input": "100–240 V AC, 50/60 Hz, 1 A maximum, corded",
            "Shared output": "5 V DC, 8 A total, 40 W maximum",
            "Per-port output": "Up to 2.4 A, subject to the shared 8 A limit",
            "Mass": "Approximately 160 g",
        },
        "research_notes": [
            "RAVPower Japan identifies the black RP-UC07 as a 40 W model and gives approximate dimensions of 9.0 x 5.9 x 2.5 cm. Match the output rating on the unit label when identifying a specimen.",
            "The drawing places the long axis front to back and the four USB sockets on the short face, following the product photograph. The enclosure model excludes the cord. Measure the socket positions, corner radii and cord clearance for a fitted holder.",
        ],
        "sources": {
            "RAVPower Japan product page, specifications and gallery": "https://www.ravpower.jp/shop/charger/usb/rp-uc07_bk/",
        },
        "assets": {
            "image.jpg": {
                "title": "RAVPower black RP-UC07 product photograph",
                "url": "https://www.ravpower.jp/wp-content/uploads/2019/08/51eFImK3q-L._SL1000_-600x600.jpg",
            },
            "charging.jpg": {
                "title": "RAVPower illustration from the four-device charging section",
                "url": "https://www.ravpower.jp/wp-content/uploads/2019/08/f8e3b9b9-bdb7-4462-a519-3883a556a305._CR0010001000_PT0_SX300__.jpg",
            },
        },
        "source_checked": "2026-11-19",
    }
    options.append(charger)
    return options
