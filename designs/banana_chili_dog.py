#!/usr/bin/env python3
"""Banana Chili Dog. Front only, drawing only, no words. Four inks:
dark ink outline, bun tan, banana yellow and chili red.
A banana lying in a hot dog bun with chili piled on top."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import cairosvg

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "banana-chili-dog")
W, H = 4500, 5400
INK, TAN, YELLOW, CHILI = "#1d2733", "#d9a35b", "#f2c230", "#b5432a"
SW = 46


def cub(p0, p1, p2, p3, t):
    u = 1 - t
    return tuple(u**3 * a + 3 * u * u * t * b + 3 * u * t * t * c + t**3 * d for a, b, c, d in zip(p0, p1, p2, p3))


TOP = ((650, 1700), (1300, 1950), (3200, 1950), (3850, 1700))


def chili_path():
    pts = [cub(*TOP, t) for t in [i / 800 for i in range(800 + 1)]]
    seg = [p for p in pts if 1250 <= p[0] <= 3250]
    lower = [(x, y + 40) for x, y in seg]
    upper = []
    n = len(seg)
    for i, (x, y) in enumerate(seg):
        f = math.sin(math.pi * i / (n - 1))
        bump = 190 * abs(math.sin(math.pi * 7 * i / (n - 1))) ** 0.45
        upper.append((x, y - 30 - f ** 0.5 * (bump + 120)))
    d = f"M{lower[0][0]:.0f} {lower[0][1]:.0f} " + " ".join(f"L{x:.0f} {y:.0f}" for x, y in upper)
    d += " " + " ".join(f"L{x:.0f} {y:.0f}" for x, y in reversed(lower)) + " Z"
    beans = []
    for k, i in enumerate(range(6, n - 6, max(1, n // 11))):
        x, y = upper[i]
        yb = y + (lower[i][1] - y) * (0.35 + 0.25 * ((k % 3) / 2))
        beans.append(f'<ellipse cx="{x:.0f}" cy="{yb:.0f}" rx="44" ry="28" transform="rotate({(k*37)%60-30} {x:.0f} {yb:.0f})" fill="{INK}"/>')
    return d, beans


def build():
    os.makedirs(OUT, exist_ok=True)
    s = f'stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round" stroke-linecap="round"'
    parts = []
    parts.append(f'<path d="M900 1960 C900 1560 3600 1560 3600 1960 Z" fill="{TAN}" {s}/>')
    (a, b, c, d) = TOP
    parts.append(f'<path d="M650 1700 C1300 2450 3200 2450 3850 1700 C3200 1950 1300 1950 650 1700 Z" fill="{YELLOW}" {s}/>')
    parts.append(f'<path d="M3800 1720 L3930 1560 L4010 1610 L3880 1770 Z" fill="{INK}"/>')
    parts.append(f'<ellipse cx="660" cy="1705" rx="40" ry="30" fill="{INK}"/>')
    cd, beans = chili_path()
    parts.append(f'<path d="{cd}" fill="{CHILI}" {s}/>')
    parts += beans
    parts.append(f'<path d="M780 1950 C780 2700 3720 2700 3720 1950 C3300 2300 1200 2300 780 1950 Z" fill="{TAN}" {s}/>')
    parts.append(f'<path d="M1250 2420 C1800 2540 2700 2540 3250 2420" fill="none" {s}/>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<title>Banana chili dog, front</title>' + "\n".join(parts) + "</svg>")
    open(os.path.join(OUT, "front.svg"), "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(OUT, "front.png"), output_width=W, output_height=H, dpi=300)


if __name__ == "__main__":
    build()
