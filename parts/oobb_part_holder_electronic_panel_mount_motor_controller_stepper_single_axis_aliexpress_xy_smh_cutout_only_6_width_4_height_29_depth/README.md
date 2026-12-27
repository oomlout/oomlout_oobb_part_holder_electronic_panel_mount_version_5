<!-- oobb-presentation:start -->
# XY-SMH · Clip-in cutter

<!-- workshop:start -->
[Print project](working.3mf) · [Print layout](3dpr.stl)

[Recreate this exact design](README_AI.md) · [Project overview](../../README.md)
<!-- workshop:end -->

AI-generated CAD images and instructions. Errors possible.

## Summary

A positive CAD tool for cutting a clip-in pocket into a solid block.

[Nominal cutter STL](true.stl) · [Nominal SCAD](true.scad)

This is an entirely AI-generated coding project. The source code is largely unreadable by humans. The generated files are included so others can use and modify the designs with their own AI tools.

[![XY-SMH · Clip-in cutter in two CAD views](3dpr_presentation.png)](./)

## Details

**Full OOMP ID** `oobb_part_holder_electronic_panel_mount_motor_controller_stepper_single_axis_aliexpress_xy_smh_cutout_only_6_width_4_height_29_depth`

[Part folder](./) · [OOBB navigation](../../navigation_oobb/oobb/part/holder/electronic_panel_mount_motor_controller_stepper_single_axis_aliexpress_xy_smh/cutout_only/6_width/4_height/29_depth/) · [Source device](https://github.com/oomlout/oomp_electronic_panel_mount_version_5/tree/main/parts/electronic_panel_mount_motor_controller_stepper_single_axis_86_mm_width_45_mm_height_28_mm_depth_aliexpress_xy_smh)

| Dimension | Value |
| --- | --- |
| OOBB width × height | 6 × 4 grid units |
| Depth | 29 mm |
| Front opening | 81.6 × 40.6 mm |
| Clip shoulder | 3 mm |

The grid dimensions describe its bounding envelope. The cutter measures 87 × 46 × 29 mm.

[OOMP record](working.yaml) · [Print list](pieces.json) · [Rebuild notes](README_AI.md)

## Parts

Use the nominal cutter mesh for a CAD subtraction.

- [Clip-in cutter](part_1/) · [STL](part_1/3dpr.stl) · [SCAD](part_1/3dpr.scad) · Optional print · 3MF plate 1

### Print plates

Bambu Lab P1S · 0.4 mm nozzle · PLA

**[working.3mf](working.3mf)**

| Plate | Design | Pieces | Print notes |
| --- | --- | --- | --- |
| 1 | XY-SMH · Clip-in cutter | 1 | Optional print. Use the nominal STL for CAD subtraction. |

[Plate details (YAML)](plates.yaml)

## Assembly

1. Import the positive cutter alongside the block you want to machine or print.

2. Align its narrow end with the outside face of the block. The wider pocket extends inward along positive Z.

3. Subtract the cutter from the block. Inspect the opening and the retaining shoulder in section before exporting.
<!-- oobb-presentation:end -->
