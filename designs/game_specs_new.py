"""ORANGE PHONE EDIT: Dec 31 batch, ten game and app shirts for builds made after the first game series.
Same layouts and sprite rules as game_specs.py. Sprites live in game_sprites/new1.py."""

G = [
 # folder, title, name, kind, tagline, layout, sprite brief, extras
 ("cat-mosaic", "CAT MOSAIC", "Cat Mosaic", "browser game", "ONE CAT. ONE PIXEL. MANY OPINIONS.", "poster",
  "a sitting cat built from square pixels with its tail curled around its paws", {"title_lines": ["CAT", "MOSAIC"]}),
 ("tv-wall", "TV WALL", "TV Wall", "browser visualizer", "4096 SCREENS AND NOTHING ON", "screen",
  "an old box TV with rabbit ear antennas and a test pattern on the screen", {"hud": ["CH 03", "SCREENS 4096"]}),
 ("prism-wall", "PRISM WALL", "Prism Wall", "browser light toy", "BENDING LIGHT SINCE TUESDAY", "badge",
  "a hanging crystal prism scattering little squares of colored light across a wall", {}),
 ("dry-cleaner", "DRY CLEANER", "Dry Cleaner", "phone game", "PRESSED, NOT STRESSED", "ticket",
  "a pressed shirt on a wire hanger inside a plastic bag", {"ticket_label": "CLAIM 042", "ticket_info": ["1 SHIRT", "STARCH HEAVY"]}),
 ("pawn-shop", "PAWN SHOP", "Pawn Shop", "3D browser game", "EVERYTHING HAS A PRICE. MOSTLY $20.", "cartridge",
  "an electric guitar with a big price tag hanging off the neck", {}),
 ("pullup", "PULLUP", "Pullup", "glider game", "SLINGSHOT IN. GLIDE OUT.", "badge",
  "a little glider plane leaving a slingshot with speed lines behind it", {}),
 ("broadside", "BROADSIDE", "Broadside", "artillery duel game", "AIM HIGH. DUCK LOWER.", "screen",
  "a cannon on a wooden wheel firing a cannonball with a puff of smoke", {"hud": ["WIND 12", "SHOTS 3"]}),
 ("plc-3d", "PLC 3D", "PLC 3D", "PLC simulator", "I SPEAK FLUENT LADDER LOGIC", "poster",
  "a ladder logic rung with two contacts, a coil and a lit power rail", {"title_lines": ["PLC 3D"]}),
 ("hmi-sim", "HMI SIM", "HMI Sim", "control panel simulator", "ALARM ACKNOWLEDGED. PROBLEM IGNORED.", "sign",
  "a round pressure gauge with its needle buried in the red zone and a warning light on top", {}),
 ("dog-vanish", "DOG VANISH", "Dog Vanish", "optical illusion toy", "STARE AT THE DOT. LOSE THE DOG.", "badge",
  "a dog face with floppy ears and a red dot on its nose to stare at", {}),
]


def specs():
    out = []
    for folder, title, name, kind, tag, layout, brief, ex in G:
        d = {"id": "orange-" + folder, "game": folder, "title": title, "nice": name, "kind": kind, "tagline": tag,
             "layout": layout, "sprite": folder, "brief": brief}
        d.update(ex)
        out.append(d)
    return out
