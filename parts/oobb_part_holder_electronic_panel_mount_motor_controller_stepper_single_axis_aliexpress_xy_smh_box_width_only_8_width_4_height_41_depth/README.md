<!-- oobb-presentation:start -->
# XY-SMH · Side-mount box

<!-- workshop:start -->
[Open assembly guide](https://oomlout.github.io/oomlout_oobb_part_holder_electronic_panel_mount_version_5/parts/oobb_part_holder_electronic_panel_mount_motor_controller_stepper_single_axis_aliexpress_xy_smh_box_width_only_8_width_4_height_41_depth/assembly/assembly_instructions.html) · [Full assembly guide (PDF)](assembly/assembly_instructions.pdf) · [Print project](working.3mf) · [Print layout](3dpr.stl)

[Recreate this exact design](README_AI.md) · [Project overview](../../README.md)
<!-- workshop:end -->

AI-generated CAD images and instructions. Errors possible.

## Summary

An open-backed box with three interchangeable rear plates.

[Open viewer](https://oomlout.github.io/oomlout_oobb_part_holder_electronic_panel_mount_version_5/parts/oobb_part_holder_electronic_panel_mount_motor_controller_stepper_single_axis_aliexpress_xy_smh_box_width_only_8_width_4_height_41_depth/assembly/assembly_instructions.html) · [Offline HTML](https://raw.githubusercontent.com/oomlout/oomlout_oobb_part_holder_electronic_panel_mount_version_5/main/parts/oobb_part_holder_electronic_panel_mount_motor_controller_stepper_single_axis_aliexpress_xy_smh_box_width_only_8_width_4_height_41_depth/assembly/assembly_instructions.html) · [PDF](assembly/assembly_instructions.pdf) · [Parts CSV](assembly/parts.csv) · [Three options CSV](assembly/options.csv)

This is an entirely AI-generated coding project. The source code is largely unreadable by humans. The generated files are included so others can use and modify the designs with their own AI tools.

[![XY-SMH · Side-mount box in two CAD views](3dpr_presentation.png)](./)

## Details

**Full OOMP ID** `oobb_part_holder_electronic_panel_mount_motor_controller_stepper_single_axis_aliexpress_xy_smh_box_width_only_8_width_4_height_41_depth`

[Part folder](./) · [OOBB navigation](../../navigation_oobb/oobb/part/holder/electronic_panel_mount_motor_controller_stepper_single_axis_aliexpress_xy_smh/box_width_only/8_width/4_height/41_depth/) · [Source device](https://github.com/oomlout/oomp_electronic_panel_mount_version_5/tree/main/parts/electronic_panel_mount_motor_controller_stepper_single_axis_86_mm_width_45_mm_height_28_mm_depth_aliexpress_xy_smh)

| Dimension | Value |
| --- | --- |
| OOBB width × height | 8 × 4 grid units |
| Depth | 41 mm |
| Front opening | 81.6 × 40.6 mm |
| Clip shoulder | 3 mm |

The assembled depth includes a 38 mm open body and a 3 mm rear plate. The [print layout](3dpr.stl) contains the body and all three rear plates as separate pieces on the bed. For a single configuration, use the [body-only STL](body_3dpr.stl) and one plate STL below.

The flat faces mate together, with a 1.5 mm edge radius on the front of the box and the outside of the rear plate. The two rear screws occupy one M3 through-bore on each side when fitted.

### Rear plate options

| Plate | Opening | Optional M3 nuts | Files |
| --- | --- | --- | --- |
| 1 · [Bottom wire opening](part_2/) | 30 × 30 mm bottom wire exit | 4 | [Print STL](back_plate_3dpr.stl) · [Both faces](back_plate_3dpr_presentation.png) |
| 2 · [OOBB Electronics window](part_3/) | 20.25 × 20.25 mm electronics window at the top right, viewed from the rear | 2 | [Print STL](back_plate_electronics_3dpr.stl) · [Both faces](back_plate_electronics_3dpr_presentation.png) |
| 3 · [Both openings](part_4/) | 30 × 30 mm bottom wire exit and 20.25 × 20.25 mm electronics window at the top right, viewed from the rear | 6 | [Print STL](back_plate_both_3dpr.stl) · [Both faces](back_plate_both_3dpr_presentation.png) |

Drop accessory nuts into the hex pockets from the rear. Fit the accessory and start its screws from the inside before installing the rear plate. The two nuts that secure the rear plate slide into the box rails from the sides.

The electronics window and its two M3 mounting points use the lower pair of side pins from the 3 × 3 little spacer. [OOBB Electronics source](https://github.com/oomlout/oomlout_oobb_electronic_version_5/blob/main/working_scad.py)

![Both faces of the dual-opening plate](back_plate_both_3dpr_presentation.png)

[OOMP record](working.yaml) · [Print list](pieces.json) · [Rebuild notes](README_AI.md)

## Parts

One printed body, one rear plate, one [XY-SMH](https://github.com/oomlout/oomp_electronic_panel_mount_version_5/tree/main/parts/electronic_panel_mount_motor_controller_stepper_single_axis_86_mm_width_45_mm_height_28_mm_depth_aliexpress_xy_smh), two M3 × 12 mm countersunk screws and two M3 hex nuts. Add four M3 nuts for a bottom patch panel or two for an OOBB Electronics plate. Use six if fitting both accessories.

Print one plate from the box 3MF. Plate 1 is illustrated. The other two rear plates substitute at step 4. Filter the options CSV by plate number. Accessory nuts are additional to the two body nuts.

- [Box body](part_1/) · [STL](part_1/3dpr.stl) · [SCAD](part_1/3dpr.scad) · Step 1 · 3MF plate 1, 2, 3
- [Bottom wire opening](part_2/) · [STL](part_2/3dpr.stl) · [SCAD](part_2/3dpr.scad) · Step 4 · 3MF plate 1
- [OOBB Electronics window](part_3/) · [STL](part_3/3dpr.stl) · [SCAD](part_3/3dpr.scad) · Step 4 · 3MF plate 2
- [Both openings](part_4/) · [STL](part_4/3dpr.stl) · [SCAD](part_4/3dpr.scad) · Step 4 · 3MF plate 3

### Print plates

Bambu Lab P1S · 0.4 mm nozzle · PLA

**[working.3mf](working.3mf)**

| Plate | Design | Pieces | Print notes |
| --- | --- | --- | --- |
| 1 | XY-SMH · Side-mount box · Bottom wire opening | 2 | Box body and one rear plate. |
| 2 | XY-SMH · Side-mount box · OOBB Electronics window | 2 | Box body and one rear plate. |
| 3 | XY-SMH · Side-mount box · Both openings | 2 | Box body and one rear plate. |

[Plate details (YAML)](plates.yaml)

## Assembly

1. Print the body and your choice of rear plate. Slide one M3 nut into the middle side slot on each body rail.

   [Box body](part_1/)

   <a href="assembly/cards/step_01.png"><img src="assembly/cards/step_01.png" width="310" alt="Installation step 1"></a>

2. With the device disconnected, align its body with the opening. Keep the bezel outside the holder.

   <a href="assembly/cards/step_02.png"><img src="assembly/cards/step_02.png" width="310" alt="Installation step 2"></a>

3. Press the body straight into the opening until the bezel sits flat. Check that the clips engage before mounting the holder.

   <a href="assembly/cards/step_03.png"><img src="assembly/cards/step_03.png" width="310" alt="Installation step 3"></a>

4. If fitting an accessory, drop its M3 nuts into the plate from the rear and fasten the accessory from inside. Route the wires, seat the flat faces together, and fit two M3 × 12 mm countersunk screws from the rear.

   Choose one of [Bottom wire opening](part_2/) · [OOBB Electronics window](part_3/) · [Both openings](part_4/)

   <a href="assembly/cards/step_04.png"><img src="assembly/cards/step_04.png" width="310" alt="Installation step 4"></a>

The gray shape represents the catalog device envelope. Clip travel and physical fit still need a sample print.

[Open assembly viewer](https://oomlout.github.io/oomlout_oobb_part_holder_electronic_panel_mount_version_5/parts/oobb_part_holder_electronic_panel_mount_motor_controller_stepper_single_axis_aliexpress_xy_smh_box_width_only_8_width_4_height_41_depth/assembly/assembly_instructions.html) · [Printable PDF](assembly/assembly_instructions.pdf)
<!-- oobb-presentation:end -->
