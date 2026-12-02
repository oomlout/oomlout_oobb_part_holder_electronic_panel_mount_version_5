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
from print_project_readmes import update_print_links

from working_presentation import REAR_PLATES

TITLE = "OOBB electronic panel mounts"


def build_plates():
    for folder in sorted((ROOT / "parts").iterdir()):
        metadata = folder / "working.yaml"
        if not metadata.is_file():
            continue
        record = yaml.safe_load(metadata.read_bytes())
        variant = record["oobb_details"]["variant"]
        title = f"{record['device_label']} / {variant.replace('_', ' ')}"
        for suffix in (REAR_PLATES if variant == "box_width_only" else ("",)):
            files = [folder / ("body_3dpr.stl" if suffix else "3dpr.stl")]
            names = ["Holder"]
            plate_name = title
            if suffix:
                files.append(folder / f"{suffix}3dpr.stl")
                names.append(suffix.removesuffix("_").replace("_", " ").title())
                plate_name += " / " + names[-1]
            yield SummaryPlate(
                folder.name, plate_name,
                [(name, trimesh.load_mesh(file)) for name, file in zip(names, files, strict=True)],
                [file.relative_to(ROOT).as_posix() for file in files],
                "Print one holder and the selected rear plate where applicable.",
            )


def main(**kwargs):
    kwargs.setdefault("filter", "")
    kwargs.setdefault("slice_profiles", False)
    plates = [plate for plate in build_plates() if kwargs["filter"] in plate.part_id]
    indexes = publish_print_projects(
        plates=plates, repo_root=ROOT, title=TITLE,
        template=ROOT / "source_file/print_profiles/default.3mf",
        full_catalogue=not kwargs["filter"],
    )
    update_print_links(ROOT, indexes)
    if kwargs["slice_profiles"]:
        slice_print_projects(indexes)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--filter", default="")
    parser.add_argument("--slice", action="store_true", dest="slice_profiles")
    main(**vars(parser.parse_args()))
