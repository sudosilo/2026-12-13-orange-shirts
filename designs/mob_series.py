#!/usr/bin/env python3
"""Mob gift series: the enemies to go with the NPC series. Pixel art, built with gamekit.
Mob, Mini Boss, Final Boss, Overpowered and Cheeser (the one who uses the broken move).
Usage: python3 designs/mob_series.py"""
import json, os, re, sys, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
import gamekit, screenprint, make_pack

SKIN = "#f2c9a0"


def mirror(half):
    return "\n".join(r + r[::-1] for r in half.strip("\n").split("\n"))


SLIME = mirror("""
......aa
....aabb
...abbbb
..abbccb
..abbcbb
.abbbbbb
.aabbbbb
.abaabbb
.abbbaaa
.abbaabb
.abbaabb
abbbbbbb
abbbbaaa
abbbbbbb
.aaaaaaa
""")

SHADES_SLIME = mirror("""
.c.......
ccc....aa
.c...aabb
....abbbb
...abbbbb
..abbbbbb
..aaaaaaa
.abaaaaaa
.abaaaabb
.abbbbbbb
abbbbbaaa
abbbbbbbb
.aaaaaaaa
""")

MINIBOSS = """
..a..........a..
..aa.aaaaaa.aa..
...aabbbbbbaa...
...abbbbbbbba...
..aaaaaaaaaaaa..
....acccccca....
....aaccccaa....
....acaccaca....
....acccccca....
.....aaaaaa.....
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

BOSS = mirror("""
a.............
aa............
aba........a..
abba.......ab.
abbba......abb
abbbba....aabb
abbbbba..abbbb
abbbbbbaabbbbb
abbbbbbbbbbcca
abbbbbbbbbbbbb
.abbbbbbbbbbbb
..abbaabbbbaaa
...aa..abbbaca
.......abbbbbb
.......abbbbbb
........abbbbb
........abbaab
........aba.ab
........aa..aa
""")

CHEESE = """
..............aa.
...........aaabba
........aaabbbbba
.....aaabbbbbbcba
..aaabbbbbbbbbbba
aaabbbbbbbbbbbbba
abbbbbbbcccbbbbba
abbccbbbcccbbbbba
abbccbbbbbbbbccba
abbbbbbbbbbbbccba
abbbbbbccbbbbbbba
abbbbbbccbbbbbbba
aaaaaaaaaaaaaaaaa
"""

SHIRTS = [
    {"id": "mob-mob", "name": "Mob", "title": "MOB", "tagline": "I RESPAWN EVERY 30 SECONDS", "layout": "screen",
     "hud": ["HP 10", "XP DROP 1"], "spr": {"b": "#4f8f3a", "c": "#a8d08d", "px": SLIME},
     "brief": "a grumpy green slime with angry eyebrows"},
    {"id": "mob-mini-boss", "name": "Mini Boss", "title": "MINI BOSS", "tagline": "I GUARD ONE DOOR. THAT IS IT.", "layout": "sign",
     "spr": {"b": "#b5432a", "c": SKIN, "px": MINIBOSS},
     "brief": "a scowling guard in a horned red helmet"},
    {"id": "mob-final-boss", "name": "Final Boss", "title": "FINAL BOSS", "tagline": "YES, I HAVE A SECOND FORM", "layout": "poster",
     "title_lines": ["FINAL", "BOSS"], "spr": {"b": "#b5432a", "c": "#f2c230", "px": BOSS},
     "brief": "a horned red flying monster with big bat wings and glowing yellow eyes"},
    {"id": "mob-overpowered", "name": "Overpowered", "title": "OVERPOWERED", "tagline": "PLEASE NERF ME", "layout": "badge",
     "spr": {"b": "#e8772e", "c": "#f2c230", "px": SHADES_SLIME},
     "brief": "an orange slime in sunglasses with sparkles around it"},
    {"id": "mob-cheeser", "name": "Cheeser", "title": "CHEESER", "tagline": "I SPAM THE BROKEN MOVE. IT WORKS.", "layout": "ticket",
     "ticket_label": "BANNED", "ticket_info": ["PATCH 1.0.2", "STILL WORKS"], "spr": {"b": "#f2c230", "c": "#c98a1e", "px": CHEESE},
     "brief": "a wedge of holey cheese"},
]
WHERE = {"badge": "in a round badge", "poster": "as a poster", "cartridge": "on a game cartridge label",
         "screen": "on a retro game screen", "sign": "on a diamond road sign", "ticket": "on a ticket stub"}


def listing(sh, inks):
    t = sh["name"]
    desc = (f"Front: a pixel art {sh['brief']}, {WHERE[sh['layout']]}, with {sh['title']} and the line {sh['tagline']}.\n\n"
            "A gift for the friend who plays the villain. Goes with the NPC shirts and the Protagonist shirt, so the whole crew has a role.\n\n"
            f"Details\nUnisex classic fit tee, printed to order.\n{len(inks)} ink colors, made for light shirt colors.\nScreen print friendly {len(inks)} color art.\nFront print on the chest.\n\n"
            "Sizing\nUnisex sizing. Order your usual size for a relaxed fit, or size down for a closer fit.\n\n"
            "Care\nWash cold inside out. Tumble dry low or hang dry. Do not iron the print.\n\n"
            "Printed when you order, so please allow a few business days before it ships.")
    tags = [t.lower() + " shirt", "boss fight shirt", "video game enemy", "gamer gift", "video game shirt", "retro pixel shirt",
            "funny gamer tee", "gift for friend", "group shirts", "matching shirts", "pixel art tee", "nerd gift", "rpg shirt"]
    L = json.load(open(os.path.join(ROOT, "what-do-you-think", "listing.json")))
    L["title"] = f"{t} T-Shirt, Funny Gamer Gift, Retro Pixel Art Tee, Video Game Villain Shirt, Matching Group Shirts"[:140]
    L["description"] = desc
    L["tags"] = [x[:20] for x in tags][:13]
    L["print"]["ink"] = " and ".join(inks)
    L["print"]["front"]["png"] = f"{sh['id']}/front.png"
    L["print"]["front"]["svg"] = f"{sh['id']}/front.svg"
    L["series"] = "mob"
    return L


def digital(sh, inks):
    D = json.load(open(os.path.join(ROOT, "what-do-you-think", "digital.json")))
    D["product"] = f"{sh['name']} shirt design files"
    D["file"] = f"packs/{sh['id']}-design-pack.zip"
    D["includes"] = [x.replace("two inks", f"{len(inks)} inks") for x in D["includes"]]
    D["description"] = re.sub(r"What Do You Think Of That shirt: .*?\. ",
        f"{sh['name']} shirt: a pixel art {sh['brief']}, {WHERE[sh['layout']]}, with {sh['title']} and the line {sh['tagline']}. ", D["description"]).replace("two ink colors", f"{len(inks)} ink colors")
    D["tags"] = ["shirt design", "svg", "png", "print file", "digital download", "print on demand", "screen print", "tshirt svg",
                 (sh["name"].lower() + " shirt")[:20], "gamer gift", "pixel art", "matching shirts", "video game humor"]
    D["series"] = "mob"
    return D


def build():
    S = json.load(open(os.path.join(ROOT, "shirts.json")))
    for sh in SHIRTS:
        gamekit.render(sh, sh["spr"], os.path.join(ROOT, sh["id"]))
        screenprint.main(sh["id"])
        sp = json.load(open(os.path.join(ROOT, sh["id"], "screenprint.json")))
        inks = sp["ink_colors"]
        json.dump(listing(sh, inks), open(os.path.join(ROOT, sh["id"], "listing.json"), "w"), indent=2)
        json.dump(digital(sh, inks), open(os.path.join(ROOT, sh["id"], "digital.json"), "w"), indent=2)
        make_pack.main(sh["id"])
        idea = f"{sh['name']}. A pixel art {sh['brief']}, {WHERE[sh['layout']]}, with the line {sh['tagline']}. Part of the Mob series, the enemies to go with the NPC shirts."
        entry = {"id": sh["id"], "name": sh["name"], "stage": "draft", "added": datetime.date.today().isoformat(), "idea": idea,
                 "folder": sh["id"], "files": True, "screenprint": sp["screen_print_friendly"], "back": False, "series": "mob"}
        S = [x for x in S if x["id"] != sh["id"]] + [entry]
        print(sh["id"], sp["summary"][:40], sp["sides"]["front"]["issues"])
    json.dump(S, open(os.path.join(ROOT, "shirts.json"), "w"), indent=2)


if __name__ == "__main__":
    build()
