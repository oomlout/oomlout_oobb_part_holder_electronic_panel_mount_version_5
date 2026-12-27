# Rebuilding the panel-mount holders

From the project directory, run `python make_all.py`. The usual OOBB entry point
`python action_make_all.py` runs the same build. Use Python with PyYAML and the
OOMP v5 and OOBB v5 checkouts on its import path. The generator uses the OOBB
rounded-rectangle, nut and screw components. Put the OpenSCAD CLI and Blender on PATH. Install the
documentation dependencies with `python -m pip install -r requirements-presentation.txt`.
Install the Bambu project writer dependencies with
`python -m pip install -r components/print_profiles/requirements.txt`.
The holder recipe records its 7 mm corner radius explicitly for reproducible builds.

Shared libraries: [OOMP v5](https://github.com/oomlout/oomlout_oomp_version_5) and
[OOBB v5](https://github.com/oomlout/oomlout_oobb_version_5).

The build reads every `parts/*/working.yaml` in
`C:/gh/oomp_electronic_panel_mount_version_5`. If that checkout is absent, it
uses a clone in `.deps/oomp_electronic_panel_mount_version_5`. Git ignores
`.deps/`. Update the chosen checkout to build from a newer catalog revision.

- `working_populate.py` loads [per-design records](config/part_details/).
  `working_oomp_populate.py` derives four entries per device and writes their
  definitions under `parts_source/`. Edit the fit and wall defaults in
  `holder_entries`. See the [rebuild procedure](README_AI.md).
- `working_pieces.py` publishes the individual nominal and printable files as
  numbered pieces. The box has a shared body and three alternative rear plates.
- `working_oomp.py` materializes the selected entries under `parts/`.
- `working_scad.py` writes nominal `true.scad` and `true.stl`, plus
  `3dpr.scad` and `3dpr.stl` with OOBB print allowances for mounting holes.
- `working_presentation.py` renders both exported meshes in Blender and builds
  the three installation booklets, standalone viewers and inventories. The device
  is a schematic envelope derived from the OOMP dimensions. The source catalog
  has no production mesh for the device. The cutter has a CAD-use guide in its README.
- `working_3mf.py` writes the combined project, the plate descriptions and the
  readable [print summary](output/main/README.md) in `output/main/`. Individual
  3MFs and their YAML indexes live next to the STLs in `parts/<id>/`. The box
  has three named plates, each with the same body and one rear plate. The cutter
  has its own optional print plate. Printed objects use the template's teal PLA.
- `working_navigation.py` generates the root and part READMEs and taxonomy pages.
  Each part's **Parts** section shows the 3MF, printer, material and plate choices
  from its plate index. The YAML records source STLs and slice checks. Each leaf
  includes the OOMP ID and byte-checked print STL.
  The cutter's leaf also includes the nominal solid for CAD subtraction.
- `working_verify.py` checks the source, part and leaf IDs, navigation mesh
  hashes, local README links, manuals and hardware links. It runs at the end
  of the full build and can also be run independently before upload.

Local IDs retain the device type, manufacturer and model. The style is followed
by holder width and height in 15 mm OOBB units, then depth in mm. For the cutter
only, the grid counts describe the smallest containing OOBB envelope. The full
source device ID, including its dimensions, remains in each record.

The layout and viewer in `presentation/` are adapted from Oom Lout's OOBB v5
presentation templates and wave-drive assembly book. The logo source comes
from `oomlout_media/logos/logo_vector_unshaded`. The build uses these bundled
assets offline. The cover links to the holder repository. The device and
fastener entries link to their OOMP catalog records.
For a CAD-only rebuild, pass `run_presentation=False`. The full default build
also refreshes the documentation. Intermediate renders live in ignored `.build/`.

The workshop photo lives at `source_file/image_main/working.jpg`.
`python working_navigation.py` rebuilds the README image and both catalogue
crops via the vendored OOBB generator at
`presentation/scripts/lib/working_image_main.py`.

Run `python make_all.py --slice` for a full release check in Bambu Studio.
Use `python working_3mf.py --slice` to rebuild and slice the print files from
existing production meshes. Pass `--filter <id-fragment>` to that command
for a per-design refresh. The `plates.yaml` files record the slicer results.

The hosted assembly viewers open on page 1, the front cover. The Pages workflow
deploys the standalone HTML from `main`. Each booklet places **Parts** on
page 3, followed by the instruction grid. Workshop notes and sketches appear
before the back cover when needed to complete the print signature.

## Fit and orientation

The center of the front opening is the origin. X runs across the face, Y runs
up, and positive Z points into the box. To use `cutout_only`, align its small
end with the front of your block and subtract it. All holders subtract that same
stepped shape. On a 3 mm panel, only the narrow section cuts the panel. The box
retains the shoulder and continues the pocket all the way through the back.

The narrow section uses the catalog's cutout width, height and depth. Behind it,
the pocket allows 0.5 mm per side beyond the larger of the device and opening
dimensions, and 1 mm beyond the catalog depth. These are editable allowances
for the device and its clips. Confirm them on a physical fit sample.

The catalog box depth is the assembled depth. The XY-SMH box is 41 mm deep,
including its 38 mm open body and 3 mm removable rear plate. The nominal
`true.scad` and `true.stl` show the bottom-opening plate installed.
The `3dpr.scad` and `3dpr.stl` print layout puts the body and all three rear
plates flat on the bed, with 8 mm between adjacent pieces. To print only one
configuration, use `body_3dpr.stl` and the rear plate STL of your choice. The default
`back_plate_3dpr.stl` has a bottom wire exit, `back_plate_electronics_3dpr.stl`
has the electronics window, and `back_plate_both_3dpr.stl` has both.
All panels and box pieces have 7 mm plan corners. The box front and rear plate
outside have 1.5 mm rim radii. The two mating rims are flat. The standalone
panels have rounded rims on both faces.

Slide one M3 nut in from the outside of each side rail. Fasten the rear plate
with two M3 × 12 mm countersunk screws from the rear. The plate and body share
the same M6 and M3 through-bores. Each screw occupies the middle M3 bore on
its side. With the fasteners removed, those two bores are also clear for the
full 41 mm. The bottom-center wire opening measures 30 mm across and 30 mm up
from the lower edge, with 7 mm upper corner radii.

Four M3 through-holes flank the bottom opening on 15 mm rows. The top-right
electronics window follows the 20.25 × 20.25 mm OOBB Electronics little spacer
with 3.75 mm corner radii. Two M3 through-holes match its lower side-pin pair,
30 mm apart and 7.5 mm below the window center. The dual-opening plate keeps
both mounting patterns. [OOBB Electronics spacer source](https://github.com/oomlout/oomlout_oobb_electronic_version_5/blob/main/working_scad.py)

Drop accessory nuts into the rear face using the open hex pockets made with
`clearance="top"`. Each pocket starts 0.55 mm from the inside face and includes
local overhang relief at the bore. Start the accessory screws from inside the
plate. Check the accessory outline against the enclosure when fitting it.
The two nuts holding the plate slide into the body rails using
`clearance="side"`. The guide slots run across the nut flats and measure
5.50 mm nominal or 5.75 mm in print mode. Both nut styles and the rear
countersinks use `overhang=True`. The screw illustration uses the OOMP
M3 × 12 countersunk catalog mesh.

To check both mesh modes for the flush joint, nut access, slot width,
countersinks, mounting bores and both cable paths, run
`python tests/test_rear_plate.py` with `trimesh` and `rtree` installed.

Vertical M6 centers lie at 15, 45, 75 mm and successive odd multiples of 15 mm
from the front. M3 infill uses the 7.5 mm offsets. The generator keeps holes
with enough material for the print diameter and a 1 mm wall around the pocket.
Vertical and front-to-back mounting holes can intersect.
