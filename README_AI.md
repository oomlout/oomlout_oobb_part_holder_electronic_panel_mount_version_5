# Rebuild the XY-SMH holders

<!-- workshop:start -->
## Recreate the featured design

[Design](parts/oobb_part_holder_electronic_panel_mount_motor_controller_stepper_single_axis_aliexpress_xy_smh_panel_8_width_6_height_3_depth/README.md) · [Part notes](parts/oobb_part_holder_electronic_panel_mount_motor_controller_stepper_single_axis_aliexpress_xy_smh_panel_8_width_6_height_3_depth/README_AI.md) · [Edit inputs](config/part_details/oobb_part_holder_electronic_panel_mount_motor_controller_stepper_single_axis_aliexpress_xy_smh_panel_8_width_6_height_3_depth/working.yaml) · [Resolved record](parts/oobb_part_holder_electronic_panel_mount_motor_controller_stepper_single_axis_aliexpress_xy_smh_panel_8_width_6_height_3_depth/working.yaml) · [Populated record](parts_source/oobb_part_holder_electronic_panel_mount_motor_controller_stepper_single_axis_aliexpress_xy_smh_panel_8_width_6_height_3_depth/working.yaml)

Full ID `oobb_part_holder_electronic_panel_mount_motor_controller_stepper_single_axis_aliexpress_xy_smh_panel_8_width_6_height_3_depth`

Input | Value
---|---
`source_oomp_id` | `electronic_panel_mount_motor_controller_stepper_single_axis_86_mm_width_45_mm_height_28_mm_depth_aliexpress_xy_smh`
`variant` | `panel`

Run from the repository root with Python 3.12 and OpenSCAD on PATH. The output goes to `build/recreate/` under this ID. This exports the committed geometry. Use the source workflow below after changing parameters.

```python
from pathlib import Path
import subprocess
import shutil

part = Path("parts") / "oobb_part_holder_electronic_panel_mount_motor_controller_stepper_single_axis_aliexpress_xy_smh_panel_8_width_6_height_3_depth"
output = Path("build") / "recreate" / part.name
output.mkdir(parents=True, exist_ok=True)
cad = shutil.which("openscad")
if not cad:
    raise FileNotFoundError("OpenSCAD")
files = ['3dpr.scad', 'part_1/3dpr.scad']
for name in files:
    dst = output / Path(name).with_suffix(".stl")
    dst.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([cad, "-o", str(dst), str(part / name)], check=True)
    assert dst.stat().st_size > 84, dst
```

After editing the definition, run this in the project Python environment. A selected build can also refresh shared outputs.

~~~python
from action_make_all import main
main(filter='oobb_part_holder_electronic_panel_mount_motor_controller_stepper_single_axis_aliexpress_xy_smh_panel_8_width_6_height_3_depth')
~~~

**Check the result** — Compare the cutout and clip positions against the actual controller. For the enclosed variant, check rear clearance with the intended cable exit. The pictured panel has an 81.6 × 40.6 mm opening. Check the body separately from the 86 × 45 mm bezel.

[Layout SCAD](parts/oobb_part_holder_electronic_panel_mount_motor_controller_stepper_single_axis_aliexpress_xy_smh_panel_8_width_6_height_3_depth/3dpr.scad) · [Layout STL](parts/oobb_part_holder_electronic_panel_mount_motor_controller_stepper_single_axis_aliexpress_xy_smh_panel_8_width_6_height_3_depth/3dpr.stl) · [Printer project](parts/oobb_part_holder_electronic_panel_mount_motor_controller_stepper_single_axis_aliexpress_xy_smh_panel_8_width_6_height_3_depth/working.3mf) · [Plate assignments](parts/oobb_part_holder_electronic_panel_mount_motor_controller_stepper_single_axis_aliexpress_xy_smh_panel_8_width_6_height_3_depth/plates.yaml) · [Assembly PDF](parts/oobb_part_holder_electronic_panel_mount_motor_controller_stepper_single_axis_aliexpress_xy_smh_panel_8_width_6_height_3_depth/assembly/assembly_instructions.pdf) · [First of 1 indexed pieces](parts/oobb_part_holder_electronic_panel_mount_motor_controller_stepper_single_axis_aliexpress_xy_smh_panel_8_width_6_height_3_depth/part_1/)

## Rebuild the documentation

Edit the full-ID YAML in `config/part_details/` and preserve its taxonomy.

Edit [working_ai.yaml](working_ai.yaml) for descriptions, links and individual design notes. The [templates](showcase/templates/) control the layout. Install the documentation dependencies with `python -m pip install -r showcase/requirements.txt`.

Each design has its own `parts/<full-id>/README_AI.md`. Run `python working_showcase.py` to refresh the workshop sections and `python working_showcase.py --check` to detect drift. Run `python working_showcase.py --render` to rebuild the [Blender scene](showcase/workshop.blend).
<!-- workshop:end -->

Run from the checkout root with the dependencies in [BUILD.md](BUILD.md). Keep the external device catalogue as the authority for device dimensions.

1. Edit [holder defaults and installation steps](working_oomp_populate.py) or the [per-design records](config/part_details/). A record's `parameters` can override local fit values such as `clip_clearance_mm`. Keep the full ID and piece numbers stable.
2. Run `python make_all.py --slice`. The populate stage creates records for new catalogue devices. The working_oomp stage materialises full IDs before OpenSCAD, Blender, numbered print files, guides, editable 3MFs, slicing, navigation and verification. Blender reuses a view group only when the inputs and all its output hashes match.
3. Run `python working_verify.py`, `python tests/test_rear_plate.py` and `python -m pytest tests`. Install Playwright with Chromium to run `python action_check_viewers.py`. After deployment run `python action_check_viewers.py --live`.

## Release checks

Each box plate contains the same body and exactly one rear panel. The default CSV describes the illustrated first plate. Filter the options CSV by plate number for the other builds. Optional accessory nuts are separate from the two body nuts.

The positive cutter is an optional tool for CAD subtraction. It has its own nominal and printable files and stays outside the three installed assemblies. The device is a dimensional envelope. Clip travel and physical fit need a sample print.
