#!/usr/bin/env python3
"""Banana Peel Dog. Front only, drawing only, no words. Four inks:
dark ink outline, banana yellow, hot dog brown and chili red.
A banana standing up with its peel pulled down, and inside is a hot dog with chili on top."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import cairosvg

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "banana-peel-dog")
W, H = 4500, 5400
INK, YELLOW, DOG, CHILI = "#1d2733", "#f2c230", "#d9844a", "#b5432a"
SW = 46
DY = -450


def m(x):
    return 4500 - x


def chili():
    cx, cy = 2250, 1700
    up = []
    for i in range(241):
        th = math.pi + math.pi * i / 240
        r = 370 + 95 * abs(math.sin(5 * (th - math.pi))) ** 0.45
        up.append((cx + r * math.cos(th), cy + r * 0.85 * math.sin(th)))
    lo = []
    drips = {1960: 160, 2120: 250, 2320: 130, 2500: 210}
    for i in range(241):
        x = up[-1][0] - (up[-1][0] - up[0][0]) * i / 240
        y = cy + 40
        for dx, dl in drips.items():
            y += dl * math.exp(-((x - dx) / 45) ** 2)
        lo.append((x, y))
    pts = up + lo
    d = "M" + " L".join(f"{x:.0f} {y + DY:.0f}" for x, y in pts) + " Z"
    beans = []
    for k, (bx, by) in enumerate([(1990, 1600), (2140, 1480), (2300, 1580), (2460, 1500), (2070, 1720), (2400, 1710), (2240, 1360), (2230, 1700)]):
        beans.append(f'<ellipse cx="{bx}" cy="{by + DY}" rx="44" ry="28" transform="rotate({(k*41)%70-35} {bx} {by + DY})" fill="{INK}"/>')
    return d, beans


def build():
    os.makedirs(OUT, exist_ok=True)
    s = f'stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round" stroke-linecap="round"'
    g = f'<g transform="translate(0 {DY})">'
    parts = [g]
    parts.append(f'<path d="M2000 2600 L2000 1720 A250 250 0 0 1 2500 1720 L2500 2600 Z" fill="{DOG}" {s}/>')
    parts.append(f'<path d="M2400 1950 L2400 2380" fill="none" {s}/>')
    lf = "M1900 2480 C1700 2560 1470 2820 1430 3180 C1580 3020 1820 2780 2060 2640 Z"
    rf = f"M{m(1900)} 2480 C{m(1700)} 2560 {m(1470)} 2820 {m(1430)} 3180 C{m(1580)} 3020 {m(1820)} 2780 {m(2060)} 2640 Z"
    parts.append(f'<path d="{lf}" fill="{YELLOW}" {s}/>')
    parts.append(f'<path d="{rf}" fill="{YELLOW}" {s}/>')
    parts.append(f'<path d="M1880 2480 C1880 3200 2050 3900 2290 4260 L2390 4240 C2570 3800 2640 3200 2620 2480 C2500 2580 2000 2580 1880 2480 Z" fill="{YELLOW}" {s}/>')
    parts.append(f'<path d="M2270 4230 L2300 4380 L2400 4370 L2400 4220 Z" fill="{INK}"/>')
    parts.append(f'<path d="M2040 2560 C1990 2920 2090 3270 2250 3480 C2410 3270 2510 2920 2460 2560 C2330 2600 2170 2600 2040 2560 Z" fill="{YELLOW}" {s}/>')
    parts.append("</g>")
    cd, beans = chili()
    parts.append(f'<path d="{cd}" fill="{CHILI}" {s}/>')
    parts += beans
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<title>Banana peel dog, front</title><g transform="translate(2250 600) scale(1.3) translate(-2250 -600)">' + "\n".join(parts) + '</g>' + "</svg>")
    open(os.path.join(OUT, "front.svg"), "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(OUT, "front.png"), output_width=W, output_height=H, dpi=300)


if __name__ == "__main__":
    build()
