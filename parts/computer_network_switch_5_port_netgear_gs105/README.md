<!-- oomp-documentation:start -->
# NETGEAR GS105

## Summary

GS105v5 unmanaged gigabit switch.

[![NETGEAR GS105 product photograph](preview_480.png)](image.png)

NETGEAR GS105 product photograph.

## Details

**OOMP ID** `computer_network_switch_5_port_netgear_gs105`

| Field | Value |
| --- | --- |
| Taxonomy | computer / network / switch / 5_port / netgear / gs105 |
| Manufacturer (taxonomy 14) | netgear |
| Part number (taxonomy 15) | gs105 |
| Manufacturer model | GS105 |
| Interfaces | 5 × RJ45 · 10/100/1000BASE-T Ethernet |
| Housing (W × D × H) | 101 mm (≈4.0 in) × 94 mm (≈3.7 in) × 27 mm (≈1.1 in) |
| Enclosure | Fanless metal case, desktop or wall mounting |
| Mass | Approximately 250 g |
| Power | 12 V DC, 0.5 A external adapter, 2.7 W maximum switch consumption |
| Switching bandwidth | 10 Gbit/s |

[![Dimensioned drawing of NETGEAR GS105](working_svg.png)](working_svg.svg)

[Printable dimension drawing (PDF)](working_svg.pdf) · [Editable drawing (SVG)](working_svg.svg)

[Part metadata](working.yaml) · [Populate output](../../parts_source/computer_network_switch_5_port_netgear_gs105/working.yaml)

<details>
<summary>Full part metadata</summary>

```yaml
assets:
  datasheet.pdf:
    title: NETGEAR unmanaged switch family datasheet
    url: https://www.downloads.netgear.com/files/GDC/GS116v3/GS105v5_GS108v4_GS116v3_DS.pdf
  image.png:
    title: NETGEAR GS105 product photograph
    url: https://assets.netgear.com/transform/5f76d7a4-b273-49e0-a16f-86f6fe010fef/GS105_productcarousel_hero_image
  installation_guide.pdf:
    title: NETGEAR installation guide
    url: https://www.downloads.netgear.com/files/GDC/GS105V5/GS105v5_GS108v4_IG_EN.pdf
bip_39_2_word_array:
- token
- pilot
bip_39_2_word_no_space: tokenpilot
bip_39_2_word_space: token pilot
bip_39_2_word_underscore: token_pilot
bip_39_3_word_array:
- token
- pilot
- child
bip_39_3_word_no_space: tokenpilotchild
bip_39_3_word_space: token pilot child
bip_39_3_word_underscore: token_pilot_child
bip_39_full_array:
- token
- pilot
- child
- carpet
- chief
- fashion
- exile
- furnace
- antique
- insect
- round
- water
bip_39_full_no_space: tokenpilotchildcarpetchieffashionexilefurnaceantiqueinsectroundwater
bip_39_full_space: token pilot child carpet chief fashion exile furnace antique insect
  round water
bip_39_full_underscore: token_pilot_child_carpet_chief_fashion_exile_furnace_antique_insect_round_water
connection_diagram:
  bidirectional_output: true
  input: 12 V DC adapter
  output: 5 gigabit Ethernet ports
device_type: switch
directory: parts/computer_network_switch_5_port_netgear_gs105
display_name: NETGEAR GS105
envelope:
  depth_mm: 94
  height_mm: 27
  shape: rectangular
  source_inches: &id001
    depth: '3.7'
    height: '1.1'
    width: '4.0'
  width_mm: 101
family: network
id: computer_network_switch_5_port_netgear_gs105
id_no_class: computer_network_switch_5_port_netgear_gs105
id_no_size: computer_network_switch_5_port_netgear_gs105
id_no_type: computer_network_switch_5_port_netgear_gs105
id_oobb: computer_network_switch_5_port_netgear_gs105
interface:
  connector: RJ45
  count: 5
  function: 10/100/1000BASE-T Ethernet
kwargs:
  envelope:
    depth_mm: 94
    height_mm: 27
    shape: rectangular
    source_inches:
      depth: '3.7'
      height: '1.1'
      width: '4.0'
    width_mm: 101
  filter: ''
  modes:
  - 3dpr
  navigation: false
  oobb_name: device_envelope
  oomp_mode: project
  oomp_run: true
  overwrite: true
  resolution: 128
  typ: all
link_main: https://www.netgear.com/business/wired/switches/unmanaged/gs105/
link_redirect: https://www.netgear.com/business/wired/switches/unmanaged/gs105/
manufacturer: netgear
manufacturer_model: GS105
md5: e3f49c9f91627ca693eaf209eea2f1fb
md5_10: e3f49c9f91
md5_10_upper: E3F49C9F91
md5_5: e3f49
md5_5_upper: E3F49
md5_6: e3f49c
md5_6_alpha: 8w78c
md5_6_alpha_upper: 8W78C
md5_6_upper: E3F49C
name: Computer Network Switch 5 Port Netgear Gs105
name_no_class: Computer Network Switch 5 Port Netgear Gs105
name_no_size: Computer Network Switch 5 Port Netgear Gs105
name_no_type: Computer Network Switch 5 Port Netgear Gs105
name_proper: NETGEAR GS105
name_space: Computer Network Switch 5 Port Netgear Gs105
oobb_details:
  envelope:
    depth_mm: 94
    height_mm: 27
    shape: rectangular
    source_inches: *id001
    width_mm: 101
  oobb_name: device_envelope
  oobb_type: device_envelope
  resolution: 128
  run_scad: true
  run_solidcraft: working_scad
oobb_name: device_envelope
oobb_type: device_envelope
oomp_key: oomp_computer_network_switch_5_port_netgear_gs105
part_number: gs105
project_name: C:\gh\oomp_computer_version_5
research_notes:
- The catalogue key covers the GS105. The dimensions and power data describe hardware
  revision v5. Read the underside revision label before using the model for fit.
- The joint installation guide explicitly labels width, depth and height as 101, 94
  and 27 mm. The family datasheet lists 94 x 100 x 27 mm without axis labels. The
  model follows the installation guide.
- "The same installation guide lists the housing as 4.0 \xD7 3.7 \xD7 1.1 in. These\
  \ are the manufacturer's rounded inch dimensions."
- Port centres, rear power-jack clearance and wall-mount slots need measurement on
  the unit.
source_checked: '2026-11-19'
sources:
  NETGEAR GS105 product page: https://www.netgear.com/business/wired/switches/unmanaged/gs105/
  NETGEAR family datasheet, GS105v5 column on page 3: https://www.downloads.netgear.com/files/GDC/GS116v3/GS105v5_GS108v4_GS116v3_DS.pdf
  NETGEAR installation guide, GS105v5 specifications table: https://www.downloads.netgear.com/files/GDC/GS105V5/GS105v5_GS108v4_IG_EN.pdf
specifications:
  Enclosure: Fanless metal case, desktop or wall mounting
  Mass: Approximately 250 g
  Power: 12 V DC, 0.5 A external adapter, 2.7 W maximum switch consumption
  Switching bandwidth: 10 Gbit/s
taxonomy_1: computer
taxonomy_10: ''
taxonomy_11: ''
taxonomy_12: ''
taxonomy_13: ''
taxonomy_14: netgear
taxonomy_14_capital: Netgear
taxonomy_14_first_letter: n
taxonomy_14_first_letter_upper: N
taxonomy_14_length_1: n
taxonomy_14_length_2: ne
taxonomy_14_length_3: net
taxonomy_14_length_4: netg
taxonomy_14_length_5: netge
taxonomy_14_upper: NETGEAR
taxonomy_14_upper_length_1: N
taxonomy_14_upper_length_2: NE
taxonomy_14_upper_length_3: NET
taxonomy_14_upper_length_4: NETG
taxonomy_14_upper_length_5: NETGE
taxonomy_15: gs105
taxonomy_15_capital: Gs105
taxonomy_15_first_letter: g
taxonomy_15_first_letter_upper: G
taxonomy_15_length_1: g
taxonomy_15_length_2: gs
taxonomy_15_length_3: gs1
taxonomy_15_length_4: gs10
taxonomy_15_length_5: gs105
taxonomy_15_upper: GS105
taxonomy_15_upper_length_1: G
taxonomy_15_upper_length_2: GS
taxonomy_15_upper_length_3: GS1
taxonomy_15_upper_length_4: GS10
taxonomy_15_upper_length_5: GS105
taxonomy_1_capital: Computer
taxonomy_1_first_letter: c
taxonomy_1_first_letter_upper: C
taxonomy_1_length_1: c
taxonomy_1_length_2: co
taxonomy_1_length_3: com
taxonomy_1_length_4: comp
taxonomy_1_length_5: compu
taxonomy_1_upper: COMPUTER
taxonomy_1_upper_length_1: C
taxonomy_1_upper_length_2: CO
taxonomy_1_upper_length_3: COM
taxonomy_1_upper_length_4: COMP
taxonomy_1_upper_length_5: COMPU
taxonomy_2: network
taxonomy_2_capital: Network
taxonomy_2_first_letter: n
taxonomy_2_first_letter_upper: N
taxonomy_2_length_1: n
taxonomy_2_length_2: ne
taxonomy_2_length_3: net
taxonomy_2_length_4: netw
taxonomy_2_length_5: netwo
taxonomy_2_upper: NETWORK
taxonomy_2_upper_length_1: N
taxonomy_2_upper_length_2: NE
taxonomy_2_upper_length_3: NET
taxonomy_2_upper_length_4: NETW
taxonomy_2_upper_length_5: NETWO
taxonomy_3: switch
taxonomy_3_capital: Switch
taxonomy_3_first_letter: s
taxonomy_3_first_letter_upper: S
taxonomy_3_length_1: s
taxonomy_3_length_2: sw
taxonomy_3_length_3: swi
taxonomy_3_length_4: swit
taxonomy_3_length_5: switc
taxonomy_3_upper: SWITCH
taxonomy_3_upper_length_1: S
taxonomy_3_upper_length_2: SW
taxonomy_3_upper_length_3: SWI
taxonomy_3_upper_length_4: SWIT
taxonomy_3_upper_length_5: SWITC
taxonomy_4: 5_port
taxonomy_4_capital: 5 Port
taxonomy_4_first_letter: '5'
taxonomy_4_first_letter_upper: '5'
taxonomy_4_length_1: '5'
taxonomy_4_length_2: '5_'
taxonomy_4_length_3: 5_p
taxonomy_4_length_4: 5_po
taxonomy_4_length_5: 5_por
taxonomy_4_upper: 5_PORT
taxonomy_4_upper_length_1: '5'
taxonomy_4_upper_length_2: '5_'
taxonomy_4_upper_length_3: 5_P
taxonomy_4_upper_length_4: 5_PO
taxonomy_4_upper_length_5: 5_POR
taxonomy_5: ''
taxonomy_6: ''
taxonomy_7: ''
taxonomy_8: ''
taxonomy_9: ''
variant: GS105v5 unmanaged gigabit switch
variant_slug: 5_port
```

</details>

## Parts

[Canonical part folder](./) · [Computer parts index](../README.md)

- [Angled and top model views](3dpr_presentation.png)
- [OpenSCAD preview](3dpr.png)
- [Editable OpenSCAD model](3dpr.scad)
- [STL model](3dpr.stl)
- [STEP model](true.step)
- [Editable SolidCraft model](true.solidcraft)
- [Inventory label](label_oomp.svg)

## Assembly

Use the published housing dimensions for clearance planning. Verify the unit’s revision, mounting points and cable exits before fitting it.

### Research and measurements

- The catalogue key covers the GS105. The dimensions and power data describe hardware revision v5. Read the underside revision label before using the model for fit.
- The joint installation guide explicitly labels width, depth and height as 101, 94 and 27 mm. The family datasheet lists 94 x 100 x 27 mm without axis labels. The model follows the installation guide.
- The same installation guide lists the housing as 4.0 × 3.7 × 1.1 in. These are the manufacturer&#x27;s rounded inch dimensions.
- Port centres, rear power-jack clearance and wall-mount slots need measurement on the unit.

### Sources

Checked 2026-11-19.

- [NETGEAR GS105 product page](https://www.netgear.com/business/wired/switches/unmanaged/gs105/)
- [NETGEAR family datasheet, GS105v5 column on page 3](https://www.downloads.netgear.com/files/GDC/GS116v3/GS105v5_GS108v4_GS116v3_DS.pdf)
- [NETGEAR installation guide, GS105v5 specifications table](https://www.downloads.netgear.com/files/GDC/GS105V5/GS105v5_GS108v4_IG_EN.pdf)

### Reference files

- NETGEAR unmanaged switch family datasheet · [Local copy](../../source_file/research/computer_network_switch_5_port_netgear_gs105/datasheet.pdf) · [Manufacturer original](https://www.downloads.netgear.com/files/GDC/GS116v3/GS105v5_GS108v4_GS116v3_DS.pdf)
- NETGEAR GS105 product photograph · [Local copy](../../source_file/research/computer_network_switch_5_port_netgear_gs105/image.png) · [Manufacturer original](https://assets.netgear.com/transform/5f76d7a4-b273-49e0-a16f-86f6fe010fef/GS105_productcarousel_hero_image)
- NETGEAR installation guide · [Local copy](../../source_file/research/computer_network_switch_5_port_netgear_gs105/installation_guide.pdf) · [Manufacturer original](https://www.downloads.netgear.com/files/GDC/GS105V5/GS105v5_GS108v4_IG_EN.pdf)
<!-- oomp-documentation:end -->
