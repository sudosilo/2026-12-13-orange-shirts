#!/usr/bin/env python3
"""What do you think of that?
Front only, two inks: dark navy and orange. Type only."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import cairosvg
import textpath as tp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "what-do-you-think")
W, H = 4500, 5400
INK, ORANGE = "#1d2733", "#e8772e"
F = "Inter-Black"
MAXW = 3900


def build():
    os.makedirs(OUT, exist_ok=True)
    rows = [("WHAT DO", INK), ("YOU THINK", INK), ("OF THAT?", ORANGE)]
    tr = -0.01
    size = min(MAXW / tp.width(r, 1000, F, tr) * 1000 for r, _ in rows)
    gap = 1.12
    y = 600
    parts = []
    for i, (r, c) in enumerate(rows):
        base = y + size * 0.727 + i * size * gap
        parts.append(f'<path d="{tp.path(r, size, W / 2, base, F, "middle", tr)}" fill="{c}"/>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<title>What do you think of that, front</title>' + "\n".join(parts) + "</svg>")
    open(os.path.join(OUT, "front.svg"), "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(OUT, "front.png"), output_width=W, output_height=H, dpi=300)


if __name__ == "__main__":
    build()
