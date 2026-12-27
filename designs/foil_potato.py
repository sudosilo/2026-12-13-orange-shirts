#!/usr/bin/env python3
"""Foil Potato. Front only, drawing only, no words. Six inks:
dark ink outline, foil gray, potato brown, butter yellow, chive green and bacon red.
A burrito wrapped in tin foil, but the open end is a baked potato with butter, chives and bacon bits."""
import math, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import cairosvg

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "foil-potato")
W, H = 4500, 5400
INK, FOIL, SKIN, BUTTER, CHIVE, BACON = "#1d2733", "#a9b3bc", "#a8703f", "#f4cf5d", "#4f8f3a", "#b5432a"
SW = 46


def build():
    os.makedirs(OUT, exist_ok=True)
    random.seed(7)
    s = f'stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round" stroke-linecap="round"'
    thin = f'stroke="{INK}" stroke-width="30" stroke-linecap="round" fill="none"'
    p = []
    # potato, behind the foil
    p.append(f'<ellipse cx="3260" cy="2230" rx="720" ry="580" fill="{SKIN}" {s}/>')
    for x, y in [(3600, 2500), (3350, 2650), (3780, 2300), (3150, 2600)]:
        p.append(f'<path d="M{x-28} {y} Q{x} {y-22} {x+28} {y}" {thin}/>')
    # split top showing the inside
    p.append(f'<path d="M2820 1970 C3000 1630 3650 1610 3880 1940 C3620 2190 3070 2200 2820 1970 Z" fill="{BUTTER}" {s}/>')
    # butter pat, tilted, with a drip
    p.append(f'<path d="M3230 1710 L3470 1675 L3505 1865 L3265 1905 Z" fill="{BUTTER}" {s}/>')
    # chives and bacon bits on the inside
    for i in range(22):
        x = random.uniform(3080, 3780)
        y = random.uniform(1760, 2070)
        if 3180 < x < 3540 and 1640 < y < 1950:
            continue
        a = random.uniform(-60, 60)
        p.append(f'<rect x="{x-50:.0f}" y="{y-13:.0f}" width="100" height="26" rx="13" fill="{CHIVE}" transform="rotate({a:.0f} {x:.0f} {y:.0f})"/>')
    for i in range(16):
        x = random.uniform(3080, 3780)
        y = random.uniform(1760, 2070)
        if 3180 < x < 3540 and 1640 < y < 1950:
            continue
        r = random.uniform(28, 40)
        pts = " ".join(f"L{x + r*(1+0.35*math.sin(k*2.3+i))*math.cos(k*math.pi/3):.0f} {y + r*(1+0.35*math.sin(k*2.3+i))*math.sin(k*math.pi/3):.0f}" for k in range(6))
        p.append(f'<path d="M{pts[1:]} Z" fill="{BACON}"/>')
    # foil wrap, crimped twist on the left, torn flare on the right
    right = [(2860, 1660), (2990, 1800), (2900, 1930), (3030, 2080), (2920, 2220), (3040, 2370), (2920, 2510), (3000, 2660), (2870, 2760)]
    d = "M1250 1830 C1700 1790 2300 1760 2860 1660 " + " ".join(f"L{x} {y}" for x, y in right[1:])
    d += " C2300 2640 1700 2620 1250 2580 L1110 2460 L990 2500 L1050 2340 L910 2260 L1050 2180 L950 2040 L1110 2040 L1070 1900 Z"
    p.append(f'<path d="{d}" fill="{FOIL}" {s}/>')
    # foil creases
    for a, b in [((1500, 1900), (1720, 2250)), ((1900, 2420), (2120, 2120)), ((2300, 1880), (2480, 2300)), ((2600, 2470), (2730, 2180))]:
        p.append(f'<path d="M{a[0]} {a[1]} L{b[0]} {b[1]}" {thin}/>')
    p.append(f'<path d="M1250 1830 L1250 2580" {thin}/>')
    body = "\n".join(p)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<title>Foil potato, front</title>'
           f'<g transform="translate(2250 1500) scale(1.12) translate(-2420 -2200)">{body}</g></svg>')
    open(os.path.join(OUT, "front.svg"), "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(OUT, "front.png"), output_width=W, output_height=H, dpi=300)


if __name__ == "__main__":
    build()
