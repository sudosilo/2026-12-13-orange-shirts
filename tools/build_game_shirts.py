#!/usr/bin/env python3
"""ORANGE PHONE EDIT: build the Orange game shirt series, one shirt per video game.

Usage: python3 tools/build_game_shirts.py START END   builds specs START to END-1
       python3 tools/build_game_shirts.py coffee      builds Coffee's For Coders
For each shirt it renders the front, runs the screen print check, writes listing.json and
digital.json, builds the design pack and adds or updates the shirts.json entry.
Bundles: Dime Design volume 2 takes Foil Potato, Caution Meal, Coffee's For Coders and the
first 77 game shirts. The rest wait for the next bundle.
"""
import json, os, sys, importlib.util, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "designs"))
import gamekit, game_specs, screenprint, make_pack

PREFIX = "orange-"
VOL2_GAMES = 77
WHERE = {"badge": "in a round badge", "poster": "as a poster", "cartridge": "on a game cartridge label",
         "screen": "on a retro game screen", "sign": "on a diamond road sign", "ticket": "on a ticket stub"}


def sprites(kind="batch"):
    out = {}
    for n in range(1, 5):
        p = os.path.join(ROOT, "designs", "game_sprites", f"{kind}{n}.py")
        s = importlib.util.spec_from_file_location(f"b{n}", p)
        m = importlib.util.module_from_spec(s)
        s.loader.exec_module(m)
        out.update(m.SPRITES)
    return out


def nice(title):
    small = {"A", "FOR", "THE", "TO", "IS", "AND", "OF"}
    w = title.split()
    return " ".join(x.capitalize() if (k == 0 or x not in small) else x.lower() for k, x in enumerate(w)).replace("Mcboat", "McBoat")


def tagify(t):
    t = t.lower().replace("-", " ")
    return t[:20].strip()


def listing_for(folder, name, desc_lines, tags, inks, sides, bundle):
    desc = ("This design is sold only in the Dime Design T shirts bundle, a dime a design. It is design files, not a shirt. Nothing ships.\n\n"
            + "\n".join(desc_lines) + "\n\n"
            "What is in the download\n"
            "The " + " and ".join(sides) + " print as a transparent PNG at 4500 by 5400 pixels, 300 DPI, which prints 15 by 18 inches.\n"
            "The same art as vector SVG and PDF, so it scales to any size.\n"
            f"Screen print ready vectors in SVG, PDF and EPS, {len(inks)} inks, every line outlined, no gradients or halftones.\n"
            "One separation SVG per ink, black on transparent, with registration marks, ready to print as film positives.\n"
            "A 3D printable STL relief plaque of the art, about 100 mm wide.\n"
            "A print guide PDF with placement, ink colors and screen count.\n\n"
            "How it works\nBuy it, download the zip file right away, and unzip it. Upload the PNG to a print on demand shop, hand the separations to a screen printer, or load the STL into your slicer.\n\n"
            "Use\nPrint it for yourself, for gifts and for your own small runs. Please do not resell or share the files themselves.")
    base = ["shirt design", "digital download", "screen print file", "svg png pdf", "stl file", "print your own tee", "pixel art shirt"]
    tags = [t for t in dict.fromkeys(tags + base) if len(t) <= 20][:13]
    title = f"{name.removesuffix(' Shirt')} Shirt Design, Digital Download, Screen Print Files, PNG SVG PDF EPS STL, Print Your Own Tee"
    if len(title) > 140:
        title = f"{name.removesuffix(' Shirt')} Shirt Design, Digital Download, Screen Print PNG SVG PDF STL"
    sold = f"Sold inside Dime Design T shirts volume {bundle[-1]}. Not sold on its own." if bundle in ("dime-design-vol2", "dime-design-vol3") else "Held for the next Dime Design T shirts bundle. Not sold on its own."
    L = {"status": "bundle_member", "marketplace": "etsy", "listing_type": "download", "type": "digital",
         "who_made": "i_did", "when_made": "made_to_order", "is_supply": True,
         "taxonomy_hint": "Craft Supplies and Tools, digital design files for shirts", "design_name": name,
         "title": title[:140], "description": desc, "tags": tags, "price": None, "quantity": 999,
         "shipping": {"required": False, "note": "Instant digital download. Nothing ships."},
         "digital_files": [f"packs/{folder}-design-pack.zip"],
         "print": {"ink": " and ".join(inks), "dpi": 300, "pixels": [4500, 5400], "background": "transparent"},
         "logo_included": False,
         "images": {"preview_page": "index.html", "note": "Listing photos can be shirt mockups made from the PNG above, with a line saying the buyer gets the files, not a shirt."},
         "publish": "Not listed on its own. Sold inside a Dime Design T shirts bundle listing.",
         "screen_print_friendly": True, "sold_as": sold, "bundle": bundle}
    for sd in sides:
        L["print"][sd] = {"png": f"{folder}/{sd}.png", "svg": f"{folder}/{sd}.svg",
                          "placement": "front center chest" if sd == "front" else "back upper center"}
    return L


def finish(folder, name, desc_lines, tags, idea, bundle, sides):
    screenprint.main(folder)
    sp = json.load(open(os.path.join(ROOT, folder, "screenprint.json")))
    inks = sp["ink_colors"]
    L = listing_for(folder, name, desc_lines, tags, inks, sides, bundle)
    json.dump(L, open(os.path.join(ROOT, folder, "listing.json"), "w"), indent=2)
    files = make_pack.main(folder)
    L["pack_contents"] = files
    json.dump(L, open(os.path.join(ROOT, folder, "listing.json"), "w"), indent=2)
    D = {"status": "bundle_member", "product": f"{name} shirt design files", "price": None,
         "file": f"packs/{folder}-design-pack.zip",
         "includes": [f"{sd.capitalize()} print PNG, 4500 by 5400 pixels, 300 DPI, transparent" for sd in sides] + [
             "Vector SVG and PDF", f"Screen print ready vectors in EPS, PDF and SVG, {len(inks)} inks, lines outlined",
             "One separation SVG per ink with registration marks", "3D printable STL relief plaque, about 100 mm wide", "Print guide PDF"],
         "description": L["description"], "tags": L["tags"], "stores": {"itch": "", "gumroad": "", "etsy": ""}, "buy_url": "",
         "publish": L["publish"], "store": "itch.io", "screen_print_friendly": sp["screen_print_friendly"],
         "itch": {"kind": "digital download, not a game", "classification": "Other / Assets", "revenue_share": "set itch.io share to 0% to keep the most"},
         "pack_contents": files, "sold_as": L["sold_as"], "bundle": bundle}
    json.dump(D, open(os.path.join(ROOT, folder, "digital.json"), "w"), indent=2)
    S = json.load(open(os.path.join(ROOT, "shirts.json")))
    entry = {"id": folder, "name": name, "stage": "draft", "added": datetime.date.today().isoformat(), "idea": idea,
             "folder": folder, "files": True, "screenprint": sp["screen_print_friendly"], "back": "back" in sides, "bundle": bundle}
    # ORANGE PHONE EDIT: made-by log. Keep it on a rebuild, record Orange Claude on a new shirt.
    old = next((x for x in S if x["id"] == folder), {})
    entry.update({k: v for k, v in old.items() if k.startswith(("made_", "redrawn_"))} or {"made_by": "Orange Claude", "made_on": datetime.date.today().isoformat(), "made_source": "recorded when added", "made_note": "Recorded by the Orange game shirt build script when the shirt was added."})
    S = [x for x in S if x["id"] != folder] + [entry]
    json.dump(S, open(os.path.join(ROOT, "shirts.json"), "w"), indent=2)
    return sp


def set_bundle(folder, bundle):
    S = json.load(open(os.path.join(ROOT, "shirts.json")))
    for x in S:
        if x["id"] == folder:
            x["bundle"] = bundle
    json.dump(S, open(os.path.join(ROOT, "shirts.json"), "w"), indent=2)
    for f in ("listing.json", "digital.json"):
        p = os.path.join(ROOT, folder, f)
        d = json.load(open(p))
        d["bundle"] = bundle
        d["sold_as"] = f"Sold inside Dime Design T shirts volume {bundle[-1]}. Not sold on its own." if bundle in ("dime-design-vol2", "dime-design-vol3") else d.get("sold_as")
        json.dump(d, open(p, "w"), indent=2)


def game(k, sp, spr):
    folder = PREFIX + sp["game"]
    sp = dict(sp, id=folder, name=nice(sp["title"]) + " Game Shirt")
    gamekit.render(sp, spr, os.path.join(ROOT, folder))
    bundle = "dime-design-vol2" if k < VOL2_GAMES else "dime-design-next"
    t = nice(sp["title"])
    desc = [f"Front: a pixel art {sp['brief']}, {WHERE[sp['layout']]}, with {sp['title']} and the line {sp['tagline']}",
            f"Made for fans of {t}, an indie browser game."]
    tags = [tagify(t + " shirt"), "video game shirt", "gamer gift", "retro game shirt", tagify(sp["layout"] + " design")]
    idea = f"{t} game shirt. A pixel art {sp['brief']}, {WHERE[sp['layout']]}, with the line {sp['tagline']}"
    return finish(folder, sp["name"], desc, tags, idea, bundle, ["front"])


def extra(sp, spr):
    """ORANGE PHONE EDIT: the 41 new volume 3 shirts, not tied to a game."""
    folder = sp["id"]
    t = nice(sp["title"])
    sp = dict(sp, name=t)
    gamekit.render(sp, spr, os.path.join(ROOT, folder))
    desc = [f"Front: a pixel art {sp['brief']}, {WHERE[sp['layout']]}, with {sp['title']} and the line {sp['tagline']}"]
    tags = [tagify(t + " shirt"), "funny shirt", "gift idea", "retro pixel shirt", tagify(sp["layout"] + " design")]
    idea = f"{t}. A pixel art {sp['brief']}, {WHERE[sp['layout']]}, with the line {sp['tagline']}"
    return finish(folder, t, desc, tags, idea, "dime-design-vol3", ["front"])


def newgame(sp, spr):
    """ORANGE PHONE EDIT: Dec 31 batch, games and apps built after the first game series. Held for the next bundle."""
    folder = sp["id"]
    t = sp["nice"]
    sp = dict(sp, name=t + " Shirt")
    gamekit.render(sp, spr, os.path.join(ROOT, folder))
    desc = [f"Front: a pixel art {sp['brief']}, {WHERE[sp['layout']]}, with {sp['title']} and the line {sp['tagline']}",
            f"Made for fans of {t}, an indie {sp['kind']}."]
    tags = [tagify(t + " shirt"), "video game shirt", "gamer gift", "retro game shirt", tagify(sp["layout"] + " design")]
    idea = f"{t} shirt. A pixel art {sp['brief']}, {WHERE[sp['layout']]}, with the line {sp['tagline']}"
    return finish(folder, sp["name"], desc, tags, idea, "dime-design-next", ["front"])


def coffee():
    import coffee_for_coders
    os.makedirs(coffee_for_coders.OUT, exist_ok=True)
    coffee_for_coders.side(["COFFEE'S", "FOR CODERS"], coffee_for_coders.MUG, "ABC. ALWAYS BE COMMITTING.", "front")
    coffee_for_coders.side(["CRUST IS", "FOR CLOSERS"], coffee_for_coders.CRUST, "LOSERS GET CRUMBS", "back")
    desc = ["Front: COFFEE'S FOR CODERS over a pixel coffee mug whose steam is a code tag. ABC. Always be committing.",
            "Back: CRUST IS FOR CLOSERS over a pixel pizza slice. Losers get crumbs."]
    tags = ["coder shirt", "programmer gift", "coffee shirt", "developer shirt", "pizza shirt", "funny coder tee"]
    return finish("coffee-for-coders", "Coffee's For Coders", desc, tags,
                  "Front: Coffee's for coders, a pixel mug with code tag steam. Back: Crust is for closers, a pixel pizza slice.",
                  "dime-design-vol2", ["front", "back"])


if __name__ == "__main__":
    if sys.argv[1] == "new":
        import game_specs_new
        S = game_specs_new.specs()
        s_ = importlib.util.spec_from_file_location("new1", os.path.join(ROOT, "designs", "game_sprites", "new1.py"))
        m_ = importlib.util.module_from_spec(s_)
        s_.loader.exec_module(m_)
        only = sys.argv[2:]
        for sp in S:
            if only and sp["game"] not in only:
                continue
            r = newgame(sp, m_.SPRITES[sp["game"]])
            print(sp["game"], r["summary"][:60])
    elif sys.argv[1] == "extra":
        import extra_specs
        SP, S = sprites("extra"), extra_specs.specs()
        for k in range(int(sys.argv[2]), min(int(sys.argv[3]), len(S))):
            r = extra(S[k], SP[S[k]["game"]])
            print(k, S[k]["game"], r["summary"][:60])
    elif sys.argv[1] == "vol3":
        S = json.load(open(os.path.join(ROOT, "shirts.json")))
        for x in S:
            if x.get("bundle") == "dime-design-next" and x["id"].startswith(PREFIX):
                set_bundle(x["id"], "dime-design-vol3")
    elif sys.argv[1] == "coffee":
        print(json.dumps(coffee()["summary"]))
        for f in ("foil-potato", "caution-meal"):
            set_bundle(f, "dime-design-vol2")
    else:
        a, b = int(sys.argv[1]), int(sys.argv[2])
        SP, S = sprites(), game_specs.specs()
        for k in range(a, min(b, len(S))):
            r = game(k, S[k], SP[S[k]["game"]])
            print(k, S[k]["game"], r["summary"][:60])
