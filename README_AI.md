# Rebuild the XY-SMH holders

Run from the checkout root with the dependencies in [BUILD.md](BUILD.md). Keep the external device catalogue as the authority for device dimensions.

1. Edit [holder defaults and installation steps](working_oomp_populate.py) or the [per-design records](config/part_details/). A record's `parameters` can override local fit values such as `clip_clearance_mm`. Keep the full ID and piece numbers stable.
2. Run `python make_all.py --slice`. The populate stage creates records for new catalogue devices. The working_oomp stage materialises full IDs before OpenSCAD, Blender, numbered print files, guides, editable 3MFs, slicing, navigation and verification. Blender reuses a view group only when the inputs and all its output hashes match.
3. Run `python working_verify.py`, `python tests/test_rear_plate.py` and `python -m pytest tests`. Install Playwright with Chromium to run `python action_check_viewers.py`. After deployment run `python action_check_viewers.py --live`.

## Release checks

Each box plate contains the same body and exactly one rear panel. The default CSV describes the illustrated first plate. Filter the options CSV by plate number for the other builds. Optional accessory nuts are separate from the two body nuts.

The positive cutter is an optional tool for CAD subtraction. It has its own nominal and printable files and stays outside the three installed assemblies. The device is a dimensional envelope. Clip travel and physical fit need a sample print.
