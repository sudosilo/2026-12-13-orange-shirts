#!/usr/bin/env python3
"""The 1990s called they want their statistics back.
Front only, two inks: dark navy and blue. Type only."""
# BLUE PHONE EDIT
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import cairosvg
import textpath as tp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "statistics-back")
W, H = 4500, 5400
INK, BLUE = "#1d2733", "#1f5fbf"
F = "Inter-Black"
MAXW = 3900


def build():
    os.makedirs(OUT, exist_ok=True)
    rows = [("THE 1990s", BLUE), ("CALLED", BLUE), ("THEY WANT", INK), ("THEIR", INK), ("STATISTICS", INK), ("BACK", INK)]
    tr = -0.01
    size = min(MAXW / tp.width(r, 1000, F, tr) * 1000 for r, _ in rows)
    gap = 1.0
    y = 500
    parts = []
    for i, (r, c) in enumerate(rows):
        base = y + size * 0.727 + i * size * gap
        parts.append(f'<path d="{tp.path(r, size, W / 2, base, F, "middle", tr)}" fill="{c}"/>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<title>The 1990s called they want their statistics back, front</title>' + "\n".join(parts) + "</svg>")
    open(os.path.join(OUT, "front.svg"), "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(OUT, "front.png"), output_width=W, output_height=H, dpi=300)


if __name__ == "__main__":
    build()
