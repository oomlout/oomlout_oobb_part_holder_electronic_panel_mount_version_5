"""Publish directory-based discovery, illustrated instructions and printable leaf STLs."""
import filecmp
import os
from pathlib import Path
import re
import shutil
import sys
from urllib.parse import quote

import yaml

from working_oomp_populate import ELECTRONICS_CATALOG, PROJECT_DESCRIPTION, PROJECT_TITLE, REAR_PLATES
from working_presentation import CATALOG, NAMES, NOTICE, ROOT, PROJECT_URL
from presentation.scripts.lib.working_image_main import main_image_markdown

sys.path.insert(0, str(ROOT / "components/print_profiles"))
from print_project_readmes import render_part_print_summary

ORIGIN = ("This is an entirely AI-generated coding project. The source code is largely unreadable by humans. "
          "The generated files are included so others can use and modify the designs with their own AI tools.")
DESCRIPTIONS = dict(panel="A panel with OOBB mounting holes around all four edges.",
                    panel_width_only="A panel with one mounting row on each side of the device.",
                    box_width_only="An open-backed box with three interchangeable rear plates.",
                    cutout_only="A positive CAD tool for cutting a clip-in pocket into a solid block.")
VIEWER_ROOT = "https://oomlout.github.io/oomlout_oobb_part_holder_electronic_panel_mount_version_5/parts"


def viewer_url(folder):
    return f"{VIEWER_ROOT}/{quote(folder.name)}/assembly/assembly_instructions.html"


def guide_links(folder, page):
    assembly = folder / "assembly"
    raw = PROJECT_URL.replace("github.com", "raw.githubusercontent.com")
    offline = f"{raw}/main/parts/{folder.name}/assembly/assembly_instructions.html"
    links = [f"[Open viewer]({viewer_url(folder)})", f"[Offline HTML]({offline})",
             f"[PDF]({relative(assembly/'assembly_instructions.pdf', page)})",
             f"[Parts CSV]({relative(assembly/'parts.csv', page)})"]
    if (assembly/"options.csv").is_file():
        links.append(f"[Three options CSV]({relative(assembly/'options.csv', page)})")
    return " · ".join(links)


def relative(target, page):
    path = os.path.relpath(target, page.parent).replace(os.sep, "/")
    return quote(path, safe="/.") + ("/" if target.is_dir() else "")


def write_page(page, lines):
    start, end = "<!-- oobb-presentation:start -->", "<!-- oobb-presentation:end -->"
    old = page.read_text(encoding="utf-8") if page.exists() else ""
    text = start + "\n" + "\n".join(lines).strip() + "\n" + end
    if start in old or end in old:
        if old.count(start) != 1 or old.count(end) != 1 or old.index(end) < old.index(start):
            raise ValueError(f"Unpaired generated README markers in {page}")
        text = old.split(start)[0] + text + old.split(end)[1]
    else:
        text += "\n" + old
    page.write_text(text.rstrip() + "\n", encoding="utf-8")


def assembly_lines(record, folder, page, **kwargs):
    illustrated = kwargs.get("illustrated", True)
    assembly = folder / "assembly"
    cutter = record["taxonomy_5"] == "cutout_only"
    lines = []
    for number, step in enumerate(record["assembly_steps"], 1):
        lines.extend([f"{number}. {step['action']}", ""])
        if illustrated and not cutter:
            choices = [f"[{p['name']}]({relative(folder / ('part_'+str(p['index'])),page)})"
                       for p in record["printed_pieces"] if p["step"] == number]
            if choices:
                lines.extend(["   " + ("Choose one of " if len(choices) > 1 else "") + " · ".join(choices), ""])
            img = relative(assembly / "cards" / f"step_{number:02d}.png", page)
            lines.extend([f'   <a href="{img}"><img src="{img}" width="310" alt="Installation step {number}"></a>', ""])
    if not cutter:
        lines.extend(["The gray shape represents the catalog device envelope. Clip travel and physical fit still need a sample print.", "",
                      f"[Open assembly viewer]({viewer_url(folder)}) · "
                      f"[Printable PDF]({relative(assembly / 'assembly_instructions.pdf', page)})"])
    return lines


def part_lines(record, folder, leaf, page, root):
    d = record["oobb_details"]
    variant = d["variant"]
    name = record["device_label"].replace("_", "-").upper()
    title = f"{name} · {NAMES[variant]}"
    source = f"{CATALOG}/tree/main/parts/{record['source_oomp_id']}"
    image = relative(folder / "3dpr_presentation.png", page)
    part_url = relative(folder, page)
    downloads = (f"[Nominal cutter STL]({relative(folder/'true.stl', page)}) · [Nominal SCAD]({relative(folder/'true.scad', page)})"
                 if variant == "cutout_only" else guide_links(folder, page))
    lines = [f"# {title}", "", NOTICE, "", "## Summary", "", DESCRIPTIONS[variant], "", downloads, "", ORIGIN, "",
             f"[![{title} in two CAD views]({image})]({part_url})", "", "## Details", "",
             f"**Full OOMP ID** `{record['id']}`", "",
             f"[Part folder]({part_url}) · [OOBB navigation]({relative(leaf, page)}) · [Source device]({source})", "",
             "| Dimension | Value |", "| --- | --- |",
             f"| OOBB width × height | {d['width']} × {d['height']} grid units |",
             f"| Depth | {d['depth']:g} mm |",
             f"| Front opening | {d['width_cutout_mm']:g} × {d['height_cutout_mm']:g} mm |",
             f"| Clip shoulder | {d['depth_cutout_mm']:g} mm |", ""]
    if variant == "cutout_only":
        lines.extend([f"The grid dimensions describe its bounding envelope. The cutter measures "
                      f"{d['cavity_width_mm']:g} × {d['cavity_height_mm']:g} × {d['depth']:g} mm.", ""])
    if variant == "box_width_only":
        lines.extend([f"The assembled depth includes a {d['body_depth_mm']:g} mm open body and a "
                      f"{d['back_plate_depth_mm']:g} mm rear plate. The [print layout]({relative(folder/'3dpr.stl',page)}) "
                      f"contains the body and all three rear plates as separate pieces on the bed. "
                      f"For a single configuration, use the [body-only STL]({relative(folder/'body_3dpr.stl',page)}) "
                      "and one plate STL below.", "",
                      "The flat faces mate together, with a 1.5 mm edge radius on the front of the box and the outside of the rear plate. "
                      "The two rear screws occupy one M3 through-bore on each side when fitted.", "",
                      "### Rear plate options", "",
                      "| Plate | Opening | Optional M3 nuts | Files |",
                      "| --- | --- | --- | --- |"])
        for number, (prefix, plate) in enumerate(REAR_PLATES.items(), 1):
            openings = []
            nuts = 0
            if plate["bottom"]:
                openings.append(f"{d['wire_width_mm']:g} × {d['wire_height_mm']:g} mm bottom wire exit")
                nuts += 4
            if plate["electronics"]:
                window = d["electronics_window_mm"]
                openings.append(f"{window:g} × {window:g} mm electronics window at the top right, viewed from the rear")
                nuts += 2
            stl = relative(folder / f"{prefix}3dpr.stl", page)
            preview = relative(folder / f"{prefix}3dpr_presentation.png", page)
            lines.append(f"| {number} · [{plate['label']}]({relative(folder/f'part_{number+1}',page)}) | {' and '.join(openings)} | {nuts} | [Print STL]({stl}) · [Both faces]({preview}) |")
        lines.extend(["", "Drop accessory nuts into the hex pockets from the rear. Fit the accessory and start its screws from the inside before installing the rear plate. "
                      "The two nuts that secure the rear plate slide into the box rails from the sides.", "",
                      "The electronics window and its two M3 mounting points use the lower pair of side pins from the "
                      f"3 × 3 little spacer. [OOBB Electronics source]({ELECTRONICS_CATALOG}/blob/main/working_scad.py)", "",
                      f"![Both faces of the dual-opening plate]({relative(folder/'back_plate_both_3dpr_presentation.png',page)})", ""])
    inventory = ("Use the nominal cutter mesh for a CAD subtraction." if variant == "cutout_only" else
                 f"One printed holder and one [{name} panel-mount device]({source}). Choose chassis screws to suit the receiving structure.")
    if variant == "box_width_only":
        inventory = (f"One printed body, one rear plate, one [{name}]({source}), two M3 × 12 mm countersunk screws "
                     "and two M3 hex nuts. Add four M3 nuts for a bottom patch panel or two for an OOBB Electronics plate. "
                     "Use six if fitting both accessories.")
    lines.extend([f"[OOMP record]({relative(folder/'working.yaml',page)}) · [Print list]({relative(folder/'pieces.json',page)}) · "
                  f"[Rebuild notes]({relative(folder/'README_AI.md',page)})", "", "## Parts", "", inventory, ""])
    if variant == "box_width_only":
        lines.extend(["Print one plate from the box 3MF. Plate 1 is illustrated. The other two rear plates substitute at step 4. "
                      "Filter the options CSV by plate number. Accessory nuts are additional to the two body nuts.", ""])
    for p in record["printed_pieces"]:
        leaf = folder / f"part_{p['index']}"
        label = "Optional print" if p["step"] is None else f"Step {p['step']}"
        plates = ", ".join(map(str,p["plates"]))
        lines.append(f"- [{p['name']}]({relative(leaf,page)}) · [STL]({relative(leaf/'3dpr.stl',page)}) · "
                     f"[SCAD]({relative(leaf/'3dpr.scad',page)}) · {label} · 3MF plate {plates}")
    lines.append("")
    print_summary = render_part_print_summary(folder, page.parent, root)
    if print_summary:
        lines.extend([print_summary, ""])
    lines.extend(["## Assembly", ""])
    lines.extend(assembly_lines(record, folder, page))
    return lines


def catalog_rows(records, page):
    devices = {}
    for folder, record in records:
        source_id = record["source_oomp_id"]
        devices.setdefault(source_id, {})[record["taxonomy_5"]] = (folder, record)

    headers = ["OOMP item", *NAMES.values()]
    lines = ["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |"]
    for source_id, variants in sorted(devices.items()):
        _, device = next(iter(variants.values()))
        label = device["device_label"].replace("_", "-").upper()
        cells = [f"[{label}]({CATALOG}/tree/main/parts/{source_id})"]
        for variant in NAMES:
            if variant not in variants:
                cells.append("—")
                continue
            folder, record = variants[variant]
            details = record["oobb_details"]
            size = f"{details['width']} × {details['height']} × {details['depth']:g} mm"
            mesh = "true.stl" if variant == "cutout_only" else "3dpr.stl"
            cells.append(f"[{size}]({relative(folder, page)}) · [STL]({relative(folder / mesh, page)})")
        lines.append("| " + " | ".join(cells) + " |")
    return lines


def main(**kwargs):
    root = Path(kwargs.get("root", ".")).resolve()
    part_ids = kwargs.get("part_ids")
    parts = root / "parts"
    if part_ids is None:
        part_ids = sorted(path.parent.name for path in parts.glob("*/working.yaml"))
    nav = root / "navigation_oobb"
    children = {}
    leaves = {}
    records = []
    for part_id in part_ids:
        folder = parts / part_id
        record = yaml.safe_load((folder / "working.yaml").read_text(encoding="utf-8"))
        records.append((folder, record))
        branch = nav
        for level in range(1, 16):
            segment = record.get(f"taxonomy_{level}")
            if not segment:
                continue
            if not re.fullmatch(r"[\w-]+", segment):
                raise ValueError(f"Invalid taxonomy directory {segment!r}")
            child = branch / segment
            children.setdefault(branch, set()).add(child)
            branch = child
        branch.mkdir(parents=True, exist_ok=True)
        leaves[branch] = folder
        (branch / "oomp_id.txt").write_text(part_id + "\n", encoding="utf-8")
        meshes = ["3dpr.stl"]
        if record["taxonomy_5"] == "cutout_only":
            meshes.append("true.stl")
        if record["taxonomy_5"] == "box_width_only":
            meshes.extend(f"{prefix}3dpr.stl" for prefix in ("body_", *REAR_PLATES))
        for name in meshes:
            source = folder / name
            shutil.copyfile(source, branch / name)
            if not filecmp.cmp(source, branch / name, shallow=False):
                raise IOError(f"Navigation mesh differs from {source}")
        notes = [f"# Rebuild {NAMES[record['taxonomy_5']]}", "",
                 f"[Part definition](../../config/part_details/{part_id}/working.yaml) · [Source device]({record['source_device_url']})",
                 "", "Compare the [materialised record](working.yaml), [individual pieces](pieces.json) and [printer plates](plates.yaml)."]
        if record["taxonomy_5"] != "cutout_only":
            notes.extend(["", "Check [guide inputs and quantities](assembly/assembly_manifest.json) and [review results](assembly/validation.json)."])
        notes.extend(["", "Follow the [rebuild procedure](../../README_AI.md)."])
        write_page(folder / "README_AI.md", notes)
        for page in (folder / "README.md", branch / "README.md"):
            write_page(page, part_lines(record, folder, branch, page, root))
    for branch, options in children.items():
        page = branch / "README.md"
        lines = [f"# {branch.name.replace('_', ' ')}", "", "[Up one level](../)", ""]
        for child in sorted(options, key=lambda p: [int(v) if v.isdigit() else v for v in re.split(r"(\d+)", p.name)]):
            lines.append(f"- [{child.name.replace('_', ' ')}]({relative(leaves.get(child, child), page)})")
        write_page(page, lines)
    discovery = nav
    while len(children.get(discovery, ())) == 1:
        discovery = next(iter(children[discovery]))
    page = root / "README.md"
    folder, record = next(pair for pair in records if pair[1]["taxonomy_5"] == "panel")
    name = record["device_label"].replace("_", "-").upper() + " four-sided panel"
    part_url = relative(folder, page)
    hero = main_image_markdown(root=root, alt="Workshop photo of an XY-SMH controller in a teal OOBB holder")
    if hero is None:
        hero = f"[![{name}]({relative(folder / '3dpr_presentation.png', page)})]({part_url})"
    lines = [f"# {PROJECT_TITLE}", "", NOTICE, "", "## Summary", "", PROJECT_DESCRIPTION, "",
             f"Device dimensions come from the [OOMP panel-mount catalog]({CATALOG}) maintained by [Oom Lout](https://github.com/oomlout).",
             "", ORIGIN, "", "[Installation guides](#assembly) · [Printer projects](output/main/) · [Rebuild notes](README_AI.md)", "", hero, "",
             f"[{name}]({part_url})", "", "## Details", "",
             f"[Browse the {len(records)} entries by taxonomy]({relative(leaves.get(discovery, discovery), page)}). "
             "After the style, width and height count 15 mm OOBB grid units. Depth is in millimetres. "
             "The cutter uses the smallest OOBB envelope that contains its pocket.", "",
             "Run `python make_all.py` to rebuild the catalog, CAD, illustrations and instructions. [Build guide](BUILD.md)",
             "", "## Parts", "",
             "Choose a panel for an existing enclosure or an open-backed box with a removable cable plate. The width-only styles leave the top "
             "and bottom edges free of front mounting rows. Choose the positive cutter to design your own enclosure.", "",
             "Sizes are shown as grid width × grid height × depth in millimetres.", ""]
    lines.extend(catalog_rows(records, page))
    if (root / "output/main/README.md").is_file():
        lines.extend(["", "## 3D Print", "",
                      "Find the numbered 3MF and local plate in the [print summary](output/main/README.md). "
                      "The combined [Bambu Studio project](output/main/) and [plate data](output/main/plates.yaml) "
                      "cover all panel-mount designs. For the box, choose one complete plate with the body and the rear option you need.", "",
                      "Find each design’s 3MF and plate choices under **Parts** in its README."])
    lines.extend(["", "## Assembly", "", "Choose a holder to open its installation guide.",
                  "", "| Holder | Installation guides and inventory | Print project |", "| --- | --- | --- |"])
    assembly_order = {"panel_width_only": 0, "panel": 1, "box_width_only": 2}
    holders = (pair for pair in records if pair[1]["taxonomy_5"] != "cutout_only")
    for holder, item in sorted(holders, key=lambda pair: (
            pair[1]["source_oomp_id"], assembly_order.get(pair[1]["taxonomy_5"], len(assembly_order)))):
        style = item["taxonomy_5"]
        label = f"{item['device_label'].replace('_', '-').upper()} · {NAMES[style]}"
        lines.append(f"| [{label}]({relative(holder, page)}) | {guide_links(holder,page)} | [3MF]({relative(holder/'working.3mf',page)}) |")
    write_page(page, lines)


if __name__ == "__main__":
    main()
