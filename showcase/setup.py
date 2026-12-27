"""Arrange this project in millimetres. The studio supplies the Blender primitives."""
PART = ROOT / "parts" / "oobb_part_holder_electronic_panel_mount_motor_controller_stepper_single_axis_aliexpress_xy_smh_panel_8_width_6_height_3_depth"


def arrange(**kwargs):
    bench(255)
    box("Control enclosure","dark",(0,0,19),(121,91,38),3)
    mesh(PART/"3dpr.stl",pos=(0,0,38))
    box("XY-SMH bezel","white",(0,0,42),(86,45,2),.95)
    box("Display window","glass",(-10,0,43.3),(50,31,1),.48)
    for i in range(3):
        box("Display row","teal",(-15,8-8*i,43.84),(27-4*i,1.5,.09))
    disc("Dial","steel",(28,0,49),10,12,bevel=1)
    box("Dial index","ink",(28,6,55),(.65,5,.2))
    for x in (-52.5,52.5):
        for y in (-37.5,37.5):hardware("bolt25",(x,y,41))
    for j,c in enumerate(("wire","black","red")):
        cable("Control lead",c,[(50,20+j*5,16),(77,20+j*5,16),(98,38+j*5,4),(180,50+j*6,2)],2)
    camera(249,(0,0,25),(.62,-1.55,1.35))
