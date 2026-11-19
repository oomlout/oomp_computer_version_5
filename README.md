# OOMP computer equipment

[Browse the computer parts catalogue](parts/README.md). Each part page brings together the manufacturer image, source documents, specifications, dimensioned drawing, connection diagram and housing model. The catalogue starts with the RAVPower RP-UC07 charger, Ubiquiti UAP-LR access point and NETGEAR GS105 switch.

## Build from the project root

| Command | Result |
| --- | --- |
| `python working.py` | Populate the source records, materialize the OOMP records, then build SCAD, drawings, labels and catalogue pages. |
| `python working.py --filter gs105 --stl` | Rebuild matching part IDs and export OpenSCAD STL and PNG. The filter is a substring, so `--filter computer_network_` selects the network family. |
| `python action_make_all.py` | Full build including STL, SolidCraft, STEP and previews in each part folder. |
| `python working_research.py` | Fetch any missing manufacturer files declared under `assets`. Use `--filter rp_uc07` for one part or `--refresh` to replace existing originals. |

The included originals support offline builds. Use the same Python environment as the neighboring OOMP v5 repos. It needs the sibling `oomlout_oomp_version_5`, `oomlout_oobb_version_5` and `oomlout_svg_version_5` checkouts on the Python path, plus PyYAML and Jinja2. Research downloads use Requests and Pillow. Mesh export uses OpenSCAD on the executable path. For native CAD, the helper root and interpreter are configured in [solidcraft/config.json](solidcraft/config.json). See [CAD_BUILDING.md](CAD_BUILDING.md) for native export and verification options.

## Add a part

1. Copy one dictionary in [working_populate_charge.py](working_populate_charge.py) or [working_populate_network.py](working_populate_network.py). Give it a descriptive variable name and append it to that module’s `options` list. Both modules return fresh dictionaries on each call.
2. Set `device_type`, optional `variant_slug`, `manufacturer` and `part_number` using lowercase underscore slugs. The dispatcher sets taxonomy 1 to `computer`, 2 to the family, 3 to the device type, 4 to the variant, 14 to the manufacturer and 15 to the part number. Empty slots drop out of the folder name. Put the spelling and punctuation from the product label in `manufacturer_model`.
3. Add the exact revision or regional version under `variant`. Put factual values with units under `specifications`. Record the manufacturer URL and section or page under `sources`, the date under `source_checked`, and any assumptions or missing measurements under `research_notes`.
4. When dimensions are available, add `envelope` with `shape` (`round` or `rectangular`), `width_mm`, `depth_mm` and `height_mm`. Width is across the front, depth is front to back, and height is above the base. The 3D model and both drawing views use these values. A part without dimensions can still have a catalogue record, label and research page.
5. Use `interface` for connector count, type and function. The optional `connection_diagram` adds power and signal connections below the dimensioned views.
6. For each source image or document, add its local filename, title and direct vendor URL under `assets`. Use `image.png` or `image.jpg` for the catalogue picture. Run `python working_research.py`, then `python working.py --filter <part_number> --stl`. The original files live in [source_file/research](source_file/research).
7. To start another family, copy a family module and add its `main(**kwargs)` call in [working_populate.py](working_populate.py). The standard [working_oomp_populate.py](working_oomp_populate.py) entry point already delegates there.

## Where edits belong

| Location | Purpose |
| --- | --- |
| Family populate modules | Canonical declarations for researched parts. |
| `working_manual.yaml` | Additional records under an `options` list. The Parts Explorer's **Add Item** form writes here. Run `python webserver/app.py` to open the local catalogue service. |
| `parts_source/<id>/working.yaml` | Populate output consumed by [working_oomp.py](working_oomp.py). |
| `parts/<id>/working_manual.yaml` | Optional local details for an existing part. For example, add a measured value under `specifications`. The materializer merges it on the next build. |
| `parts/<id>/` | Full OOMP record, README, label, images, drawing and CAD exports. `3dpr.scad`, `3dpr.stl` and `true.step` are the principal model files. |

## Model scope

All three models describe nominal external housing dimensions in millimetres, centred in XY with the base at Z = 0. Mount features, socket centres and cable clearances still need measurement. The access point retains the requested catalogue key `ubiqiti/ap_lr` and records the printed identity **Ubiquiti UAP-LR**. The GS105 page documents the v5 dimensional sources. The RP-UC07 page identifies the black 40 W version and the orientation inferred from its product photograph.
