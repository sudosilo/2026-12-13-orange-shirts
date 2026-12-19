#!/usr/bin/env python3
"""The t-shirt is available on my website. Front only, two inks: dark navy and orange.
A questions and answers category chip over two chat bubbles: the question asks if you
have said that before, the answer is the retort."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import cairosvg
import textpath as tp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "tshirt-on-my-website")
W, H = 4500, 5400
INK, ORANGE = "#1d2733", "#e8772e"
F = "Inter-Black"


def fit(text, target, font=F, tracking=-0.01):
    return target / tp.width(text, 1000, font, tracking) * 1000


def lines(rows, size, x, top, anchor, color, gap=1.18, font=F):
    out = []
    for i, r in enumerate(rows):
        base = top + size * 0.727 + i * size * gap
        out.append(f'<path d="{tp.path(r, size, x, base, font, anchor, -0.01)}" fill="{color}"/>')
    return out


def bubble(x, y, w, h, r, tail):
    """Rounded rectangle with a speech tail off the bottom edge. tail is left or right."""
    b = y + h
    if tail == "right":
        bottom = f"L {x + w - r - 40} {b} L {x + w + 60} {b + 240} L {x + w - r - 300} {b} "
    else:
        bottom = f"L {x + r + 300} {b} L {x - 60} {b + 240} L {x + r + 40} {b} "
    return (f"M {x + r} {y} L {x + w - r} {y} Q {x + w} {y} {x + w} {y + r} "
            f"L {x + w} {b - r} Q {x + w} {b} {x + w - r} {b} " + bottom +
            f"L {x + r} {b} Q {x} {b} {x} {b - r} L {x} {y + r} Q {x} {y} {x + r} {y} Z")


def build():
    os.makedirs(OUT, exist_ok=True)
    parts = []

    chip = "QUESTIONS AND ANSWERS"
    cs = 150
    cw = tp.width(chip, cs, F, 0.06) + 260
    parts.append(f'<rect x="{W / 2 - cw / 2}" y="550" width="{cw}" height="300" rx="150" fill="none" stroke="{INK}" stroke-width="40"/>')
    parts += lines([chip], cs, W / 2, 700 - cs * 0.727 / 2, "middle", INK)

    q = ["HAVE YOU SAID", "THAT BEFORE?"]
    qs = 230
    qw = max(tp.width(s, qs, F, -0.01) for s in q) + 360
    qh = qs * 1.18 * len(q) + 300
    qx, qy = W - 350 - qw, 1250
    parts.append(f'<path d="{bubble(qx, qy, qw, qh, 160, "right")}" fill="none" stroke="{INK}" stroke-width="46" stroke-linejoin="round"/>')
    parts += lines(["Q"], 300, qx - 220, qy + 40, "middle", ORANGE)
    parts += lines(q, qs, qx + qw / 2, qy + 150 - qs * 0.06, "middle", INK)

    a = ["THE T-SHIRT", "IS AVAILABLE", "ON MY WEBSITE."]
    aw = 3500
    a_s = min(fit(s, aw - 400) for s in a)
    ah = a_s * 1.18 * len(a) + 340
    ax, ay = 350, qy + qh + 700
    parts.append(f'<path d="{bubble(ax, ay, aw, ah, 200, "left")}" fill="{ORANGE}"/>')
    parts += lines(["A"], 300, ax + aw + 230, ay + 40, "middle", ORANGE)
    parts += lines(a, a_s, ax + aw / 2, ay + 170 - a_s * 0.06, "middle", INK)

    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<title>The t-shirt is available on my website, front</title>' + "\n".join(parts) + "</svg>")
    open(os.path.join(OUT, "front.svg"), "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(OUT, "front.png"), output_width=W, output_height=H, dpi=300)


if __name__ == "__main__":
    build()
