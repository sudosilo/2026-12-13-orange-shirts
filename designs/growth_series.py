#!/usr/bin/env python3
"""Growth series. Six front-only shirts, two inks each, about hardship and growth.

Usage: python3 designs/growth_series.py [id ...]
Ids: cracked-open, bad-week-good-idea, sweet-spot, easy-forget, inside-the-box, max-hp
"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import cairosvg
import textpath as tp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 4500, 5400
INK = "#1d2733"
SW = 46
MAXW = 3900


def text(t, size, y, color=INK, font="Inter-Black", tracking=0.01, x=W / 2, anchor="middle"):
    w = tp.width(t, size, font, tracking)
    if w > MAXW:
        size = size * MAXW / w
    return f'<path d="{tp.path(t, size, x, y, font, anchor, tracking)}" fill="{color}"/>'


def stroke(d, color=INK, w=SW, cap="round"):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="{cap}" stroke-linejoin="round"/>'


def fill(d, color=INK):
    return f'<path d="{d}" fill="{color}"/>'


def save(folder, title, parts):
    out = os.path.join(ROOT, folder)
    os.makedirs(out, exist_ok=True)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<title>{title}, front</title>' + "\n".join(parts) + "</svg>")
    open(os.path.join(out, "front.svg"), "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(out, "front.png"),
                     output_width=W, output_height=H, dpi=300)


def bulb(cx, cy, r, glass=INK, glow=None):
    """Light bulb outline with screw base. cy is the center of the glass."""
    p = []
    neck = r * 0.48
    top = cy + r * 0.78
    d = (f"M {cx - neck} {top + r * 0.35} "
         f"C {cx - neck} {top} {cx - r} {cy + r * 0.45} {cx - r} {cy} "
         f"A {r} {r} 0 1 1 {cx + r} {cy} "
         f"C {cx + r} {cy + r * 0.45} {cx + neck} {top} {cx + neck} {top + r * 0.35} Z")
    p.append(stroke(d, glass))
    base = top + r * 0.35
    for i in range(3):
        y = base + 60 + i * 90
        p.append(stroke(f"M {cx - neck + 10} {y} L {cx + neck - 10} {y}", glass, 50))
    p.append(stroke(f"M {cx - neck * 0.5} {base + 330} L {cx + neck * 0.5} {base + 330}", glass, 50))
    fc = glow or glass
    p.append(stroke(f"M {cx - neck * 0.6} {top + r * 0.3} L {cx - neck * 0.6} {cy + r * 0.15} "
                    f"L {cx - neck * 0.3} {cy - r * 0.15} L {cx} {cy + r * 0.15} "
                    f"L {cx + neck * 0.3} {cy - r * 0.15} L {cx + neck * 0.6} {cy + r * 0.15} "
                    f"L {cx + neck * 0.6} {top + r * 0.3}", fc, 38))
    return p


def cracked_open():
    GREEN = "#4f8f34"
    p = [text("CRACKED OPEN", 470, 1050)]
    # Clay pot, rim band then tapered body
    p.append(stroke("M 1350 2450 L 3150 2450 L 3150 2780 L 1350 2780 Z"))
    p.append(stroke("M 1450 2780 L 1700 4250 L 2800 4250 L 3050 2780"))
    # Crack running from the rim down the body, opened in the middle
    crack_l = "M 2180 2450 L 2120 2640 L 2230 2860 L 2130 3120 L 2250 3420 L 2170 3700"
    crack_r = "M 2320 2450 L 2260 2640 L 2370 2860 L 2270 3120 L 2390 3420 L 2170 3700"
    p.append(stroke(crack_l))
    p.append(stroke(crack_r))
    p.append(stroke("M 2130 3120 L 1950 3250", INK, 32))
    p.append(stroke("M 2390 3420 L 2560 3560", INK, 32))
    # Sprout pushing up through the crack
    p.append(stroke("M 2250 3050 C 2230 2600 2300 2200 2250 1650", GREEN, 70))
    p.append(fill("M 2255 2000 C 2050 1780 1750 1760 1560 1880 C 1720 2100 2020 2160 2255 2000 Z", GREEN))
    p.append(fill("M 2260 1750 C 2440 1480 2780 1420 2990 1500 C 2860 1760 2520 1850 2260 1750 Z", GREEN))
    p.append(fill("M 2255 2380 C 2420 2250 2620 2260 2720 2330 C 2600 2470 2400 2480 2255 2380 Z", GREEN))
    p.append(text("SOMETHING GREW THROUGH", 250, 4750))
    save("cracked-open", "Cracked Open", p)


def bad_week_good_idea():
    GOLD = "#d99a1e"
    p = [text("BAD WEEK.", 470, 1050)]
    # Storm cloud
    cloud = ("M 1350 2050 C 1150 2050 1050 1850 1150 1700 C 1200 1550 1400 1500 1500 1560 "
             "C 1580 1320 1900 1240 2100 1380 C 2250 1180 2650 1200 2750 1450 "
             "C 2950 1380 3250 1480 3250 1720 C 3400 1780 3420 2050 3200 2050 Z")
    p.append(stroke(cloud))
    for x in (1550, 2900):
        p.append(stroke(f"M {x} 2180 L {x - 60} 2330", INK, 40))
    # Lightning bolt into the bulb
    p.append(fill("M 2380 1950 L 2080 2500 L 2300 2500 L 2120 2950 L 2600 2380 L 2370 2380 L 2560 1950 Z", GOLD))
    # Bulb with glow rays
    p.extend(bulb(2250, 3400, 380, INK, GOLD))
    for a in (-60, -30, 30, 60, 0):
        if a == 0:
            continue
        r1, r2 = 500, 650
        ax = math.radians(a + 180 if abs(a) > 90 else a)
        x1, y1 = 2250 + r1 * math.sin(math.radians(a)), 3400 - r1 * math.cos(math.radians(a))
        x2, y2 = 2250 + r2 * math.sin(math.radians(a)), 3400 - r2 * math.cos(math.radians(a))
        p.append(stroke(f"M {x1:.0f} {y1:.0f} L {x2:.0f} {y2:.0f}", GOLD, 60))
    for side in (-1, 1):
        p.append(stroke(f"M {2250 + side * 520} 3480 L {2250 + side * 680} 3520", GOLD, 60))
    p.append(text("GOOD IDEA.", 470, 4800))
    save("bad-week-good-idea", "Bad Week Good Idea", p)


def sweet_spot():
    GREEN = "#4f8f34"
    p = [text("THE SWEET SPOT", 440, 1000)]
    ox, oy, xr, yt = 950, 3850, 3700, 1500
    p.append(stroke(f"M {ox} {yt} L {ox} {oy} L {xr} {oy}", INK, 46, "butt"))
    p.append(fill(f"M {xr + 120} {oy} L {xr - 20} {oy - 80} L {xr - 20} {oy + 80} Z"))
    p.append(fill(f"M {ox} {yt - 120} L {ox - 80} {yt + 20} L {ox + 80} {yt + 20} Z"))
    # Hump curve, peak in the middle
    curve = (f"M 1150 3600 C 1700 3550 1850 2100 2325 2100 C 2800 2100 2950 3550 3500 3600")
    p.append(stroke(curve, GREEN, 80))
    p.append(f'<circle cx="2325" cy="2100" r="110" fill="{INK}"/>')
    # You are here callout
    p.append(text("YOU ARE HERE", 170, 1760))
    p.append(stroke("M 2325 1820 L 2325 1940", INK, 34))
    # X labels
    for x, t in ((1250, "NONE"), (2325, "SOME"), (3400, "TOO MUCH")):
        p.append(stroke(f"M {x} {oy - 40} L {x} {oy + 40}", INK, 30))
        p.append(text(t, 170, oy + 250, INK, "Inter-Black", 0.02, x))
    p.append(text("HARDSHIP", 230, oy + 620, GREEN))
    # Y label rotated
    lbl = tp.path("DOING FINE", 170, 0, 0, "Inter-Black", "middle", 0.04)
    p.append(f'<path transform="translate({ox - 120} {(yt + oy) / 2}) rotate(-90)" d="{lbl}" fill="{INK}"/>')
    save("sweet-spot", "The Sweet Spot", p)


def easy_forget():
    RUST = "#c4542b"
    p = [text("IF IT WAS EASY", 440, 1250)]
    cy = 2950
    # Bar
    p.append(stroke(f"M 700 {cy} L 3800 {cy}", INK, 90, "round"))
    # Book stacks as plates, spines vertical
    def books(x0, direction):
        specs = [(260, 1500), (230, 1260), (200, 1020)]
        out, x = [], x0
        for wdt, hgt in specs:
            xa = x if direction > 0 else x - wdt
            out.append(fill(f"M {xa} {cy - hgt / 2} L {xa + wdt} {cy - hgt / 2} L {xa + wdt} {cy + hgt / 2} L {xa} {cy + hgt / 2} Z", RUST))
            for f in (0.22, 0.78):
                yy = cy - hgt / 2 + hgt * f
                out.append(f'<rect x="{xa + 40}" y="{yy - 18}" width="{wdt - 80}" height="36" fill="{INK}"/>')
            x += direction * (wdt + 30)
        return out
    p.extend(books(1500, -1))
    p.extend(books(3000, 1))
    # Collars
    for x in (1530, 2930):
        p.append(fill(f"M {x} {cy - 160} L {x + 40} {cy - 160} L {x + 40} {cy + 160} L {x} {cy + 160} Z"))
    # Effort marks
    for x, y, a in ((2050, 2350, -20), (2250, 2250, 0), (2450, 2350, 20)):
        p.append(f'<path transform="rotate({a} {x} {y})" d="M {x} {y - 120} C {x - 70} {y - 10} {x - 60} {y + 70} {x} {y + 80} C {x + 60} {y + 70} {x + 70} {y - 10} {x} {y - 120} Z" fill="{INK}"/>')
    p.append(text("YOU'D FORGET IT.", 440, 4650))
    save("easy-forget", "If It Was Easy", p)


def inside_the_box():
    GOLD = "#d99a1e"
    p = [text("THINK INSIDE", 440, 1150)]
    x0, y0, s = 1350, 1550, 1800
    p.append(stroke(f"M {x0} {y0} L {x0 + s} {y0} L {x0 + s} {y0 + s} L {x0} {y0 + s} Z", INK, 70, "butt"))
    cx, cy = x0 + s / 2, y0 + s / 2 - 120
    p.extend(bulb(cx, cy, 330, INK, GOLD))
    for a in (-90, -55, -20, 20, 55, 90):
        r1 = 450
        x1, y1 = cx + r1 * math.sin(math.radians(a)), cy - r1 * math.cos(math.radians(a))
        # run each ray out until it meets the box wall
        dx, dy = math.sin(math.radians(a)), -math.cos(math.radians(a))
        t = min([(x0 + 80 - cx) / dx if dx < 0 else (x0 + s - 80 - cx) / dx if dx > 0 else 1e9,
                 (y0 + 80 - cy) / dy if dy < 0 else 1e9])
        x2, y2 = cx + t * dx, cy + t * dy
        p.append(stroke(f"M {x1:.0f} {y1:.0f} L {x2:.0f} {y2:.0f}", GOLD, 60))
    p.append(text("THE BOX", 520, 4150))
    p.append(text("LIMITS MAKE IT BRIGHTER", 200, 4600, GOLD))
    save("inside-the-box", "Think Inside The Box", p)


HEART = [".XX.XX.", "XXXXXXX", "XXXXXXX", ".XXXXX.", "..XXX..", "...X..."]
HEART_EMPTY = [".XX.XX.", "X..X..X", "X.....X", ".X...X.", "..X.X..", "...X..."]


def pixels(grid, x0, y0, px, color):
    out = []
    for r, row in enumerate(grid):
        c = 0
        while c < len(row):
            if row[c] == "X":
                s = c
                while c < len(row) and row[c] == "X":
                    c += 1
                out.append(f'<rect x="{x0 + s * px}" y="{y0 + r * px}" width="{(c - s) * px}" height="{px}" fill="{color}"/>')
            else:
                c += 1
    return out


def max_hp():
    RED = "#c8323a"
    p = [text("TAKE DAMAGE", 460, 1150)]
    px, gap = 90, 120
    hw = 7 * px
    # Row one: two full hearts and one lost
    row1 = 3 * hw + 2 * gap
    x = W / 2 - row1 / 2
    for i in range(3):
        p.extend(pixels(HEART if i < 2 else HEART_EMPTY, x + i * (hw + gap), 1600, px, RED if i < 2 else INK))
    # Pixel arrow down
    ARROW = ["..XXX..", "..XXX..", "..XXX..", "XXXXXXX", ".XXXXX.", "..XXX..", "...X..."]
    p.extend(pixels(ARROW, W / 2 - 3.5 * 70, 2350, 70, INK))
    # Row two: four full hearts
    row2 = 4 * hw + 3 * gap
    x = W / 2 - row2 / 2
    for i in range(4):
        p.extend(pixels(HEART, x + i * (hw + gap), 3050, px, RED))
    p.append(text("+1", 300, 3330, INK, "Inter-Black", 0, x + row2 + 90, "start"))
    p.append(text("GAIN MAX HP", 460, 4500, RED))
    save("max-hp", "Take Damage Gain Max HP", p)


BUILDERS = {
    "cracked-open": cracked_open,
    "bad-week-good-idea": bad_week_good_idea,
    "sweet-spot": sweet_spot,
    "easy-forget": easy_forget,
    "inside-the-box": inside_the_box,
    "max-hp": max_hp,
}

if __name__ == "__main__":
    for k in (sys.argv[1:] or BUILDERS):
        BUILDERS[k]()
