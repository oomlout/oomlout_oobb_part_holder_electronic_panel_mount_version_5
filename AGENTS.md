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
