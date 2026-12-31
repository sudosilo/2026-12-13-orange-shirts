"""BLUE PHONE EDIT: writes one shirt folder, print files, draft listing and pack.  python3 ship.py batch1 submarine:screen-door-submarine-tee"""
import datetime, importlib, json, os, sys
from kit import *
sys.path.insert(0, ROOT + "/tools")
import make_pack, screenprint
m = importlib.import_module(sys.argv[1])
WORDS = "zero one two three four five six".split()
for job in sys.argv[2:]:
    fn, sid = job.split(":"); art, i = getattr(m, fn)(); out = f"{ROOT}/{sid}"; os.makedirs(out, exist_ok=True)
    svg = art.svg(i["name"] + ", front"); open(out + "/front.svg", "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=out + "/front.png", output_width=W * K, output_height=H * K, dpi=300)
    screenprint.main(sid); sp = json.load(open(out + "/screenprint.json")); inks = sp["ink_colors"]
    n = i["name"]; desc = (f"This is a set of design files, not a shirt. Nothing ships.\n\nFront: {i['front']}.\n\nWhat is in the download\nThe front print as a transparent PNG at 4500 by 5400 pixels, 300 DPI, which prints 15 by 18 inches.\n"
        f"The same art as vector SVG and PDF.\nScreen print ready vectors in SVG, PDF and EPS, {WORDS[len(inks)]} inks, no gradients.\nOne separation SVG per ink with registration marks.\nA 3D printable STL relief plaque of the art.\nA print guide PDF.\n\n"
        f"Made for {i['shirt']} shirts.\n\nUse\nPrint it for yourself, for gifts and for your own small runs. Please do not resell or share the files themselves.")
    base = {"status": "draft", "design_name": n, "title": f"{n} Shirt Design, Digital Download, Screen Print Files, PNG SVG PDF EPS STL"[:140], "description": desc, "tags": i["tags"] + ["shirt design", "digital download", "screen print file", "svg png pdf", "video game shirt"], "price": None, "publish": "Draft. Not for sale yet.", "screen_print_friendly": sp["screen_print_friendly"]}
    json.dump({**base, "marketplace": "etsy", "listing_type": "download", "type": "digital", "who_made": "i_did", "when_made": "made_to_order", "is_supply": True, "digital_files": [f"packs/{sid}-design-pack.zip"],
        "print": {"ink": ", ".join(inks), "dpi": 300, "pixels": [4500, 5400], "background": "transparent", "shirts": i["shirt"] + " shirts", "front": {"png": f"{sid}/front.png", "svg": f"{sid}/front.svg", "placement": "front center chest"}}}, open(out + "/listing.json", "w"), indent=2)
    files = make_pack.main(sid)
    json.dump({**base, "store": "itch.io", "product": n + " shirt design files", "file": f"packs/{sid}-design-pack.zip", "pack_contents": files}, open(out + "/digital.json", "w"), indent=2)
    d = json.load(open(ROOT + "/shirts.json"))
    # ORANGE PHONE EDIT: made-by log. Keep it on a rebuild, record Blue Claude on a new shirt.
    old = next((s for s in d if s["id"] == sid), {})
    made = {k: v for k, v in old.items() if k.startswith(("made_", "redrawn_"))} or {"made_by": "Blue Claude", "made_on": datetime.date.today().isoformat(), "made_source": "recorded when added", "made_note": "Recorded by the Blue game shirt build script when the shirt was added."}
    d = [s for s in d if s["id"] != sid]
    d.append({"id": sid, "name": n, "stage": "draft", "added": str(datetime.date(2026, 12, 30)), "idea": f"Game shirt, Blue set. Front: {i['front']}.", "folder": sid, "files": True, "screenprint": True, "back": False, "shirt": i["bg"], "set": "blue-game-shirts", **made})
    json.dump(d, open(ROOT + "/shirts.json", "w"), indent=2, ensure_ascii=False)
    print("DONE", sid, inks, sp["screen_print_friendly"])
