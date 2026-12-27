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
        for number, suffix in enumerate(REAR_PLATES if variant == "box_width_only" else ("",), 1):
            selected = [p for p in record["printed_pieces"] if number in p["plates"]]
            prefixes = [p["prefix"] for p in selected]
            if prefixes != (["body_", suffix] if suffix else [""]):
                raise ValueError(f"Invalid print selection for {identity} plate {number}")
            files = [folder / f"{prefix}3dpr.stl" for prefix in prefixes]
            names = ["Holder"]
            plate_name = title
            notes = "Print in the supplied orientation."
            if suffix:
                option = selected[1]["name"]
                names = ["Box body", f"Rear plate · {option}"]
                plate_name += f" · {option}"
                notes = "Box body and one rear plate."
            elif variant == "cutout_only":
                names = ["Clip-in cutter"]
                notes = "Optional print. Use the nominal STL for CAD subtraction."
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
