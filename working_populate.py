"""Join the OOMP device catalogue with permanent, per-design print records."""
from pathlib import Path

import yaml

DIRECTORY = Path(__file__).resolve().parent / "config/part_details"


def print_definition(**kwargs):
    entry = kwargs["entry"]
    from working_oomp_populate import REAR_PLATES, build_oomp_id
    style = entry["taxonomy_5"]
    pieces = []
    if style == "box_width_only":
        pieces.append(dict(index=1, role="body", name="Box body", prefix="body_", step=1, plates=[1, 2, 3]))
        for number, (prefix, rear) in enumerate(REAR_PLATES.items(), 1):
            optional = int(rear["bottom"]) * 4 + int(rear["electronics"]) * 2
            pieces.append(dict(index=number + 1, role=prefix.rstrip("_"), name=rear["label"], prefix=prefix,
                               step=4, plates=[number], accessory_nuts=optional))
    elif style == "cutout_only":
        pieces.append(dict(index=1, role="cutter", name="Clip-in cutter", prefix="", step=None, plates=[1]))
    else:
        name = "Side-mount panel" if style == "panel_width_only" else "Four-sided panel"
        pieces.append(dict(index=1, role="holder", name=name, prefix="", step=1, plates=[1]))
    return dict(id=build_oomp_id(entry), source_oomp_id=entry["source_oomp_id"], variant=style,
                parameters={}, printed_pieces=pieces)


def apply_record(**kwargs):
    entry = kwargs["entry"]
    device = kwargs["device"]
    directory = Path(kwargs.get("definition_dir", DIRECTORY))
    expected = print_definition(entry=entry)
    path = directory / expected["id"] / "working.yaml"
    if not path.exists():
        # A previously unseen upstream device still populates all four variants.
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("x", encoding="utf-8", newline="\n") as stream:
            yaml.safe_dump(expected, stream, sort_keys=False, allow_unicode=True)
    record = yaml.safe_load(path.read_bytes())
    for field in ("id", "source_oomp_id", "variant"):
        if record[field] != expected[field]:
            raise ValueError(f"Wrong {field} in {path}")
    for piece, spec in zip(record["printed_pieces"], expected["printed_pieces"], strict=True):
        if not piece["name"].strip() or any(piece.get(k) != v for k, v in spec.items() if k != "name"):
            raise ValueError(f"Check print number, role, plate and first use in {path}")
    if record["parameters"]:
        from working_oomp_populate import holder_entries, build_oomp_id
        options = dict(kwargs.get("options", {}))
        allowed = {"corner_radius_mm", "edge_radius_mm", "clip_clearance_mm", "rear_clearance_mm", "wall_mm",
                   "embedded_nut_depth_mm", "patch_nut_depth_mm", "electronics_window_mm", "electronics_corner_radius_mm"}
        if set(record["parameters"]) - allowed:
            raise ValueError(f"Unknown fit parameter in {path}")
        options.update(record["parameters"])
        entry, = (item for item in holder_entries(device, **options) if item["taxonomy_5"] == record["variant"])
        if build_oomp_id(entry) != record["id"]:
            raise ValueError(f"Fit changes require a new taxonomy ID for {path}")
    entry["printed_pieces"] = record["printed_pieces"]
    return entry


def main(**kwargs):
    from working_oomp_populate import main as populate
    return populate(**kwargs)


if __name__ == "__main__":
    main()
