"""Check the local links, navigation copies and manuals before upload."""
import hashlib
import csv
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

import fitz
import yaml
from working_oomp_populate import REAR_PLATES
from working_pieces import source_hash


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_readme(page):
    body = page.read_text(encoding="utf-8")
    # Only prose contributes links. An embedded YAML record can contain arbitrary text.
    body = re.sub(r"^(`{3,})yaml\n.*?^\1$", "", body, flags=re.MULTILINE | re.DOTALL)
    urls = re.findall(r"\]\(([^)]+)\)", body) + re.findall(r'(?:src|href)="([^"]+)"', body)
    for url in urls:
        target = urlsplit(url)
        if target.scheme or not target.path:
            continue
        path = page.parent / unquote(target.path)
        if not path.exists():
            raise FileNotFoundError(f"Broken link in {page}: {url}")
        if target.fragment in ("assembly", "rear-plate-options"):
            destination = path / "README.md" if path.is_dir() else path
            heading = target.fragment.replace("-", " ").capitalize()
            if f"## {heading}" not in destination.read_text(encoding="utf-8"):
                raise ValueError(f"Missing {heading} heading at {destination}")


def check_print_index(root, folder):
    data = yaml.safe_load((folder / "plates.yaml").read_bytes())
    reports = {entry["file"]: entry for entry in data.get("slice_validation", [])}
    identities = []
    for volume in data["files"]:
        filename = volume["file"]
        assert sha256(folder / filename) == volume["sha256"], folder / filename
        rows = volume["plates"]
        assert 1 <= len(rows) <= 9, filename
        for local, plate in enumerate(rows, 1):
            identities.append(plate["part_id"])
            assert (plate["plate"], plate["catalogue_plate"]) == (local, len(identities)), plate
            assert [sha256(root / source) for source in plate["source_stls"]] == plate["source_sha256"], plate
        if reports:
            report = reports[filename]
            assert report["sha256"] == volume["sha256"], filename
            for plate, result in zip(rows, report["plates"], strict=True):
                assert result["plate"] == plate["plate"] and result["objects"] == plate["printed_pieces"], plate
                assert result["gcode_bytes"] and not result["warnings"], result
    assert data["total_plates"] == len(identities), folder
    return identities


def check_pieces(root, folder, record):
    definition = yaml.safe_load((root/"config/part_details"/folder.name/"working.yaml").read_bytes())
    rows = json.loads((folder/"pieces.json").read_bytes())
    assert definition["printed_pieces"] == record["printed_pieces"]
    assert {leaf.name for leaf in folder.glob("part_*") if leaf.is_dir()} == {p["folder"] for p in rows}
    for spec, row in zip(record["printed_pieces"], rows, strict=True):
        assert all(row[k] == v for k,v in spec.items())
        leaf = folder / f"part_{spec['index']}"
        assert row["parent"] == folder.name and row["folder"] == leaf.name
        assert yaml.safe_load((leaf / "piece.yaml").read_bytes()) == row
        for name in ("3dpr.stl", "true.stl", "3dpr.scad", "true.scad"):
            assert source_hash(folder / (spec["prefix"]+name)) == source_hash(leaf/name) == row["hashes"][name]
        assert sha256(leaf / "3dpr.png") == row["preview_sha256"]
        check_readme(leaf / "README.md")
    check_readme(folder / "README_AI.md")
    projects = yaml.safe_load((folder/"plates.yaml").read_bytes())
    for volume in projects["files"]:
        for plate in volume["plates"]:
            selected = [item for item in rows if plate["catalogue_plate"] in item["plates"]]
            assert len(selected) == plate["printed_pieces"]
            assert [item["hashes"]["3dpr.stl"] for item in selected] == plate["source_sha256"]


def check_inventory(root, assembly, manifest):
    for name, expected in manifest["source_hashes"].items():
        assert source_hash(root/name) == expected, name
    with (assembly/"parts.csv").open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == len(manifest["parts"])
    assert sum(int(row["quantity"]) for row in rows) == manifest["physical_item_count"]
    for row in rows:
        item = manifest["parts"][row["key"]]
        assert item["id"] == row["id"] and item["source_url"] == row["source_url"]
        assert int(row["quantity"]) == item["quantity"]
        if row["key"] in manifest["printed_keys"]:
            assert (root/"parts"/item["id"]/"piece.yaml").is_file()
            assert row["steps"] == str(item["step"])
    with fitz.open(assembly/"assembly_instructions.pdf") as book:
        for page in (2,3):
            assert {row["source_url"] for row in rows} == {link["uri"] for link in book[page].get_links()}
        if manifest["rear_options"]:
            assert {p["source_url"] for p in manifest["rear_options"]} == {link["uri"] for link in book[1].get_links()}
            with (assembly/"options.csv").open(encoding="utf-8-sig", newline="") as stream:
                selections = list(csv.DictReader(stream))
            assert len(selections) == len(rows) * len(REAR_PLATES)
            for number, rear in enumerate(manifest["rear_options"], 1):
                expected_ids = {row["id"] for row in rows if row["key"] != "plate"} | {rear["id"]}
                choice = [p for p in selections if int(p["plate"]) == number]
                assert {p["id"] for p in choice} == expected_ids
                assert sum(int(p["quantity"]) for p in choice) == manifest["physical_item_count"]
                assert [int(p["optional_accessory_nuts"]) for p in choice if p["key"] == "plate"] == [rear["accessory_nuts"]]


def main(**kwargs):
    root = Path(kwargs.get("root", ".")).resolve()
    nav = root / "navigation_oobb"
    leaves = {}
    for marker in nav.rglob("oomp_id.txt"):
        part_id = marker.read_text(encoding="utf-8").strip()
        if part_id in leaves:
            raise ValueError(f"Repeated navigation leaf for {part_id}")
        leaves[part_id] = marker.parent
    source_ids = {p.parent.name for p in (root / "parts_source").glob("*/working.yaml")}
    records = sorted((root / "parts").glob("*/working.yaml"))
    if source_ids != set(leaves) or source_ids != {p.parent.name for p in records}:
        raise ValueError("Source, canonical and navigation ID sets differ")
    expected_plates = []
    for path in records:
        record = yaml.safe_load(path.read_text(encoding="utf-8"))
        folder = path.parent
        taxonomy_id = "_".join(record[f"taxonomy_{i}"] for i in range(1, 16) if record.get(f"taxonomy_{i}"))
        if taxonomy_id != record["id"] or taxonomy_id != folder.name:
            raise ValueError(f"Taxonomy and folder disagree at {folder}")
        for mode in ("true", "3dpr"):
            for name in (f"{mode}.scad", f"{mode}.stl", f"{mode}_presentation.png"):
                if (folder / name).stat().st_size == 0:
                    raise ValueError(f"Empty production file: {folder / name}")
        cutter = record["taxonomy_5"] == "cutout_only"
        check_pieces(root, folder, record)
        for mesh in (("3dpr.stl", "true.stl") if cutter else ("3dpr.stl",)):
            if sha256(folder / mesh) != sha256(leaves[taxonomy_id] / mesh):
                raise ValueError(f"Stale leaf mesh: {taxonomy_id}/{mesh}")
        print_plates = [taxonomy_id] * (len(REAR_PLATES) if record["taxonomy_5"] == "box_width_only" else 1)
        assert check_print_index(root, folder) == print_plates, folder
        expected_plates.extend(print_plates)
        if record["taxonomy_5"] == "box_width_only":
            for mode in ("true", "3dpr"):
                for extension in ("scad", "stl"):
                    for prefix in ("body_", *REAR_PLATES):
                        if not (folder / f"{prefix}{mode}.{extension}").stat().st_size:
                            raise ValueError(f"Empty {prefix}{mode}.{extension}")
                for prefix in REAR_PLATES:
                    if not (folder / f"{prefix}{mode}_presentation.png").stat().st_size:
                        raise ValueError(f"Missing preview for {prefix}{mode}")
            for prefix in ("body_", *REAR_PLATES):
                name = f"{prefix}3dpr.stl"
                if sha256(folder / name) != sha256(leaves[taxonomy_id] / name):
                    raise ValueError(f"Stale navigation mesh {name}")
        if not cutter:
            assembly = folder / "assembly"
            manifest = json.loads((assembly / "assembly_manifest.json").read_text(encoding="utf-8"))
            check_inventory(root, assembly, manifest)
            if manifest["production_stl_sha256"] != sha256(folder / "3dpr.stl"):
                raise ValueError(f"Stale illustrated geometry: {taxonomy_id}")
            if record["taxonomy_5"] == "box_width_only":
                if manifest["body_stl_sha256"] != sha256(folder / "body_3dpr.stl"):
                    raise ValueError("Stale body in box booklet")
                for prefix in REAR_PLATES:
                    if manifest["rear_plate_stl_sha256"][prefix] != sha256(folder / f"{prefix}3dpr.stl"):
                        raise ValueError(f"Stale rear plate in box booklet: {prefix}")
            report = json.loads((assembly / "validation.json").read_text(encoding="utf-8"))
            assert manifest["book"]["viewer_start"] == "page-01"
            assert report["page_roles"][:4] == ["cover", "details", "parts", "instructions"]
            assert report["parts_summary_page"] == 3
            for ext in ("pdf", "html"):
                if sha256(assembly / f"assembly_instructions.{ext}") != report[f"{ext}_sha256"]:
                    raise ValueError(f"Stale assembly {ext}: {taxonomy_id}")
            with fitz.open(assembly / "assembly_instructions.pdf") as book:
                assert len(book) == report["page_count"] and len(book) % 4 == 0
                links = [link.get("uri") for page in book for link in page.get_links()]
                if record["source_device_url"] not in links:
                    raise ValueError(f"Missing device catalog link in {assembly}")
                if manifest["book"]["project_url"] not in [item.get("uri") for item in book[0].get_links()]:
                    raise ValueError(f"Missing project link on the cover of {assembly}")
        check_readme(folder / "README.md")
    for page in nav.rglob("README.md"):
        check_readme(page)
    check_readme(root / "README.md")
    check_readme(root / "README_AI.md")
    check_readme(root / "BUILD.md")
    check_readme(root / "output/main/README.md")
    assert check_print_index(root, root / "output/main") == expected_plates
    print(f"Verified {len(records)} catalog entries, {len(expected_plates)} combined print plates and their part files, "
          "navigation meshes, README links and installation books.")


if __name__ == "__main__":
    main()
