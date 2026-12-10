"""Network equipment. Append one option dictionary per catalogue identity."""


def main(**kwargs):
    family = kwargs.get("network_family", "network")
    options = []

    access_point = {
        "family": family,
        "device_type": "access_point",
        "manufacturer": "ubiqiti",
        "part_number": "ap_lr",
        "display_name": "Ubiquiti UniFi AP Long Range",
        "manufacturer_model": "UAP-LR",
        "variant": "Original 2.4 GHz 802.11n model",
        "envelope": {
            "shape": "round",
            "width_mm": 200,
            "depth_mm": 200,
            "height_mm": 36.5,
        },
        "interface": {
            "count": 1,
            "connector": "RJ45",
            "function": "10/100 Ethernet and passive PoE",
        },
        "connection_diagram": {
            "input": "Ethernet + 24 V passive PoE",
            "output": "2.4 GHz Wi-Fi clients",
            "bidirectional_output": True,
        },
        "specifications": {
            "Radio": "2.4 GHz, 802.11b/g/n",
            "Power": "24 V passive PoE injector supplied, 6 W maximum draw",
            "Mass": "290 g bare, 430 g with mounting kit",
            "Mounting": "Ceiling or wall using the twist-lock bracket",
        },
        "research_notes": [
            "The catalogue spelling ubiqiti/ap_lr refers to the original Ubiquiti UAP-LR. The AC-LR and U6-LR have different housings.",
            "The guide gives the overall diameter and height. The cylindrical model bounds the domed housing. Measure the bracket, cable exit and socket recess before designing a mount.",
        ],
        "sources": {
            "Ubiquiti quick-start guide, Specifications and Ports": "https://dl.ubnt.com/qsg/UAP_UAP-LR/UAP_UAP-LR_EN.html",
        },
        "assets": {
            "image.png": {
                "title": "Ubiquiti package-contents illustration",
                "url": "https://dl.ubnt.com/qsg/UAP_UAP-LR/image/UniFi-Top-Contents.png",
            },
            "quick_start.pdf": {
                "title": "Ubiquiti UAP and UAP-LR quick-start guide",
                "url": "https://dl.ubnt.com/guides/UniFi/UniFi_AP_QSG.pdf",
            },
            "ports.png": {
                "title": "Ubiquiti underside illustration with Ethernet and reset callouts",
                "url": "https://dl.ubnt.com/qsg/UAP_UAP-LR/image/UAP_UAP-LR_Ports_callouts.png",
            },
        },
        "source_checked": "2026-11-19",
    }
    options.append(access_point)

    switch = {
        "family": family,
        "device_type": "switch",
        "variant_slug": "5_port",
        "manufacturer": "netgear",
        "part_number": "gs105",
        "display_name": "NETGEAR GS105",
        "manufacturer_model": "GS105",
        "variant": "GS105v5 unmanaged gigabit switch",
        "envelope": {
            "shape": "rectangular",
            "width_mm": 101,
            "depth_mm": 94,
            "height_mm": 27,
            "source_inches": {
                "width": "4.0",
                "depth": "3.7",
                "height": "1.1",
            },
        },
        "interface": {
            "count": 5,
            "connector": "RJ45",
            "function": "10/100/1000BASE-T Ethernet",
        },
        "connection_diagram": {
            "input": "12 V DC adapter",
            "output": "5 gigabit Ethernet ports",
            "bidirectional_output": True,
        },
        "specifications": {
            "Power": "12 V DC, 0.5 A external adapter, 2.7 W maximum switch consumption",
            "Mass": "Approximately 250 g",
            "Enclosure": "Fanless metal case, desktop or wall mounting",
            "Switching bandwidth": "10 Gbit/s",
        },
        "research_notes": [
            "The catalogue key covers the GS105. The dimensions and power data describe hardware revision v5. Read the underside revision label before using the model for fit.",
            "The joint installation guide explicitly labels width, depth and height as 101, 94 and 27 mm. The family datasheet lists 94 x 100 x 27 mm without axis labels. The model follows the installation guide.",
            "The same installation guide lists the housing as 4.0 × 3.7 × 1.1 in. These are the manufacturer's rounded inch dimensions.",
            "Port centres, rear power-jack clearance and wall-mount slots need measurement on the unit.",
        ],
        "sources": {
            "NETGEAR GS105 product page": "https://www.netgear.com/business/wired/switches/unmanaged/gs105/",
            "NETGEAR installation guide, GS105v5 specifications table": "https://www.downloads.netgear.com/files/GDC/GS105V5/GS105v5_GS108v4_IG_EN.pdf",
            "NETGEAR family datasheet, GS105v5 column on page 3": "https://www.downloads.netgear.com/files/GDC/GS116v3/GS105v5_GS108v4_GS116v3_DS.pdf",
        },
        "assets": {
            "image.png": {
                "title": "NETGEAR GS105 product photograph",
                "url": "https://assets.netgear.com/transform/5f76d7a4-b273-49e0-a16f-86f6fe010fef/GS105_productcarousel_hero_image",
            },
            "installation_guide.pdf": {
                "title": "NETGEAR installation guide",
                "url": "https://www.downloads.netgear.com/files/GDC/GS105V5/GS105v5_GS108v4_IG_EN.pdf",
            },
            "datasheet.pdf": {
                "title": "NETGEAR unmanaged switch family datasheet",
                "url": "https://www.downloads.netgear.com/files/GDC/GS116v3/GS105v5_GS108v4_GS116v3_DS.pdf",
            },
        },
        "source_checked": "2026-11-19",
    }
    options.append(switch)
    return options
