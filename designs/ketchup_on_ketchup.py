#!/usr/bin/env python3
"""I put ketchup on my ketchup. Front only, two inks: ketchup red and dark navy."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import cairosvg
import textpath as tp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "ketchup-on-ketchup")
W, H = 4500, 5400
RED, INK = "#c8202a", "#1d2733"
LINE = 56


BH, SH, CAPH, NOZ = 1250, 240, 230, 330
BLEN = BH + SH + CAPH - 20 + NOZ   # base to nozzle tip


def bottle(label=True):
    """Squeeze bottle drawn with its nozzle tip at 0,0 pointing up."""
    cx, base = 0, BLEN
    bw, r = 860, 150
    top = base - BH
    nw = 380
    neck_top = top - SH
    x0, x1 = cx - bw / 2, cx + bw / 2
    body = (f"M{x0 + r} {base} L{x1 - r} {base} Q{x1} {base} {x1} {base - r} "
            f"L{x1} {top} C{x1} {top - SH * 0.7} {cx + nw / 2} {top - SH * 0.45} {cx + nw / 2} {neck_top} "
            f"L{cx - nw / 2} {neck_top} C{cx - nw / 2} {top - SH * 0.45} {x0} {top - SH * 0.7} {x0} {top} "
            f"L{x0} {base - r} Q{x0} {base} {x0 + r} {base} Z")
    capw = 430
    cap_y = neck_top - CAPH + 20
    nozzle = (f"M{cx - 95} {cap_y} L{cx - 38} {cap_y - NOZ + 30} Q{cx} {cap_y - NOZ} {cx + 38} {cap_y - NOZ + 30} "
              f"L{cx + 95} {cap_y} Z")
    out = [
        f'<path d="{body}" fill="{RED}" stroke="{INK}" stroke-width="{LINE}" stroke-linejoin="round"/>',
        f'<rect x="{cx - capw / 2}" y="{cap_y}" width="{capw}" height="{CAPH}" rx="40" fill="{INK}"/>',
        f'<path d="{nozzle}" fill="{INK}"/>',
        f'<path d="M{x0 + 130} {top + 120} L{x0 + 130} {base - 240}" fill="none" stroke="{INK}" '
        f'stroke-width="38" stroke-linecap="round"/>',
    ]
    if label:
        lw, lh = 600, 380
        ly = top + BH * 0.40
        out.append(f'<rect x="{cx - lw / 2 + 30}" y="{ly}" width="{lw}" height="{lh}" rx="60" fill="none" '
                   f'stroke="{INK}" stroke-width="44"/>')
        out.append(f'<path d="{tp.path("KETCHUP", 112, cx + 30, ly + lh / 2 + 41, "Inter-Black")}" fill="{INK}"/>')
    return "\n".join(out)


def place(tipx, tipy, angle=0, scale=1.0, label=True):
    return f'<g transform="translate({tipx} {tipy}) rotate({angle}) scale({scale})">{bottle(label)}</g>'


def squiggle(x0, x1, y, amp, waves, phase=0.0, n=120):
    """Smooth sine squiggle as cubic path data (Catmull-Rom through samples)."""
    import math
    pts = []
    for i in range(n + 1):
        t = i / n
        x = x0 + (x1 - x0) * t
        yy = y + amp * math.sin(phase + t * waves * 2 * math.pi) * (0.85 + 0.15 * math.sin(t * 7.3))
        pts.append((x, yy))
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for i in range(len(pts) - 1):
        p0 = pts[max(i - 1, 0)]; p1 = pts[i]; p2 = pts[i + 1]; p3 = pts[min(i + 2, len(pts) - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}"
    return d, pts[-1]


def ketchup_line(d, width=200):
    return (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{width + LINE * 2}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{RED}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>')


def build():
    os.makedirs(OUT, exist_ok=True)
    parts = []
    parts.append(f'<path d="{tp.path("I PUT KETCHUP", 430, W / 2, 720, "Inter-Black", tracking=-0.01)}" fill="{INK}"/>')
    # first squiggle, already down
    d1, _ = squiggle(520, 3980, 3330, 300, 3.0, phase=0.4)
    parts.append(ketchup_line(d1))
    # second squiggle going on top of it, still coming out of the bottle
    d2, end = squiggle(700, 3380, 2950, 330, 2.5, phase=2.6)
    parts.append(ketchup_line(d2))
    # bottle squeezing, nozzle tip just past the end of the second squiggle
    tipx, tipy = end[0] + 120, end[1] - 230
    parts.append(f'<path d="M{end[0]:.0f} {end[1]:.0f} Q{end[0] + 70:.0f} {end[1] - 90:.0f} {tipx - 10:.0f} {tipy + 40:.0f}" fill="none" '
                 f'stroke="{INK}" stroke-width="{130 + LINE * 2}" stroke-linecap="round"/>')
    parts.append(f'<path d="M{end[0]:.0f} {end[1]:.0f} Q{end[0] + 70:.0f} {end[1] - 90:.0f} {tipx - 10:.0f} {tipy + 40:.0f}" fill="none" '
                 f'stroke="{RED}" stroke-width="130" stroke-linecap="round"/>')
    parts.append(place(tipx, tipy, 200, 0.78))
    a, b = "ON MY ", "KETCHUP."
    size, base = 430, 4560
    wa, wb = tp.width(a, size, "Inter-Black", -0.01), tp.width(b, size, "Inter-Black", -0.01)
    sx = W / 2 - (wa + wb) / 2
    parts.append(f'<path d="{tp.path(a, size, sx, base, "Inter-Black", "start", -0.01)}" fill="{INK}"/>')
    parts.append(f'<path d="{tp.path(b, size, sx + wa, base, "Inter-Black", "start", -0.01)}" fill="{RED}"/>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<title>I put ketchup on my ketchup, front</title>' + "\n".join(parts) + "</svg>")
    open(os.path.join(OUT, "front.svg"), "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(OUT, "front.png"), output_width=W, output_height=H, dpi=300)


if __name__ == "__main__":
    build()
