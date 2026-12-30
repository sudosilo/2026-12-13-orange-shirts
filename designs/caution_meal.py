#!/usr/bin/env python3
"""Caution Meal. Front and back, two inks: dark ink and caution yellow.
Styled like a food warning label.
Front: a caution label, yellow header band with a warning triangle and CAUTION, then THIS MEAL MAY CAUSE DEATH.
Back: a warning label with a row of triangles on the header and one row per risk:
risk of choking, risk of diabetes, and risk of, I don't know, the gout."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import cairosvg
import textpath as tp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "caution-meal")
W, H = 4500, 5400
INK, YELLOW = "#1d2733", "#f2c230"
SW = 70  # label border weight
X0, X1 = 450, 4050  # label left and right edges


def text(t, size, x, baseline, font="Inter-Black", anchor="middle", color=INK):
    return f'<path d="{tp.path(t, size, x, baseline, font, anchor)}" fill="{color}"/>'


def triangle(cx, cy, s):
    """Warning triangle, dark fill with a caution yellow exclamation mark. s is the side length."""
    h = s * 0.866
    top, left, right = (cx, cy - h * 0.6), (cx - s / 2, cy + h * 0.4), (cx + s / 2, cy + h * 0.4)
    d = f"M{top[0]:.0f} {top[1]:.0f} L{right[0]:.0f} {right[1]:.0f} L{left[0]:.0f} {left[1]:.0f} Z"
    out = [f'<path d="{d}" fill="{INK}" stroke="{INK}" stroke-width="{s * 0.09:.0f}" stroke-linejoin="round"/>']
    bw = s * 0.11
    out.append(f'<rect x="{cx - bw / 2:.0f}" y="{cy - h * 0.3:.0f}" width="{bw:.0f}" height="{h * 0.42:.0f}" rx="{bw / 2:.0f}" fill="{YELLOW}"/>')
    out.append(f'<circle cx="{cx:.0f}" cy="{cy + h * 0.25:.0f}" r="{bw * 0.62:.0f}" fill="{YELLOW}"/>')
    return out


def label_box(y0, y1, band):
    """Rounded label outline with a yellow header band from y0 to band."""
    r = 120
    out = [
        f'<path d="M{X0} {band} L{X0} {y0 + r} Q{X0} {y0} {X0 + r} {y0} L{X1 - r} {y0} Q{X1} {y0} {X1} {y0 + r} L{X1} {band} Z" fill="{YELLOW}"/>',
        f'<rect x="{X0}" y="{y0}" width="{X1 - X0}" height="{y1 - y0}" rx="{r}" fill="none" stroke="{INK}" stroke-width="{SW}"/>',
        f'<rect x="{X0}" y="{band - SW / 2:.0f}" width="{X1 - X0}" height="{SW}" fill="{INK}"/>',
    ]
    return out


def save(side, title, parts):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<title>{title}</title>' + "".join(parts) + "</svg>")
    open(os.path.join(OUT, side + ".svg"), "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(OUT, side + ".png"), output_width=W, output_height=H, dpi=300)


def front():
    y0, band, y1 = 800, 1700, 3250
    p = label_box(y0, y1, band)
    tri = 620
    cap = 520
    group = tri + 160 + tp.width("CAUTION", cap)
    gx = (X0 + X1) / 2 - group / 2
    p += triangle(gx + tri / 2, (y0 + band) / 2 + 20, tri)
    p.append(text("CAUTION", cap, gx + tri + 160, (y0 + band) / 2 + cap * 0.36, anchor="start"))
    p.append(text("THIS MEAL MAY", 340, W / 2, 2340))
    p.append(text("CAUSE DEATH.", 340, W / 2, 2840))
    save("front", "Caution meal, front", p)


def back():
    y0, band = 800, 1450
    rows = [
        [("RISK OF CHOKING.", 270, "Inter-Black")],
        [("RISK OF DIABETES.", 270, "Inter-Black")],
        [("RISK OF,", 270, "Inter-Black"), ("I DON'T KNOW,", 190, "Inter-BoldItalic"), ("THE GOUT.", 270, "Inter-Black")],
    ]
    row_h = [620, 620, 1180]
    y1 = band + sum(row_h)
    p = label_box(y0, y1, band)
    for cx in (X0 + 900, (X0 + X1) / 2, X1 - 900):
        p += triangle(cx, (y0 + band) / 2 + 15, 430)
    tx = X0 + 700
    y = band
    for i, (lines, h) in enumerate(zip(rows, row_h)):
        if i:
            p.append(f'<rect x="{X0}" y="{y - 17:.0f}" width="{X1 - X0}" height="34" fill="{INK}"/>')
        p += triangle(X0 + 330, y + h / 2 + 10, 340)
        total = sum(s * 1.25 for _, s, _ in lines)
        base = y + h / 2 - total / 2
        for t, s, f in lines:
            base += s * 1.25
            p.append(text(t, s, tx, base - s * 0.28, font=f, anchor="start"))
        y += h
    save("back", "Caution meal, back", p)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    front()
    back()
