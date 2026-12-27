#!/usr/bin/env python3
"""Foil Potato. Front only, drawing only, no words. Six inks:
dark ink outline, foil gray, foil highlight, potato brown, butter yellow and chive green.
A burrito wrapped in crinkled tin foil, twisted shut on one end and peeled open on the other,
where a steaming baked potato sits instead of a burrito: split, butter melting, chives and bacon bits."""
import math, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import cairosvg

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "foil-potato")
W, H = 4500, 5400
INK, FOIL, SHINE, SKIN, BUTTER, CHIVE = "#1d2733", "#9aa5af", "#dde3e8", "#a8703f", "#f4cf5d", "#4f8f3a"
SW = 46


def poly(pts):
    return "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + " Z"


def crinkle(x0, x1, y0, y1, n, amp):
    return [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n + random.uniform(-amp, amp)) for i in range(n + 1)]


def blob(cx, cy, rx, ry, wob, n=160, seed=0):
    out = []
    for i in range(n):
        t = 2 * math.pi * i / n
        r = 1 + wob * (math.sin(2 * t + seed) * 0.6 + math.sin(3 * t + 2 * seed) * 0.4)
        out.append((cx + rx * r * math.cos(t), cy + ry * r * math.sin(t)))
    return out


def build():
    os.makedirs(OUT, exist_ok=True)
    random.seed(11)
    s = f'stroke="{INK}" stroke-width="{SW}" stroke-linejoin="round" stroke-linecap="round"'
    thin = f'stroke="{INK}" stroke-width="30" stroke-linejoin="round" stroke-linecap="round" fill="none"'
    p = []

    # steam
    for x in (3240, 3470, 3700):
        d = f"M{x} 1640 C{x-70} 1560 {x+70} 1500 {x} 1420 C{x-70} 1340 {x+70} 1280 {x} 1200"
        p.append(f'<path d="{d}" {thin}/>')


    # potato
    p.append(f'<path d="{poly(blob(3400, 2230, 640, 520, 0.05, seed=1.3))}" fill="{SKIN}" {s}/>')
    for i in range(7):
        a = random.uniform(0.3, 2.4)
        rr = random.uniform(0.55, 0.9)
        x, y = 3400 + 640 * rr * math.cos(a), 2230 + 520 * rr * math.sin(a)
        if y > 2120:
            p.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="14" fill="{INK}"/>')
    for x, y in [(3720, 2500), (3480, 2620), (3880, 2300)]:
        p.append(f'<path d="M{x-34} {y} Q{x} {y-26} {x+34} {y}" {thin}/>')

    # split top, fluffy scalloped edge
    flesh = []
    cx, cy, rx, ry = 3440, 1960, 470, 175
    for i in range(240):
        t = 2 * math.pi * i / 240
        r = 1 + 0.07 * abs(math.sin(9 * t)) ** 0.5
        flesh.append((cx + rx * r * math.cos(t), cy + ry * r * math.sin(t)))
    p.append(f'<path d="{poly(flesh)}" fill="{BUTTER}" {s}/>')

    # melting butter: puddle, then the pat
    pud = blob(3470, 1940, 280, 110, 0.12, n=90, seed=0.7)
    p.append(f'<path d="{poly(pud)}" fill="{BUTTER}" {s}/>')
    p.append(f'<path d="M3330 1770 L3600 1745 L3625 1905 L3350 1935 Z" fill="{BUTTER}" {s}/>')
    p.append(f'<path d="M3380 1810 L3540 1795" {thin}/>')

    # chives and bacon bits
    def free(x, y):
        inside = ((x - cx) / (rx * 0.92)) ** 2 + ((y - cy) / (ry * 0.85)) ** 2 < 1
        on_butter = ((x - 3470) / 260) ** 2 + ((y - 1880) / 150) ** 2 < 1
        return inside and not on_butter
    placed = 0
    while placed < 16:
        x, y = random.uniform(cx - rx, cx + rx), random.uniform(cy - ry, cy + ry)
        if not free(x, y):
            continue
        placed += 1
        if placed % 3 == 0:
            p.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="20" fill="none" stroke="{CHIVE}" stroke-width="16"/>')
        else:
            a = random.uniform(-70, 70)
            p.append(f'<rect x="{x-50:.0f}" y="{y-13:.0f}" width="100" height="26" rx="13" fill="{CHIVE}" transform="rotate({a:.0f} {x:.0f} {y:.0f})"/>')
    placed = 0
    while placed < 9:
        x, y = random.uniform(cx - rx, cx + rx), random.uniform(cy - ry, cy + ry)
        if not free(x, y):
            continue
        placed += 1
        r = random.uniform(26, 38)
        pts = [(x + r * (1 + 0.3 * math.sin(k * 2.1 + placed)) * math.cos(k * math.pi / 3), y + r * (1 + 0.3 * math.sin(k * 2.1 + placed)) * math.sin(k * math.pi / 3)) for k in range(6)]
        p.append(f'<path d="{poly(pts)}" fill="{SKIN}" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/>')

    # foil body, crinkled edges, rim on the right, neck on the left
    top = crinkle(1250, 2870, 1800, 1760, 16, 16)
    bot = crinkle(2870, 1250, 2640, 2600, 16, 16)
    body = top + [(2960, 1690), (2930, 1840), (3040, 1950), (2950, 2080), (3060, 2200), (2950, 2330), (3050, 2460), (2940, 2560), (2990, 2710)] + bot + [(1120, 2400), (1040, 2330), (1040, 2070), (1120, 2000)]
    p.append(f'<path d="{poly(body)}" fill="{FOIL}" {s}/>')
    # shine facets along the upper side
    band_top = crinkle(1300, 2820, 1870, 1840, 14, 14)
    band_bot = crinkle(2820, 1300, 1960, 1990, 14, 22)
    p.append(f'<path d="{poly(band_top + band_bot)}" fill="{SHINE}"/>')
    for x0 in (1500, 2050, 2550):
        p.append(f'<path d="{poly([(x0, 2090), (x0 + 220, 2075), (x0 + 200, 2105), (x0 + 10, 2120)])}" fill="{SHINE}"/>')
    torn = [(2930, 1840), (3040, 1950), (2950, 2080), (3060, 2200), (2950, 2330), (3050, 2460), (2940, 2560)]
    inner = [(x - 80, y) for x, y in reversed(torn)]
    p.append(f'<path d="{poly(torn + inner)}" fill="{SHINE}"/>')
    for y0 in (2240, 2420):
        pts = crinkle(1350 + (y0 - 2240), 2650 - (y0 - 2240) // 2, y0, y0 - 20, 9, 45)
        p.append(f'<path d="M' + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + f'" {thin}/>')
    # twisted end
    fan = [(1040, 2070), (900, 1880), (830, 1960), (700, 1850), (720, 2010), (600, 2060), (700, 2150), (580, 2240), (700, 2300), (620, 2420), (760, 2420), (760, 2560), (890, 2470), (1040, 2330)]
    p.append(f'<path d="{poly(fan)}" fill="{FOIL}" {s}/>')
    p.append(f'<path d="{poly([(900, 1990), (760, 2060), (740, 2120), (880, 2080)])}" fill="{SHINE}"/>')
    for q in [(700, 2010), (700, 2150), (700, 2300), (760, 2420)]:
        p.append(f'<path d="M1030 2200 L{q[0]+40} {q[1]}" {thin}/>')
    p.append(f'<path d="M1120 2000 C1080 2100 1080 2300 1120 2400" {thin}/>')

    art = "\n".join(p)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<title>Foil potato, front</title>'
           f'<g transform="translate(2250 1700) rotate(-7) scale(1.02) translate(-2300 -2100)">{art}</g></svg>')
    open(os.path.join(OUT, "front.svg"), "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(OUT, "front.png"), output_width=W, output_height=H, dpi=300)


if __name__ == "__main__":
    build()
