#!/usr/bin/env python3
"""Plug Nuke. A mushroom cloud, and under it a plug headed into a wall outlet. No words. Front only, three inks."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import cairosvg
import skia
import svgelements as se
from screenprint import svg_d, union, to_skia

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "plug-nuke")
W, H = 4500, 5400
INK, RED, ORANGE = "#1d2733", "#c8202a", "#f08c1a"
LINE = 46


def circle(cx, cy, r):
    k = 0.5523
    p = skia.Path(); p.moveTo(cx + r, cy)
    p.cubicTo(cx + r, cy + r * k, cx + r * k, cy + r, cx, cy + r)
    p.cubicTo(cx - r * k, cy + r, cx - r, cy + r * k, cx - r, cy)
    p.cubicTo(cx - r, cy - r * k, cx - r * k, cy - r, cx, cy - r)
    p.cubicTo(cx + r * k, cy - r, cx + r, cy - r * k, cx + r, cy)
    p.close(); return p


def rrect(x0, y0, x1, y1, r):
    return to_skia(se.Path(f"M{x0 + r} {y0} L{x1 - r} {y0} Q{x1} {y0} {x1} {y0 + r} L{x1} {y1 - r} Q{x1} {y1} {x1 - r} {y1} "
                           f"L{x0 + r} {y1} Q{x0} {y1} {x0} {y1 - r} L{x0} {y0 + r} Q{x0} {y0} {x0 + r} {y0} Z"))


def puffs(cx, cy, rx, ry, n, r, jitter=0.0):
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n
        rr = r * (1 + jitter * math.sin(i * 2.3))
        out.append(circle(cx + rx * math.cos(a), cy + ry * math.sin(a), rr))
    return out


def d(p):
    return svg_d(p)


def build():
    os.makedirs(OUT, exist_ok=True)
    parts = []
    diff = skia.PathOp.kDifference_PathOp
    cx = W / 2

    # mushroom cloud: cap, ring, stem, base
    cap = union(puffs(cx, 1050, 820, 360, 14, 300, 0.15) + [circle(cx, 1050, 700)])
    ring = to_skia(se.Path(f"M{cx - 560} 1850 C{cx - 560} 1730 {cx + 560} 1730 {cx + 560} 1850 C{cx + 560} 1970 {cx - 560} 1970 {cx - 560} 1850 Z"))
    stem = to_skia(se.Path(f"M{cx - 330} 1350 C{cx - 260} 1800 {cx - 300} 2300 {cx - 420} 2700 "
                           f"L{cx + 420} 2700 C{cx + 300} 2300 {cx + 260} 1800 {cx + 330} 1350 Z"))
    base = union(puffs(cx, 2780, 900, 170, 14, 230, 0.15) + [circle(cx, 2850, 500)])
    base = skia.Op(base, to_skia(se.Path(f"M0 2980 L{W} 2980 L{W} 4000 L0 4000 Z")), diff)
    cloud = union([cap, ring, stem, base])
    parts.append(f'<path d="{d(cloud)}" fill="{ORANGE}"/>')
    # red under-shading on the cap, stem core and base
    capshade = skia.Op(cap, to_skia(se.Path(f"M0 0 L{W} 0 L{W} 1180 C3200 1100 1300 1100 0 1180 Z")), diff)
    core = to_skia(se.Path(f"M{cx - 140} 1400 C{cx - 110} 1900 {cx - 130} 2350 {cx - 200} 2700 L{cx + 200} 2700 "
                           f"C{cx + 130} 2350 {cx + 110} 1900 {cx + 140} 1400 Z"))
    baseshade = skia.Op(base, to_skia(se.Path(f"M0 0 L{W} 0 L{W} 2850 C3000 2800 1500 2800 0 2850 Z")), diff)
    shade = union([capshade, core, baseshade])
    parts.append(f'<path d="{d(shade)}" fill="{RED}"/>')
    # ring over stem
    parts.append(f'<path d="{d(ring)}" fill="{ORANGE}" stroke="{INK}" stroke-width="{LINE * 0.8:.0f}" stroke-linejoin="round"/>')
    parts.append(f'<path d="{d(cloud)}" fill="none" stroke="{INK}" stroke-width="{LINE}" stroke-linejoin="round"/>')
    # a few puff lines inside the cap
    for x, y, r in ((cx - 420, 930, 170), (cx + 60, 820, 210), (cx + 470, 960, 160), (cx - 120, 1180, 140)):
        parts.append(f'<path d="M{x - r} {y} A{r} {r} 0 0 1 {x + r} {y}" fill="none" stroke="{INK}" stroke-width="26" stroke-linecap="round"/>')

    # wall outlet
    ox, oy, ow, oh = cx + 60, 3300, 760, 1180
    plate = rrect(ox, oy, ox + ow, oy + oh, 70)
    parts.append(f'<path d="{d(plate)}" fill="none" stroke="{INK}" stroke-width="{LINE}" stroke-linejoin="round"/>')
    for sy in (oy + 300, oy + oh - 300):
        face = rrect(ox + 170, sy - 190, ox + ow - 170, sy + 190, 120)
        parts.append(f'<path d="{d(face)}" fill="none" stroke="{INK}" stroke-width="30" stroke-linejoin="round"/>')
        parts.append(f'<rect x="{ox + 270}" y="{sy - 110}" width="44" height="140" rx="12" fill="{INK}"/>')
        parts.append(f'<rect x="{ox + ow - 314}" y="{sy - 110}" width="44" height="140" rx="12" fill="{INK}"/>')
        parts.append(f'<path d="M{ox + ow / 2 - 40} {sy + 120} L{ox + ow / 2 - 40} {sy + 90} A40 40 0 0 1 {ox + ow / 2 + 40} {sy + 90} L{ox + ow / 2 + 40} {sy + 120} Z" fill="{INK}"/>')
    parts.append(f'<circle cx="{ox + ow / 2}" cy="{oy + oh / 2}" r="34" fill="none" stroke="{INK}" stroke-width="22"/>')
    parts.append(f'<path d="M{ox + ow / 2 - 22} {oy + oh / 2} L{ox + ow / 2 + 22} {oy + oh / 2}" stroke="{INK}" stroke-width="14" fill="none"/>')

    # plug headed for the top outlet, side view, prongs pointing right
    py = oy + 300
    tip = ox - 140
    body_x1 = tip - 230
    parts.append(f'<rect x="{body_x1}" y="{py - 115}" width="250" height="44" rx="10" fill="{INK}"/>')
    parts.append(f'<rect x="{body_x1}" y="{py + 5}" width="250" height="44" rx="10" fill="{INK}"/>')
    parts.append(f'<path d="M{body_x1} {py - 190} L{body_x1} {py + 150} C{body_x1 - 120} {py + 150} {body_x1 - 300} {py + 120} {body_x1 - 380} {py + 60} '
                 f'L{body_x1 - 380} {py - 100} C{body_x1 - 300} {py - 160} {body_x1 - 120} {py - 190} {body_x1} {py - 190} Z" '
                 f'fill="{RED}" stroke="{INK}" stroke-width="{LINE}" stroke-linejoin="round"/>')
    for gx in (body_x1 - 110, body_x1 - 200):
        parts.append(f'<path d="M{gx} {py - 120} L{gx} {py + 90}" stroke="{INK}" stroke-width="22" stroke-linecap="round" fill="none"/>')
    cord = (f"M{body_x1 - 380} {py - 20} C{body_x1 - 560} {py - 20} {body_x1 - 600} {py + 400} {body_x1 - 1000} {py + 480} "
            f"C{body_x1 - 1400} {py + 540} {body_x1 - 1300} {py + 900} {body_x1 - 1000} {py + 900} "
            f"C{body_x1 - 700} {py + 900} {body_x1 - 900} {py + 1250} {body_x1 - 1250} {py + 1250}")
    parts.append(f'<path d="{cord}" fill="none" stroke="{INK}" stroke-width="90" stroke-linecap="round" stroke-linejoin="round"/>')
    parts.append(f'<path d="{cord}" fill="none" stroke="{RED}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>')
    # motion lines behind the plug
    for dy in (-200, -110):
        parts.append(f'<path d="M{body_x1 - 760} {py + dy} L{body_x1 - 470} {py + dy}" stroke="{INK}" stroke-width="30" stroke-linecap="round" fill="none"/>')

    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<title>Plug Nuke, front</title><g transform="translate(0 150)">' + "\n".join(parts) + "</g></svg>")
    open(os.path.join(OUT, "front.svg"), "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(OUT, "front.png"), output_width=W, output_height=H, dpi=300)


if __name__ == "__main__":
    build()
