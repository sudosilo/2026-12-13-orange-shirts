#!/usr/bin/env python3
"""Murphy's Slaw. Front only, two inks: dark ink and cabbage green.
A paper cup of coleslaw tipped on its side, shreds and a dressing puddle spilling out.
Title arched above, the law in small type below."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import cairosvg
import textpath as tp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "murphys-slaw")
W, H = 4500, 5400
INK, GREEN = "#1d2733", "#6a9a3a"
SW = 46  # line weight, about 0.15 in at 300 DPI


def arc_text(text, size, cx, cy, r, font="Inter-Black", tracking=0.0):
    """Outlined text set along the top of a circle, centered at 12 o'clock."""
    total = tp.width(text, size, font, tracking) - (0.45 * tp.width("'", size, font, 0) if "'" in text else 0)
    ang = -total / r / 2  # radians from vertical
    out = []
    for i, ch in enumerate(text):
        w = tp.width(ch, size, font, 0) * (0.55 if ch == "'" else 1) + (tracking * size if i < len(text) - 1 else 0)
        mid = ang + (w / 2) / r
        x = cx + r * math.sin(mid)
        y = cy - r * math.cos(mid)
        if ch != " ":
            d = tp.path(ch, size, 0, 0, font, "middle", 0)
            out.append(f'<path transform="translate({x:.1f} {y:.1f}) rotate({math.degrees(mid):.2f})" d="{d}" fill="{INK}"/>')
        ang += w / r
    return "\n".join(out)


def stroke(d, w=SW, color=INK):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def build():
    os.makedirs(OUT, exist_ok=True)
    parts = []

    # Title arched above
    parts.append(arc_text("MURPHY'S SLAW", 470, W / 2, 4150, 2900, tracking=-0.01))

    # Dressing puddle under everything, a wobbly outline with drips
    puddle = ("M 900 3910 C 1000 3770 1500 3730 1900 3770 C 2300 3690 2900 3730 3300 3790 "
              "C 3650 3830 3800 3930 3600 4000 C 3300 4090 2700 4060 2300 4090 "
              "C 1800 4130 1200 4110 1000 4050 C 820 4000 820 3960 900 3910 Z")
    parts.append(stroke(puddle))
    parts.append(stroke("M 1500 3870 C 1650 3850 1800 3860 1900 3890"))
    parts.append(stroke("M 2750 3920 C 2900 3900 3050 3910 3150 3940"))

    # Paper cup tipped on its side, mouth facing right, base on the left
    cup = ("M 950 2900 L 2350 2700 C 2420 2690 2470 2760 2470 3200 "
           "C 2470 3640 2420 3710 2350 3700 L 950 3500 Z")
    parts.append(f'<path d="{cup}" fill="none" stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round"/>')
    # Base of the cup, an ellipse end
    parts.append(stroke("M 950 2900 C 860 2960 860 3440 950 3500"))
    # Rim at the mouth
    parts.append(f'<ellipse cx="2470" cy="3200" rx="120" ry="520" fill="none" stroke="{INK}" stroke-width="{SW}"/>')
    # Paper pleat lines on the cup
    for x0, y0, y1 in ((1250, 2860, 3540), (1600, 2810, 3590), (1950, 2760, 3640)):
        parts.append(stroke(f"M {x0} {y0 + 40} L {x0} {y1 - 40}", 30))

    # Slaw shreds spilling out of the mouth across the puddle
    shreds = [
        "M 2650 2900 C 2750 2850 2900 2950 3050 2900",
        "M 2660 3050 C 2800 3000 2950 3120 3200 3060",
        "M 2670 3200 C 2850 3170 3000 3280 3300 3220",
        "M 2660 3350 C 2800 3330 2950 3440 3250 3400",
        "M 2650 3500 C 2750 3500 2900 3600 3150 3580",
        "M 2700 3650 C 2900 3640 3050 3720 3350 3700",
        "M 3150 3300 C 3300 3280 3450 3360 3600 3330",
        "M 3300 3500 C 3450 3480 3550 3560 3700 3540",
        "M 2900 2780 C 3000 2740 3120 2790 3200 2760",
    ]
    for d in shreds:
        parts.append(stroke(d, 70, GREEN))
    # Carrot bits, short dark ticks
    for x, y, a in ((2900, 3120, 20), (3150, 3480, -15), (3400, 3260, 30), (2780, 3560, -25), (3550, 3640, 10)):
        parts.append(f'<rect x="{x - 60}" y="{y - 22}" width="120" height="44" rx="22" fill="{INK}" transform="rotate({a} {x} {y})"/>')
    # A stray shred on the far side of the puddle
    parts.append(stroke("M 1200 3990 C 1300 3960 1400 4010 1500 3980", 70, GREEN))

    # Drips falling off the cup bottom
    for x, y in ((1500, 3610), (2100, 3700)):
        parts.append(f'<path d="M {x} {y} C {x - 40} {y + 70} {x - 40} {y + 120} {x} {y + 130} C {x + 40} {y + 120} {x + 40} {y + 70} {x} {y} Z" fill="{INK}"/>')

    # The law, small type below
    for i, line in enumerate(("ANYTHING THAT CAN GO SOGGY", "WILL GO SOGGY.")):
        size = 230
        base = 4500 + i * 330
        color = GREEN if i == 1 else INK
        parts.append(f'<path d="{tp.path(line, size, W / 2, base, "Inter-Black", tracking=0.02)}" fill="{color}"/>')

    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<title>Murphy\'s Slaw, front</title>' + "\n".join(parts) + "</svg>")
    open(os.path.join(OUT, "front.svg"), "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(OUT, "front.png"), output_width=W, output_height=H, dpi=300)


if __name__ == "__main__":
    build()
