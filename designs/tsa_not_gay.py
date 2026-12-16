#!/usr/bin/env python3
"""It's not gay if it's TSA. Front only, two inks: glove blue and dark navy.
Video game style: a pixel art gloved hand with a pixel cuff."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import cairosvg
import textpath as tp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "tsa-not-gay")
W, H = 4500, 5400
BLUE, INK = "#3b82c4", "#1d2733"

GLOVE = [
    "......##.##.......",
    "...##.##.##.##....",
    "...##.##.##.##....",
    "...##.##.##.##....",
    "...##.##.##.##....",
    "...##.##.##.##....",
    "...###########....",
    "...###########..##",
    "...###########.###",
    "...##############.",
    "...#############..",
    "...############...",
    "....##########....",
    "....##########....",
    "....##########....",
]
CUFF = [
    "...############...",
    "...############...",
]

def pixels(grid, x0, y0, px, color):
    rects = []
    for r, row in enumerate(grid):
        c = 0
        while c < len(row):
            if row[c] == "#":
                s = c
                while c < len(row) and row[c] == "#":
                    c += 1
                rects.append(f'<rect x="{x0 + s * px}" y="{y0 + r * px}" width="{(c - s) * px}" height="{px}" fill="{color}"/>')
            else:
                c += 1
    return "\n".join(rects)


def fit(text, target, font="Inter-Black", tracking=-0.01):
    return target / tp.width(text, 1000, font, tracking) * 1000


def build():
    os.makedirs(OUT, exist_ok=True)
    parts = []
    ts = fit("IT'S NOT GAY", 3900)
    parts.append(f'<path d="{tp.path("IT\'S NOT GAY", ts, W / 2, 360 + ts * 0.727, "Inter-Black", tracking=-0.01)}" fill="{INK}"/>')
    px = 120
    gw = len(GLOVE[0]) * px
    gx, gy = W / 2 - gw / 2 + px, 1500
    parts.append(pixels(GLOVE, gx, gy, px, BLUE))
    parts.append(pixels(CUFF, gx, gy + (len(GLOVE) + 0.5) * px, px, INK))
    a, b = "IF IT'S ", "TSA."
    size = fit(a + b, 3900)
    base = 4250 + size * 0.727
    wa, wb = tp.width(a, size, "Inter-Black", -0.01), tp.width(b, size, "Inter-Black", -0.01)
    sx = W / 2 - (wa + wb) / 2
    parts.append(f'<path d="{tp.path(a, size, sx, base, "Inter-Black", "start", -0.01)}" fill="{INK}"/>')
    parts.append(f'<path d="{tp.path(b, size, sx + wa, base, "Inter-Black", "start", -0.01)}" fill="{BLUE}"/>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<title>It is not gay if it is TSA, front</title>' + "\n".join(parts) + "</svg>")
    open(os.path.join(OUT, "front.svg"), "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(OUT, "front.png"), output_width=W, output_height=H, dpi=300)


if __name__ == "__main__":
    build()
