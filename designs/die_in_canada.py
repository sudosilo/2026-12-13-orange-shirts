#!/usr/bin/env python3
"""If you die in Canada you die in real life. Front only, two inks: maple red and dark navy.
Video game style: a pixel maple leaf and a pixel health bar with the last heart empty."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import cairosvg
import textpath as tp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "die-in-canada")
W, H = 4500, 5400
RED, INK = "#d52b1e", "#1d2733"

LEAF = [
    "........#........",
    ".......###.......",
    ".......###.......",
    "...#...###...#...",
    "...##.#####.##...",
    "...###########...",
    "#..###########..#",
    "##.###########.##",
    ".###############.",
    "..#############..",
    "...###########...",
    "....#########....",
    "...###########...",
    ".....##.#.##.....",
    "........#........",
    "........#........",
]

HEART = [
    ".##.##.",
    "#######",
    "#######",
    ".#####.",
    "..###..",
    "...#...",
]
HEART_EMPTY = [
    ".##.##.",
    "#..#..#",
    "#.....#",
    ".#...#.",
    "..#.#..",
    "...#...",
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
    parts.append(f'<path d="{tp.path("IF YOU DIE IN", 380, W / 2, 640, "Inter-Black", tracking=0.02)}" fill="{INK}"/>')
    cs = fit("CANADA", 3900)
    parts.append(f'<path d="{tp.path("CANADA", cs, W / 2, 640 + 140 + cs * 0.727, "Inter-Black", tracking=-0.01)}" fill="{RED}"/>')
    px = 100
    lw = len(LEAF[0]) * px
    leaf_top = 1680
    parts.append(pixels(LEAF, W / 2 - lw / 2, leaf_top, px, RED))
    hp, gap = 46, 90
    hw = len(HEART[0]) * hp
    total = 3 * hw + 2 * gap
    hx = W / 2 - total / 2
    hy = leaf_top + len(LEAF) * px + 200
    for i in range(3):
        grid, col = (HEART, RED) if i < 2 else (HEART_EMPTY, INK)
        parts.append(pixels(grid, hx + i * (hw + gap), hy, hp, col))
    parts.append(f'<path d="{tp.path("YOU DIE IN", 380, W / 2, 4380, "Inter-Black", tracking=0.02)}" fill="{INK}"/>')
    rs = fit("REAL LIFE.", 3900)
    parts.append(f'<path d="{tp.path("REAL LIFE.", rs, W / 2, 4380 + 120 + rs * 0.727, "Inter-Black", tracking=-0.01)}" fill="{INK}"/>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<title>If you die in Canada you die in real life, front</title>' + "\n".join(parts) + "</svg>")
    open(os.path.join(OUT, "front.svg"), "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(OUT, "front.png"), output_width=W, output_height=H, dpi=300)


if __name__ == "__main__":
    build()
