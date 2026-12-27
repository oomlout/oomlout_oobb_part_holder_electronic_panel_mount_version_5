"""Publish one standalone file set for each printable holder or cutter."""
from pathlib import Path
import hashlib
import shutil

import trimesh
import yaml

from working_populate import DIRECTORY
import working_printed_pieces as printed

ROOT = Path(__file__).resolve().parent


def source_hash(path):
    data = path.read_bytes()
    if path.suffix in (".py", ".yaml", ".json", ".txt", ".scad", ".html", ".svg"):
        data = data.replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()


def publish(**kwargs):
    folder = Path(kwargs["folder"])
    raw = Path(kwargs["raw"])
    record = kwargs["record"]
    directory = Path(kwargs.get("definition_dir", DIRECTORY))
    definition = yaml.safe_load((directory / folder.name / "working.yaml").read_bytes())
    source = yaml.safe_load((folder.parents[1] / "parts_source" / folder.name / "working.yaml").read_bytes())
    if (definition["id"] != folder.name or record["printed_pieces"] != definition["printed_pieces"]
            or source["printed_pieces"] != record["printed_pieces"] or source["oobb_details"] != record["oobb_details"]):
        raise ValueError(f"Repopulate {folder.name} before publishing the prints")
    rows = printed.describe(folder, record["printed_pieces"])
    for row, spec in zip(rows, record["printed_pieces"], strict=True):
        prefix = spec["prefix"]
        leaf = folder / row["folder"]
        leaf.mkdir(exist_ok=True)
        preview = raw / "angle.png"
        if prefix.startswith("back_plate"):
            if prefix != "back_plate_":
                preview = raw / prefix.rstrip("_") / "outside_plate.png"
            else:
                preview = raw / "outside_plate.png"
            row["usage"] = (f"Choose plate {spec['plates'][0]} in the box 3MF for this rear and one body. "
                            "The nut pockets and countersinks face out.")
            row["accessory_nuts"] = spec["accessory_nuts"]
        elif prefix == "body_":
            row["usage"] = "Use one body with any one of the three rear plates. Each box 3MF plate already includes this body."
        elif row["role"] == "cutter":
            row["usage"] = "Use the nominal STL for CAD subtraction. Printing the cutter is optional."
        else:
            row["usage"] = "Print once for one panel. The controller is purchased separately."
        row.update(plates=spec["plates"], prefix=prefix)
        shutil.copyfile(preview, leaf / "3dpr.png")
        hashes = {}
        for name in ("3dpr.stl", "3dpr.scad", "true.stl", "true.scad"):
            path = folder / (prefix+name)
            shutil.copyfile(path, leaf / name)
            hashes[name] = source_hash(path)
        mesh = trimesh.load_mesh(leaf/"3dpr.stl")
        if not mesh.is_volume or mesh.body_count != 1 or abs(mesh.bounds[0,2]) > .001:
            raise ValueError(f"Expected one closed printable body at {leaf}")
        row.update(hashes=hashes, preview_sha256=source_hash(leaf/"3dpr.png"))
        (leaf/"piece.yaml").write_text(yaml.safe_dump(row, allow_unicode=True, sort_keys=False),
                                       encoding="utf-8", newline="\n")
    return printed.write_exports(folder, rows)


def guide_piece(row, project_url, key):
    item = printed.book_part(row, project_url)
    item.update(key=key, source_url=item["identity_source"], plates=row["plates"], step=row["step"],
                accessory_nuts=row.get("accessory_nuts", 0))
    return item


def source_hashes(folder):
    files = ["working_populate.py", "working_oomp_populate.py", "working_oomp.py", "working_scad.py",
             "working_printed_pieces.py", "working_pieces.py", "working_presentation.py", "working_render_cache.py",
             "working_3mf.py", "oomp_labels.py", "bip_39_wordlist.txt",
             f"config/part_details/{folder.name}/working.yaml", f"parts_source/{folder.name}/working.yaml"]
    for path in sorted((ROOT/"presentation").glob("*")):
        if path.suffix in (".py", ".svg", ".html", ".glb"):
            files.append(path.relative_to(ROOT).as_posix())
    for pattern in ("working.yaml", "pieces.json", "*3dpr.stl", "part_*/3dpr.png"):
        files.extend(p.relative_to(ROOT).as_posix() for p in sorted(folder.glob(pattern)))
    return {name:source_hash(ROOT/name) for name in files}
