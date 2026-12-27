"""Check the editable definitions, catalogue and saved print selections."""
from pathlib import Path
from zipfile import ZipFile
import xml.etree.ElementTree as ET

import pytest
import yaml
import working_populate
import working_oomp
import working_verify

ROOT = Path(__file__).resolve().parents[1]


def test_regenerate(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    ids = working_populate.main()
    working_oomp.main(part_ids=ids)
    assert set(ids) == {p.parent.name for p in ROOT.glob("config/part_details/*/working.yaml")}
    for identity in ids:
        for parent in ("parts_source", "parts"):
            path = Path(parent) / identity / "working.yaml"
            assert yaml.safe_load(path.read_bytes()) == yaml.safe_load((ROOT / path).read_bytes())


def test_filtered_edits_and_protected_indices(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    options = dict(definition_dir=tmp_path / "definitions", part_filter="box_width_only")
    identity, = working_populate.main(**options)
    path = options["definition_dir"] / identity / "working.yaml"
    definition = yaml.safe_load(path.read_bytes())
    definition["parameters"]["clip_clearance_mm"] = .6
    path.write_text(yaml.safe_dump(definition), encoding="utf-8")
    working_populate.main(**options)
    part = Path("parts_source") / identity / "working.yaml"
    assert yaml.safe_load(part.read_bytes())["oobb_details"]["cavity_width_mm"] == pytest.approx(87.2)
    definition["printed_pieces"][1]["index"] = 3
    path.write_text(yaml.safe_dump(definition), encoding="utf-8")
    with pytest.raises(ValueError, match="print number"):
        working_populate.main(**options)
    assert list(Path("parts_source").iterdir()) == [part.parent]


def metadata(node):
    return {m.get("key"): m.get("value") for m in node.findall("metadata") if m.get("key")}


def test_published_selections():
    working_verify.main(root=ROOT)
    projects = [*ROOT.glob("parts/*/plates.yaml"), ROOT / "output/main/plates.yaml"]
    individual, combined = {}, {}
    for path in projects:
        data = yaml.safe_load(path.read_bytes())
        for volume, report in zip(data["files"], data["slice_validation"], strict=True):
            with ZipFile(path.parent / volume["file"]) as z:
                xml = ET.fromstring(z.read("Metadata/model_settings.config"))
            objects = {o.get("id"):metadata(o) for o in xml.findall("object")}
            for entry, node, result in zip(volume["plates"], xml.findall("plate"), report["plates"], strict=True):
                assert metadata(node)["plater_name"] == entry["name"]
                assert int(metadata(node)["plater_id"]) == entry["plate"]
                rows = []
                for instance in node.findall("model_instance"):
                    obj = objects[metadata(instance)["object_id"]]
                    rows.append(dict(name=obj["name"],filament=int(obj["extruder"])))
                assert rows == entry["objects"]
                assert len(rows) == entry["printed_pieces"] == result["objects"]
                assert result["filament_slots"] == [2] and not result["warnings"]
                if "box_width_only" in entry["part_id"]:
                    assert len(rows) == 2 and rows[0]["name"] == "Box body"
                    assert rows[1]["name"].startswith("Rear plate")
                else:
                    assert len(rows) == 1
                target = combined if path == projects[-1] else individual
                target[entry["part_id"], entry["name"]] = (rows,entry["source_sha256"])
    assert len(combined) == 6 and combined == individual
    cutter, = ROOT.glob("parts/*cutout_only*")
    assert not (cutter/"assembly").exists()
    assert (cutter/"part_1/true.stl").read_bytes() == (cutter/"true.stl").read_bytes()
