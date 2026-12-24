#!/usr/bin/env python3
"""Do not use ranch dressing as lubricant. Shop sign under a vertical knee mill. Front only, two inks: blue and dark navy."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import cairosvg
import textpath as tp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "ranch-lubricant")
W, H = 4500, 5400
BLUE, INK = "#2f7de1", "#1d2733"
L = 46


def p(d, fill=BLUE):
    return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{L}" stroke-linejoin="round"/>'


def r(x, y, w, h, rx=30, fill=BLUE):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{INK}" stroke-width="{L}"/>'


def c(x, y, rad, fill=BLUE):
    return f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{fill}" stroke="{INK}" stroke-width="{L}"/>'


def ln(d, w=L):
    return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def knob(x, y, rad=48):
    return f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{INK}"/>'


def mill():
    """Side view of a plain vertical knee mill, head on the left and column on the right."""
    o = []
    # base and column
    o.append(p("M1500 3130 L3330 3130 L3330 2960 Q3330 2900 3270 2900 L1560 2900 Q1500 2900 1500 2960 Z"))
    o.append(p("M2560 2900 L2560 1290 L3080 1290 C3080 1800 3230 2200 3230 2900 Z"))
    o.append(r(2720, 2230, 330, 460, 40, "none"))
    o.append(knob(2990, 2460, 26))
    # knee, its elevating screw and dovetail
    o.append(r(1960, 2540, 130, 360, 10, INK))
    o.append(p("M1720 2240 L2560 2240 L2560 2700 L2330 2700 C2150 2700 1900 2600 1720 2440 Z"))
    o.append(ln("M2470 2260 L2470 2690", 34))
    # saddle and table with T slots
    o.append(r(1800, 2110, 640, 130, 14))
    o.append(r(1120, 1950, 1330, 165, 14))
    o.append(ln("M1180 2032 L2390 2032", 34))
    # table handwheel and knee crank
    o.append(c(1010, 2032, 135, "none"))
    o.append(ln("M1010 1900 L1010 2164 M878 2032 L1010 2032", 34))
    o.append(knob(1010, 2032, 50))
    o.append(r(890, 1770, 56, 160, 20, INK))
    o.append(ln("M1720 2360 L1500 2360 L1440 2560", 56))
    o.append(knob(1440, 2570, 56))
    # vise and part on the table
    o.append(p("M1500 1950 L1500 1760 L1610 1760 L1610 1850 L1890 1850 L1890 1760 L2000 1760 L2000 1950 Z"))
    o.append(r(1610, 1730, 280, 120, 4, INK))
    # turret and ram
    o.append(r(2500, 1170, 640, 130, 24))
    o.append(p("M1960 930 L3330 930 L3400 990 L3400 1110 L3330 1170 L1960 1170 Z"))
    o.append(ln("M2150 1050 L3260 1050", 34))
    # head, motor, belt cover
    o.append(r(1520, 330, 460, 420, 50))
    for x in (1625, 1705, 1785, 1865):
        o.append(ln(f"M{x} 420 L{x} 660", 34))
    o.append(r(1420, 750, 640, 190, 50))
    o.append(p("M1490 940 L2010 940 L2010 1290 Q2010 1340 1960 1340 L1540 1340 Q1490 1340 1490 1290 Z"))
    o.append(c(1750, 1130, 95, "none"))
    o.append(knob(1750, 1130, 34))
    # quill, spindle, cutter
    o.append(r(1640, 1340, 220, 170, 10))
    o.append(r(1675, 1510, 150, 90, 8))
    o.append(r(1725, 1600, 50, 120, 4, INK))
    # quill feed handle
    o.append(ln("M1490 1180 L1330 1180", 56))
    o.append(ln("M1330 1180 L1180 960 M1330 1180 L1100 1290 M1330 1180 L1390 1440", 40))
    for x, y in ((1180, 960), (1100, 1290), (1390, 1440)):
        o.append(knob(x, y, 56))
    return "\n".join(o)


def text(t, size, y, font="Inter-Black", tr=-0.01, fill=INK):
    return f'<path d="{tp.path(t, size, W / 2, y, font, tracking=tr)}" fill="{fill}"/>'


def fit(t, width, font="Inter-Black", tr=-0.01):
    return 100 * width / tp.width(t, 100, font, tr)


def build():
    os.makedirs(OUT, exist_ok=True)
    parts = [f'<g transform="translate(0 -30)">{mill()}</g>']
    y = 3300
    parts.append(f'<rect x="430" y="{y}" width="3640" height="1420" rx="110" fill="none" stroke="{INK}" stroke-width="70"/>')
    for t, w, yy, col in (("DO NOT USE", 1900, 3690, INK), ("RANCH DRESSING", 3180, 4150, BLUE), ("AS LUBRICANT", 2700, 4560, INK)):
        parts.append(text(t, fit(t, w), yy, fill=col))
    for x in (590, 3910):
        for yy in (y + 160, y + 1260):
            parts.append(knob(x, yy, 44))
    s = "I can't believe we had to make the sign"
    parts.append(text(s, fit(s, 2500, "Inter-Bold", 0), 4960, "Inter-Bold", 0))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<title>Do not use ranch dressing as lubricant, front</title>' + "\n".join(parts) + "</svg>")
    open(os.path.join(OUT, "front.svg"), "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(OUT, "front.png"), output_width=W, output_height=H, dpi=300)


if __name__ == "__main__":
    build()
