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


def build():
    os.makedirs(OUT, exist_ok=True)
    parts = []
    parts.append(f'<path d="{tp.path("I PUT KETCHUP", 430, W / 2, 720, "Inter-Black", tracking=-0.01)}" fill="{INK}"/>')
    # lower bottle standing, tip at (lx, ly)
    lbase = 4230
    lx, ly = 1830, lbase - BLEN
    parts.append(place(lx, ly))
    # upper bottle lying almost flat, nozzle aimed down and left at the lower tip
    ux, uy, ua, us = lx + 300, ly - 330, 250, 0.82
    parts.append(place(ux, uy, ua, us))
    # stream from upper nozzle down onto the lower nozzle
    stream = f"M{ux - 30} {uy + 20} C{ux - 90} {uy + 90} {lx + 90} {ly - 160} {lx + 10} {ly - 40}"
    parts.append(f'<path d="{stream}" fill="none" stroke="{INK}" stroke-width="{120 + LINE * 2}" stroke-linecap="round"/>')
    parts.append(f'<path d="{stream}" fill="none" stroke="{RED}" stroke-width="120" stroke-linecap="round"/>')
    # ketchup piled on the lower nozzle, dripping onto the cap
    t = ly - 70
    blob = (f"M{lx - 230} {t + 230} C{lx - 260} {t + 90} {lx - 130} {t - 30} {lx} {t - 30} "
            f"C{lx + 140} {t - 30} {lx + 250} {t + 80} {lx + 235} {t + 220} "
            f"C{lx + 228} {t + 290} {lx + 205} {t + 320} {lx + 200} {t + 400} "
            f"C{lx + 196} {t + 470} {lx + 120} {t + 470} {lx + 120} {t + 400} "
            f"C{lx + 120} {t + 330} {lx + 60} {t + 300} {lx - 10} {t + 300} "
            f"C{lx - 80} {t + 300} {lx - 110} {t + 360} {lx - 140} {t + 450} "
            f"C{lx - 170} {t + 530} {lx - 250} {t + 500} {lx - 240} {t + 420} "
            f"C{lx - 235} {t + 350} {lx - 222} {t + 300} {lx - 230} {t + 230} Z")
    parts.append(f'<path d="{blob}" fill="{RED}" stroke="{INK}" stroke-width="{LINE}" stroke-linejoin="round"/>')
    # squeeze marks around the upper bottle
    for x, y, l in ((3820, 1540, 170), (3870, 1740, 140)):
        parts.append(f'<path d="M{x} {y} l{l} 0" fill="none" stroke="{INK}" stroke-width="46" stroke-linecap="round"/>')
    a, b = "ON MY ", "KETCHUP."
    size, base = 430, 4880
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
