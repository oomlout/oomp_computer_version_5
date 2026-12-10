<!-- oomp-documentation:start -->
# MicroATX motherboard

## Summary

Generic full-size MicroATX PCB.

[![Nominal CAD model, angled and top views](preview_480.png)](3dpr_presentation.png)

Nominal CAD model, angled and top views.

## Details

**OOMP ID** `computer_component_mother_board_micro_atx`

| Field | Value |
| --- | --- |
| Taxonomy | computer / component / mother_board / micro_atx |
| Bare PCB (W × D × H) | 243.84 mm (9.6 in) × 243.84 mm (9.6 in) × 1.57 mm |
| Mounting holes | 9 × Ø3.96 mm |

[![Dimensioned drawing of MicroATX motherboard](working_svg.png)](working_svg.svg)

[Printable dimension drawing (PDF)](working_svg.pdf) · [Editable drawing (SVG)](working_svg.svg)

[Part metadata](working.yaml) · [Populate output](../../parts_source/computer_component_mother_board_micro_atx/working.yaml)

<details>
<summary>Full part metadata</summary>

```yaml
bip_39_2_word_array:
- skill
- ghost
bip_39_2_word_no_space: skillghost
bip_39_2_word_space: skill ghost
bip_39_2_word_underscore: skill_ghost
bip_39_3_word_array:
- skill
- ghost
- economy
bip_39_3_word_no_space: skillghosteconomy
bip_39_3_word_space: skill ghost economy
bip_39_3_word_underscore: skill_ghost_economy
bip_39_full_array:
- skill
- ghost
- economy
- protect
- three
- path
- quarter
- work
- mouse
- sniff
- property
- ten
bip_39_full_no_space: skillghosteconomyprotectthreepathquarterworkmousesniffpropertyten
bip_39_full_space: skill ghost economy protect three path quarter work mouse sniff
  property ten
bip_39_full_underscore: skill_ghost_economy_protect_three_path_quarter_work_mouse_sniff_property_ten
device_type: mother_board
directory: parts/computer_component_mother_board_micro_atx
display_name: MicroATX motherboard
family: component
id: computer_component_mother_board_micro_atx
id_no_class: computer_component_mother_board_micro_atx
id_no_size: computer_component_mother_board_micro_atx
id_no_type: computer_component_mother_board_micro_atx
id_oobb: computer_component_mother_board_micro_atx
kwargs:
  filter: ''
  modes:
  - 3dpr
  mother_board_dimensions:
    depth_mm: 243.84
    hole_diameter_mm: 3.96
    mounts:
    - label: B
      x_from_left_mm: 34.29
      y_from_rear_mm: 10.16
    - label: C
      x_from_left_mm: 80.01
      y_from_rear_mm: 10.16
    - label: F
      x_from_left_mm: 237.49
      y_from_rear_mm: 33.02
    - label: H
      x_from_left_mm: 80.01
      y_from_rear_mm: 165.1
    - label: J
      x_from_left_mm: 237.49
      y_from_rear_mm: 165.1
    - label: L
      x_from_left_mm: 80.01
      y_from_rear_mm: 237.49
    - label: M
      x_from_left_mm: 237.49
      y_from_rear_mm: 237.49
    - label: R
      x_from_left_mm: 13.97
      y_from_rear_mm: 165.1
    - label: S
      x_from_left_mm: 34.29
      y_from_rear_mm: 165.1
    thickness_mm: 1.57
    width_mm: 243.84
  navigation: false
  oomp_mode: project
  oomp_run: true
  overhang: true
  overwrite: true
  part_filter: computer_component_mother_board_micro_atx
  resolution: 128
  typ: all
link_main: https://xdevs.com/doc/_PC_HW/Form_factors/matxspe1.2.pdf#page=12
link_redirect: https://xdevs.com/doc/_PC_HW/Form_factors/matxspe1.2.pdf#page=12
manufacturer: ''
md5: ca6c3118d65e1141ebdfec90b9aeb1ef
md5_10: ca6c3118d6
md5_10_upper: CA6C3118D6
md5_5: ca6c3
md5_5_upper: CA6C3
md5_6: ca6c31
md5_6_alpha: 7wc35
md5_6_alpha_upper: 7WC35
md5_6_upper: CA6C31
mother_board_dimensions: &id001
  depth_mm: 243.84
  hole_diameter_mm: 3.96
  mounts:
  - label: B
    x_from_left_mm: 34.29
    y_from_rear_mm: 10.16
  - label: C
    x_from_left_mm: 80.01
    y_from_rear_mm: 10.16
  - label: F
    x_from_left_mm: 237.49
    y_from_rear_mm: 33.02
  - label: H
    x_from_left_mm: 80.01
    y_from_rear_mm: 165.1
  - label: J
    x_from_left_mm: 237.49
    y_from_rear_mm: 165.1
  - label: L
    x_from_left_mm: 80.01
    y_from_rear_mm: 237.49
  - label: M
    x_from_left_mm: 237.49
    y_from_rear_mm: 237.49
  - label: R
    x_from_left_mm: 13.97
    y_from_rear_mm: 165.1
  - label: S
    x_from_left_mm: 34.29
    y_from_rear_mm: 165.1
  thickness_mm: 1.57
  width_mm: 243.84
name: Computer Component Mother Board Micro Atx
name_no_class: Computer Component Mother Board Micro Atx
name_no_size: Computer Component Mother Board Micro Atx
name_no_type: Computer Component Mother Board Micro Atx
name_proper: MicroATX motherboard
name_space: Computer Component Mother Board Micro Atx
oobb_details:
  mother_board_dimensions: *id001
  oobb_type: computer_mother_board
  overhang: true
  resolution: 128
  run_scad: true
  run_solidcraft: false
oobb_name: computer_mother_board
oobb_type: computer_mother_board
oomp_key: oomp_computer_component_mother_board_micro_atx
part_number: ''
project_name: C:\gh\oomp_computer_version_5
research_notes:
- Figure 3 gives a 9.600-inch square outline and nine chassis mounting centres. Dimensions
  are recorded in millimetres from the left and rear PCB edges in the top view.
- The 1.57 mm PCB thickness is the typical value assumed by the specification. The
  model represents the bare PCB and its mounting holes.
- The drawing shows all nine chassis mounting positions. Use standoffs only where
  the actual PCB has matching holes. Full-width boards require R and may also have
  S, while narrower boards require S of those two locations.
source_checked: '2026-12-10'
sources:
  microATX Motherboard Interface Specification v1.2, Figures 2 and 3: https://xdevs.com/doc/_PC_HW/Form_factors/matxspe1.2.pdf#page=12
taxonomy_1: computer
taxonomy_10: ''
taxonomy_11: ''
taxonomy_12: ''
taxonomy_13: ''
taxonomy_14: ''
taxonomy_15: ''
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
taxonomy_2: component
taxonomy_2_capital: Component
taxonomy_2_first_letter: c
taxonomy_2_first_letter_upper: C
taxonomy_2_length_1: c
taxonomy_2_length_2: co
taxonomy_2_length_3: com
taxonomy_2_length_4: comp
taxonomy_2_length_5: compo
taxonomy_2_upper: COMPONENT
taxonomy_2_upper_length_1: C
taxonomy_2_upper_length_2: CO
taxonomy_2_upper_length_3: COM
taxonomy_2_upper_length_4: COMP
taxonomy_2_upper_length_5: COMPO
taxonomy_3: mother_board
taxonomy_3_capital: Mother Board
taxonomy_3_first_letter: m
taxonomy_3_first_letter_upper: M
taxonomy_3_length_1: m
taxonomy_3_length_2: mo
taxonomy_3_length_3: mot
taxonomy_3_length_4: moth
taxonomy_3_length_5: mothe
taxonomy_3_upper: MOTHER_BOARD
taxonomy_3_upper_length_1: M
taxonomy_3_upper_length_2: MO
taxonomy_3_upper_length_3: MOT
taxonomy_3_upper_length_4: MOTH
taxonomy_3_upper_length_5: MOTHE
taxonomy_4: micro_atx
taxonomy_4_capital: Micro Atx
taxonomy_4_first_letter: m
taxonomy_4_first_letter_upper: M
taxonomy_4_length_1: m
taxonomy_4_length_2: mi
taxonomy_4_length_3: mic
taxonomy_4_length_4: micr
taxonomy_4_length_5: micro
taxonomy_4_upper: MICRO_ATX
taxonomy_4_upper_length_1: M
taxonomy_4_upper_length_2: MI
taxonomy_4_upper_length_3: MIC
taxonomy_4_upper_length_4: MICR
taxonomy_4_upper_length_5: MICRO
taxonomy_5: ''
taxonomy_6: ''
taxonomy_7: ''
taxonomy_8: ''
taxonomy_9: ''
variant: Generic full-size MicroATX PCB
variant_slug_1: micro_atx
```

</details>

## Parts

[Canonical part folder](./) · [Computer parts index](../README.md)

- [Angled and top model views](3dpr_presentation.png)
- [OpenSCAD preview](3dpr.png)
- [Editable OpenSCAD model](3dpr.scad)
- [STL model](3dpr.stl)
- [Inventory label](label_oomp.svg)

## Assembly

Match the labelled holes in the drawing to the standoffs on the chassis. Check each position against the actual PCB.

### Research and measurements

- Figure 3 gives a 9.600-inch square outline and nine chassis mounting centres. Dimensions are recorded in millimetres from the left and rear PCB edges in the top view.
- The 1.57 mm PCB thickness is the typical value assumed by the specification. The model represents the bare PCB and its mounting holes.
- The drawing shows all nine chassis mounting positions. Use standoffs only where the actual PCB has matching holes. Full-width boards require R and may also have S, while narrower boards require S of those two locations.

### Sources

Checked 2026-12-10.

- [microATX Motherboard Interface Specification v1.2, Figures 2 and 3](https://xdevs.com/doc/_PC_HW/Form_factors/matxspe1.2.pdf#page=12)
<!-- oomp-documentation:end -->
