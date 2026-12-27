"""Rebuild only Blender view groups whose scene, geometry or images changed."""
from pathlib import Path
import hashlib
import json
import subprocess

ROOT = Path(__file__).resolve().parent


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def render(**kwargs):
    jobs = kwargs["jobs"]
    cache = kwargs["cache"]
    force = kwargs.get("force_render", False)
    blender = kwargs["blender"]
    driver = ROOT / "presentation/render_holder.py"
    assets = [digest(driver), digest(driver.with_name("m3x12_countersunk.glb"))]
    pending = []
    states = []
    for job in jobs:
        directory = Path(job["directory"])
        stamp = directory / "scene.json"
        inputs = dict(dimensions=job["dimensions"], views=job["views"], assets=assets,
                      geometry=digest(Path(job["source"])))
        if job["dimensions"]["variant"] == "box_width_only":
            inputs["plate"] = digest(Path(job["back_plate"]))
        previous = json.loads(stamp.read_bytes()) if stamp.exists() else {}
        targets = [directory / (key + ".png") for key in job["views"]]
        if force or previous.get("inputs") != inputs or any(
                not p.is_file() or previous.get("outputs", {}).get(p.name) != digest(p) for p in targets):
            pending.append(job)
            states.append((stamp, inputs, targets))
    if pending:
        path = cache / "pending.json"
        path.write_text(json.dumps(pending, indent=2), encoding="utf-8")
        subprocess.run([blender, "--background", "--factory-startup", "--python-exit-code", "1",
                        "--python", str(driver), "--", str(path)], check=True)
        for stamp, inputs, targets in states:
            outputs = {p.name: digest(p) for p in targets}
            stamp.write_text(json.dumps(dict(inputs=inputs, outputs=outputs), indent=2), encoding="utf-8")
    print(f"Rendered {len(pending)} of {len(jobs)} view groups. Verified remaining cache entries.")
