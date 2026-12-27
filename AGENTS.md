# Panel-mount catalogue publishing

1. Edit the holder options and installation actions in `working_oomp_populate.py`.
   Run `python make_all.py` for the catalogue, CAD, Blender renders, instructions
   and print files. Use `python make_all.py --slice` for a release with Bambu Studio validation.
2. Generate the combined print index and readable README in `output/main/`.
   Store each design's editable 3MF and `plates.yaml` beside its production STL
   in `parts/<id>/`. Put the 3MF links, printer, nozzle, material, plate choices
   and piece counts in the part README's **Parts** section. Keep source hashes
   and slice checks in the YAML. Keep each box rear-plate option on its own plate
   with a copy of the body.
3. Show the three installed holder variants in the main README's Assembly table.
   Link the primary viewer to GitHub Pages and the booklet to its PDF. The viewer
   opens on page 1. Keep the Parts inventory on page 3 and use the signature
   padding for build notes and sketches. Keep PDF, HTML, CSV and review records
   inside each holder's assembly folder.
4. Check the catalogue with `python working_verify.py` and the rear-plate geometry
   with `python tests/test_rear_plate.py`. Check the deployed viewers and their
   cover, Parts and step navigation on desktop and phone layouts.

[Build notes](BUILD.md) · [Shared OOBB workflow](https://github.com/oomlout/oomlout_oobb_version_5/blob/main/AGENTS.md)

<!-- workshop:start -->
## OOBB documentation and scenes

Start at [README_AI.md](README_AI.md) and open the matching full ID under `parts/`. Read its inputs before editing. Edit the full-ID YAML in `config/part_details/` and preserve its taxonomy. Keep physical piece numbers stable. Use named lists, explicit append calls and editable kwargs defaults. Run populate, working_oomp and the affected working stages through the project build.

Compare the cutout and clip positions against the actual controller. For the enclosed variant, check rear clearance with the intended cable exit.

Use teal as the primary OOBB plate colour, black second and sunflower yellow third. Never use white for OOBB plates. Show OOBB mounting plates and adapters at real hole centres. Use wood screws with matching cosmetic adapters and caps on wall-mounted tool holders. Check bolt heads, nuts and the full path of moving parts for interference.

Keep real workshop photos first. Show the actual assembly in use in Blender and identify illustrative props. Use sourced OOMP hex bolts for M6, countersunk M3 screws in countersinks and M3 socket caps on flat seats. Keep general plates mechanical. Record model origins and check scale, seating and clearance.

Edit [working_ai.yaml](working_ai.yaml) for prose, links and optional full-ID overrides. Keep geometry in the design records. For shared layout changes edit the [OOBB base templates](https://github.com/oomlout/oomlout_oobb_version_5/tree/main/presentation/workshop/templates) and sync the local copies. Keep project-specific notes outside generated sections.

Install `showcase/requirements.txt`. Refresh with `python working_showcase.py` or add `--render` after a scene edit. Run `python working_showcase.py --check` and test the changed ID's Python example. Publish individual files.
<!-- workshop:end -->
