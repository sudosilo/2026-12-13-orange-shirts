#!/usr/bin/env python3
"""Making apps that make apps making apps for making apps or something like that.
Front only, two inks: dark navy and orange. Type only, each row narrower than the one above."""
# ORANGE PHONE EDIT
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import cairosvg
import textpath as tp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "apps-making-apps")
W, H = 4500, 5400
INK, ORANGE = "#1d2733", "#e8772e"
F = "Inter-Black"
TR = -0.01
CAP = 0.727
ROWS = [("MAKING APPS", 3900, INK), ("THAT MAKE APPS", 3250, INK), ("MAKING APPS", 2000, INK),
        ("FOR MAKING APPS", 1750, INK), ("OR SOMETHING LIKE THAT", 3900, ORANGE)]


def build():
    os.makedirs(OUT, exist_ok=True)
    top, parts = 600, []
    for i, (text, width, color) in enumerate(ROWS):
        size = width / tp.width(text, 1000, F, TR) * 1000
        if i == len(ROWS) - 1:
            top += 90
        base = top + size * CAP
        parts.append(f'<path d="{tp.path(text, size, W / 2, base, F, "middle", TR)}" fill="{color}"/>')
        top = base + 120
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<title>Making apps that make apps, front</title>' + "\n".join(parts) + "</svg>")
    open(os.path.join(OUT, "front.svg"), "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(OUT, "front.png"), output_width=W, output_height=H, dpi=300)


if __name__ == "__main__":
    build()
