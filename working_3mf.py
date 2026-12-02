"""Build the combined and per-design editable P1S projects."""
import argparse
from pathlib import Path
import sys

import trimesh
import yaml

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "components/print_profiles"))
from print_projects import publish_print_projects, slice_print_projects
from project_summary import SummaryPlate
from working_oomp_populate import REAR_PLATES
from working_presentation import NAMES

TITLE = "OOBB electronic panel mounts"


def build_plates(**kwargs):
    kwargs.setdefault("filter", "")
    plates = []
    for source in sorted((ROOT / "parts_source").glob("*/working.yaml")):
        identity = source.parent.name
        if kwargs["filter"] not in identity:
            continue
        folder = ROOT / "parts" / identity
        record = yaml.safe_load((folder / "working.yaml").read_bytes())
        variant = record["oobb_details"]["variant"]
        device = record["device_label"].replace("_", "-").upper()
        title = f"{device} · {NAMES[variant]}"
        for suffix in (REAR_PLATES if variant == "box_width_only" else ("",)):
            files = [folder / ("body_3dpr.stl" if suffix else "3dpr.stl")]
            names = ["Holder"]
            plate_name = title
            notes = "Print one holder with the supplied orientation."
            if suffix:
                files.append(folder / f"{suffix}3dpr.stl")
                option = REAR_PLATES[suffix]["label"]
                names = ["Box body", f"Rear plate · {option}"]
                plate_name += f" · {option}"
                notes = "Print the body and this rear plate. Fit two M3 × 12 mm countersunk screws and two M3 nuts."
            elif variant == "cutout_only":
                names = ["Clip-in cutter"]
                notes = "Optional print of the cutter shape. Use the nominal STL for CAD subtraction."
            plates.append(SummaryPlate(
                identity, plate_name,
                [(name, trimesh.load_mesh(file)) for name, file in zip(names, files, strict=True)],
                [file.relative_to(ROOT).as_posix() for file in files],
                notes, filaments=[2] * len(files),
            ))
    return plates


def main(**kwargs):
    kwargs.setdefault("filter", "")
    kwargs.setdefault("slice_profiles", False)
    kwargs.setdefault("publish_readme", True)
    plates = build_plates(filter=kwargs["filter"])
    indexes = publish_print_projects(
        plates=plates, repo_root=ROOT, title=TITLE,
        template=ROOT / "source_file/print_profiles/default.3mf",
        full_catalogue=not kwargs["filter"],
    )
    if kwargs["slice_profiles"]:
        slice_print_projects(indexes)
    if kwargs["publish_readme"]:
        from working_navigation import main as publish_navigation

        publish_navigation()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--filter", default="")
    parser.add_argument("--slice", action="store_true", dest="slice_profiles")
    main(**vars(parser.parse_args()))
