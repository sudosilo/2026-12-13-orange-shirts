#!/usr/bin/env python3
"""That's a good joke. It's also available on my website as a t-shirt.
Front only, two inks: dark navy and orange. Type only, with a web address line."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import cairosvg
import textpath as tp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "tshirt-on-my-website")
W, H = 4500, 5400
INK, ORANGE = "#1d2733", "#e8772e"
F = "Inter-Black"
MAXW = 3900


def block(rows, y, color, cap, gap=1.15, font=F, tracking=-0.01):
    size = min(cap, min(MAXW / tp.width(r, 1000, font, tracking) * 1000 for r in rows))
    out = []
    for i, r in enumerate(rows):
        base = y + size * 0.727 + i * size * gap
        out.append(f'<path d="{tp.path(r, size, W / 2, base, font, "middle", tracking)}" fill="{color}"/>')
    return out, y + size * 0.727 + (len(rows) - 1) * size * gap


def build():
    os.makedirs(OUT, exist_ok=True)
    parts = []
    p, y = block(["THAT'S A", "GOOD JOKE."], 500, ORANGE, 760)
    parts += p
    y += 380
    p, y = block(["IT'S ALSO AVAILABLE", "ON MY WEBSITE", "AS A T-SHIRT."], y, INK, 420)
    parts += p
    y += 360
    url = "MYWEBSITE.COM/THAT-JOKE"
    s = 2900 / tp.width(url, 1000, "Inter-Bold", 0.02) * 1000
    pad_x, pad_y = 200, 130
    bw = tp.width(url, s, "Inter-Bold", 0.02) + pad_x * 2
    bh = s + pad_y * 2
    parts.append(f'<rect x="{W / 2 - bw / 2}" y="{y}" width="{bw}" height="{bh}" rx="{bh / 2}" fill="none" stroke="{ORANGE}" stroke-width="40"/>')
    parts.append(f'<path d="{tp.path(url, s, W / 2, y + pad_y + s * 0.86, "Inter-Bold", "middle", 0.02)}" fill="{INK}"/>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<title>That is a good joke, front</title>' + "\n".join(parts) + "</svg>")
    open(os.path.join(OUT, "front.svg"), "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(OUT, "front.png"), output_width=W, output_height=H, dpi=300)


if __name__ == "__main__":
    build()
