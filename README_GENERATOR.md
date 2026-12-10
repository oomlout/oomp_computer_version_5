# Computer catalogue generator and maintenance

[Catalogue overview](README.md) · [OOMP documentation standard](https://github.com/oomlout/oomlout_oomp_version_5/blob/main/presentation/STYLE.md)

## Refresh published pages and images

Run `python action_documentation.py` to regenerate the root README, parts index and individual part pages from the materialized YAML and available files. Use `python action_documentation.py --images` to regenerate presentation sheets, dimension drawings as PDFs and PNGs, stock-label PNGs and 480 px thumbnails from the existing STL and SVG files. Both commands work offline.

Edit the public introduction, family headings and display-title overrides in [documentation.json](documentation.json). Part specifications and source notes come from the family declarations. The [part-page template](source_file/template_jinja/computer_part.md.j2) controls how they appear. Text outside the OOMP markers is retained on subsequent builds.

The image stage uses Blender and the studio renderer and sheet layout in the sibling `oomlout_oobb_version_5/presentation/scripts` directory. Install Pillow, trimesh, PyYAML and Jinja2 in the project Python environment and put Inkscape and Blender on the executable path. The rebuild keeps intermediate views under `build/documentation-images`. Canonical part folders hold each published image. Inkscape exports the full SVG page to `working_svg.pdf` alongside `working_svg.svg` and `working_svg.png`. The drawing labels give nominal dimensions. Use the labelled dimensions for layout and drilling. Manufacturer photos and illustrations come from the cached originals. An identification-only record uses its stock label as the preview.

[Browse the computer parts catalogue](parts/README.md). Part pages collect specifications, source documents, drawings and models as available. The [square case fan index](parts/README.md#square-case-fans) lists the six frame sizes by mounting pitch and includes dimensioned drawings and 3D models for each fan.

## Build from the project root

| Command | Result |
| --- | --- |
| `python working.py` | Populate the source records, materialize the OOMP records, then build SCAD, drawings, labels and catalogue pages. |
| `python working.py --filter gs105 --stl` | Rebuild matching part IDs and export OpenSCAD STL and PNG. The filter is a substring, so `--filter computer_network_` selects the network family. |
| `python action_make_all.py` | Full build including STL, SolidCraft, STEP, previews and a printable PDF for each dimension drawing. |
| `python working_research.py` | Fetch any missing manufacturer files declared under `assets`. Use `--filter rp_uc07` for one part or `--refresh` to replace existing originals. |

The included originals support offline builds. Use the same Python environment as the neighboring OOMP v5 repos. It needs the sibling `oomlout_oomp_version_5`, `oomlout_oobb_version_5` and `oomlout_svg_version_5` checkouts on the Python path, plus PyYAML and Jinja2. Research downloads use Requests and Pillow. Mesh export uses OpenSCAD on the executable path. For native CAD, the helper root and interpreter are configured in [solidcraft/config.json](solidcraft/config.json). See [CAD_BUILDING.md](CAD_BUILDING.md) for native export and verification options.

## Add a part

1. Copy one declaration in [working_populate_component.py](working_populate_component.py), [working_populate_charge.py](working_populate_charge.py), or [working_populate_network.py](working_populate_network.py). Append it to the family’s options list.
2. Set `device_type`, optional `variant_slug_1`, `variant_slug_2` and subsequent numbered variants, plus `manufacturer` and `part_number` using lowercase underscore slugs. The dispatcher sets taxonomy 1 to `computer`, 2 to the family, 3 to the device type, numbered variants from taxonomy 4 onward, 14 to the manufacturer and 15 to the part number. The older `variant_slug` key remains supported as the first variant. Empty slots drop out of the folder name. Put the spelling and punctuation from the product label in `manufacturer_model`.
3. Add the exact revision or regional version under `variant`. Put factual values with units under `specifications`. Record the manufacturer URL and section or page under `sources`, the date under `source_checked`, and any assumptions or missing measurements under `research_notes`.
4. When dimensions are available, add `envelope` with `shape` (`round` or `rectangular`), `width_mm`, `depth_mm` and `height_mm`. Width is across the front, depth is front to back, and height is above the base. The 3D model and both drawing views use these values. Keep dimensions in millimetres. Drawings and part pages add an inch equivalent when it is an exact multiple of 0.05 in or an exact fraction down to 1/16 in. For example, 243.84 mm also reads 9.6 in, while a 25 mm fan stays labelled 25 mm. When a manufacturer publishes useful rounded inch values, add them as strings under `envelope.source_inches` with keys `width`, `depth` or `height`, and cite the guide in the research notes. The ≈ sign marks those rounded values. A part without dimensions can still have a catalogue record, label and research page.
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

Models use millimetres, centred in XY with the base at Z = 0. The fan `fan_dimensions` records drive both the four-hole patterns in [working_fan.py](working_fan.py) and the dimensioned drawings in [working_svg.py](working_svg.py). The fan shroud, rotor and supports are simplified for layout. The fan models export through OpenSCAD. To rebuild the fan family, run `python working.py --filter computer_component_fan_ --stl`.

The charger and network models describe external housings. Mount features, socket centres and cable clearances still need measurement. The access point retains the catalogue key `ubiqiti/ap_lr` and records the printed identity **Ubiquiti UAP-LR**. The GS105 page documents the v5 dimensional sources. The RP-UC07 page identifies the black 40 W version and the orientation inferred from its product photograph.
