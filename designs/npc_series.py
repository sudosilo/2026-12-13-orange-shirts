#!/usr/bin/env python3
"""NPC gift series: four NPC shirts and one Protagonist shirt, pixel art, built with gamekit.
Give the NPC shirts to your friends and keep the Protagonist one for yourself.
Usage: python3 designs/npc_series.py"""
import json, os, re, sys, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
import gamekit, screenprint, make_pack

SKIN = "#f2c9a0"

VILLAGER = """
.....aaaaaa.....
....abbbbbba....
...abbbbbbbba...
..aaaaaaaaaaaa..
....acccccca....
....acaccaca....
....acccccca....
....accaacca....
.....acccca.....
...aabbbbbbaa...
..abbbbbbbbbba..
..abaabbbbaaba..
..aba.abba.aba..
..aca.abba.aca..
..aa..abba..aa..
......aaaa......
.....aa..aa.....
.....aa..aa.....
....aaa..aaa....
"""


def rows(px):
    return [r for r in px.strip("\n").split("\n")]


def beside(left, right, gap=1, top=0):
    L, R = rows(left), rows(right)
    w = max(len(r) for r in L)
    h = max(len(L), len(R) + top)
    out = []
    for j in range(h):
        l = L[j] if j < len(L) else ""
        r = R[j - top] if 0 <= j - top < len(R) else ""
        out.append(l.ljust(w, ".") + "." * gap + r)
    return "\n".join(out)


def above(topart, bottom, shift=0):
    T, B = rows(topart), rows(bottom)
    return "\n".join(["." * shift + r for r in T] + B)


BUBBLE = """
aaaaaaaaaaa
a.........a
a.aa.aa.aaa
a.aa.aa.aaa
a.........a
aaaaaaaaaaa
aa.........
a..........
"""
BUBBLE = "\n".join(r.replace("aaa\n", "") for r in rows(BUBBLE))
BUBBLE = """
aaaaaaaaaaaa
a..........a
a.aa.aa.aa.a
a.aa.aa.aa.a
a..........a
aaaaaaaaaaaa
.aa.........
aa..........
"""

BROOM_VILLAGER = """
.....aaaaaa.......a
....abbbbbba.....a.
...abbbbbbbba...a..
..aaaaaaaaaaaa.a...
....acccccca..a....
....acaccaca.a.....
....acccccca.a.....
....acccccca.a.....
.....acccca.a......
...aabbbbbbaa......
..abbbbbbbbbba.....
..abaabbbbaaba.....
..aba.abba.acca....
..aca.abba.aaa.....
..aa..abba.a.......
......aaaaa........
.....aa..aa........
.....aa.aaaa.......
....aaa.aaaa.......
.......aaaaaa......
.......a.a.a.a.....
"""

BANG = """
....bbbb....
....bbbb....
....bbbb....
....bbbb....
....bbbb....
............
....bbbb....
....bbbb....
............
"""

SHOP = """
.....aaaaaa..........
....abbbbbba.........
...abbbbbbbba........
..aaaaaaaaaaaa.......
....acccccca.........
....acaccaca.........
....acccccca.........
....accaacca......a..
.....acccca......aaa.
...aabbbbbbaa....aba.
..abbbbbbbbbba..abbba
..abbbbbbbbbba..abbba
aaaaaaaaaaaaaaaaaaaaa
a.a.a.a.a.a.a.a.a.a.a
aaaaaaaaaaaaaaaaaaaaa
a...................a
a..aaaaa.....aaaaa..a
a..a...a.....a...a..a
a..aaaaa.....aaaaa..a
a...................a
aaaaaaaaaaaaaaaaaaaaa
"""

HERO = """
.......b...b...b.......
.......bb.bbb.bb.......
.......bbbbbbbbb.......
......aaaaaaaaaaa......
......aacccccccaa......
......acaacccaaca......
......accccccccca......
......acccaaaccca....a.
.......accccccca....aca
......bbaaaaaaabb...aca
.....bbbaaaaaaabbb..aca
....bbbaaaaaaaaabbbaaca
....bbbaacaaaacaabbbaaa
...bbbbaa.aaaa.aabbb.a.
...bbbbaa.aaaa.aabbbb..
..bbbbb...aaaa...bbbbb.
..bbbbb..aa..aa..bbbbb.
.bbbbb...aa..aa...bbbbb
.........aa..aa........
........aaa..aaa.......
"""

SHIRTS = [
    {"id": "npc-just-npc", "title": "NPC", "tagline": "I ONLY HAVE ONE LINE OF DIALOGUE", "layout": "screen",
     "hud": ["LEVEL 1", "QUESTS 0"], "spr": {"b": "#4f8f3a", "c": SKIN, "px": beside(VILLAGER, BUBBLE, 1, 0)},
     "brief": "a little villager with a speech bubble full of dots", "name": "NPC"},
    {"id": "npc-background", "title": "BACKGROUND NPC", "tagline": "NOT IMPORTANT TO THE PLOT", "layout": "poster",
     "title_lines": ["BACKGROUND", "NPC"], "spr": {"b": "#6b7f99", "c": SKIN, "px": BROOM_VILLAGER},
     "brief": "a little villager sweeping the same spot with a broom", "name": "Background NPC"},
    {"id": "npc-quest-giver", "title": "QUEST GIVER NPC", "tagline": "BRING ME TEN OF SOMETHING",
     "layout": "badge", "spr": {"b": "#f2c230", "c": SKIN, "px": above(BANG, VILLAGER, 2)},
     "brief": "a little villager with a big yellow exclamation mark over his head", "name": "Quest Giver NPC"},
    {"id": "npc-shopkeeper", "title": "SHOPKEEPER NPC", "tagline": "I STAND HERE AND SELL POTIONS", "layout": "ticket",
     "ticket_label": "NPC PASS", "ticket_info": ["SPAWN POINT", "SAME SPOT"], "spr": {"b": "#b5432a", "c": SKIN, "px": SHOP},
     "brief": "a little shopkeeper behind a counter with a red potion bottle", "name": "Shopkeeper NPC"},
    {"id": "npc-protagonist", "title": "PROTAGONIST", "tagline": "MAIN CHARACTER. EVERYONE ELSE IS AN NPC", "layout": "cartridge",
     "spr": {"b": "#7a4fbf", "c": SKIN, "px": HERO},
     "brief": "a hero with a crown, a purple cape and a sword", "name": "Protagonist"},
]
WHERE = {"badge": "in a round badge", "poster": "as a poster", "cartridge": "on a game cartridge label",
         "screen": "on a retro game screen", "sign": "on a diamond road sign", "ticket": "on a ticket stub"}


def listing(sh, inks):
    t = sh["name"]
    who = "Made to match the NPC shirts, for the friend who runs the group." if sh["id"] == "npc-protagonist" else \
        "A gift for the friend who stands in the same spot saying the same thing. Collect all four NPC shirts for the crew, plus one Protagonist shirt."
    desc = (f"Front: a pixel art {sh['brief']}, {WHERE[sh['layout']]}, with {sh['title']} and the line {sh['tagline']}.\n\n{who}\n\n"
            f"Details\nUnisex classic fit tee, printed to order.\n{len(inks)} ink colors, made for light shirt colors.\nScreen print friendly {len(inks)} color art.\nFront print on the chest.\n\n"
            "Sizing\nUnisex sizing. Order your usual size for a relaxed fit, or size down for a closer fit.\n\n"
            "Care\nWash cold inside out. Tumble dry low or hang dry. Do not iron the print.\n\n"
            "Printed when you order, so please allow a few business days before it ships.")
    tags = (["protagonist shirt", "main character", "player 1 shirt"] if sh["id"] == "npc-protagonist" else ["npc shirt", "npc gift", "non player character"]) + \
        ["gamer gift", "video game shirt", "retro pixel shirt", "funny gamer tee", "gift for friend", "group shirts", "matching shirts", "pixel art tee", "nerd gift", "rpg shirt"]
    L = json.load(open(os.path.join(ROOT, "what-do-you-think", "listing.json")))
    L["title"] = (f"{t} T-Shirt, Funny Gamer Gift, Retro Pixel Art Tee, Matching NPC Group Shirts, Video Game Humor Shirt")[:140]
    L["description"] = desc
    L["tags"] = tags[:13]
    L["print"]["ink"] = " and ".join(inks)
    L["print"]["front"]["png"] = f"{sh['id']}/front.png"
    L["print"]["front"]["svg"] = f"{sh['id']}/front.svg"
    L["series"] = "npc"
    return L


def digital(sh, inks):
    D = json.load(open(os.path.join(ROOT, "what-do-you-think", "digital.json")))
    D["product"] = f"{sh['name']} shirt design files"
    D["file"] = f"packs/{sh['id']}-design-pack.zip"
    D["includes"] = [x.replace("two inks", f"{len(inks)} inks") for x in D["includes"]]
    D["description"] = re.sub(r"What Do You Think Of That shirt: .*?\. ",
        f"{sh['name']} shirt: a pixel art {sh['brief']}, {WHERE[sh['layout']]}, with {sh['title']} and the line {sh['tagline']}. ", D["description"]).replace("two ink colors", f"{len(inks)} ink colors")
    D["tags"] = ["shirt design", "svg", "png", "print file", "digital download", "print on demand", "screen print", "tshirt svg",
                 "npc shirt" if sh["id"] != "npc-protagonist" else "protagonist shirt", "gamer gift", "pixel art", "matching shirts", "video game humor"]
    D["series"] = "npc"
    return D


def build():
    S = json.load(open(os.path.join(ROOT, "shirts.json")))
    for sh in SHIRTS:
        gamekit.render(dict(sh, name=sh["name"]), sh["spr"], os.path.join(ROOT, sh["id"]))
        screenprint.main(sh["id"])
        sp = json.load(open(os.path.join(ROOT, sh["id"], "screenprint.json")))
        inks = sp["ink_colors"]
        json.dump(listing(sh, inks), open(os.path.join(ROOT, sh["id"], "listing.json"), "w"), indent=2)
        json.dump(digital(sh, inks), open(os.path.join(ROOT, sh["id"], "digital.json"), "w"), indent=2)
        make_pack.main(sh["id"])
        idea = f"{sh['name']}. A pixel art {sh['brief']}, {WHERE[sh['layout']]}, with the line {sh['tagline']}. Part of the NPC gift series: four NPC shirts for the friends, one Protagonist shirt for you."
        entry = {"id": sh["id"], "name": sh["name"], "stage": "draft", "added": datetime.date.today().isoformat(), "idea": idea,
                 "folder": sh["id"], "files": True, "screenprint": sp["screen_print_friendly"], "back": False, "series": "npc"}
        # ORANGE PHONE EDIT: keep the made-by log when a shirt is rebuilt
        old = next((x for x in S if x["id"] == sh["id"]), {})
        entry.update({k: v for k, v in old.items() if k.startswith(("made_", "redrawn_"))})
        S = [x for x in S if x["id"] != sh["id"]] + [entry]
        print(sh["id"], sp["summary"][:70], sp["sides"]["front"]["issues"])
    json.dump(S, open(os.path.join(ROOT, "shirts.json"), "w"), indent=2)


if __name__ == "__main__":
    build()
