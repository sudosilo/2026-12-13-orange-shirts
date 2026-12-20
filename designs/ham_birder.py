#!/usr/bin/env python3
"""Ham Birder. A hamburger, but the patty is a whole chicken sitting in the bun. HAM BIRDER underneath.
Front only, three inks."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import cairosvg
import skia
import svgelements as se
import textpath as tp
from screenprint import svg_d, union, to_skia

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "ham-birder")
W, H = 4500, 5400
INK, BUN, RED = "#1d2733", "#c98a3e", "#c8202a"
LINE = 46


def sk(d):
    return to_skia(se.Path(d))


def stroked(path, width):
    paint = skia.Paint(Style=skia.Paint.kStroke_Style, StrokeWidth=width,
                       StrokeJoin=skia.Paint.kRound_Join, StrokeCap=skia.Paint.kRound_Cap)
    out = skia.Path(); paint.getFillPath(path, out); return out


def oval(cx, cy, rx, ry):
    k = 0.5523
    p = skia.Path(); p.moveTo(cx + rx, cy)
    p.cubicTo(cx + rx, cy + ry * k, cx + rx * k, cy + ry, cx, cy + ry)
    p.cubicTo(cx - rx * k, cy + ry, cx - rx, cy + ry * k, cx - rx, cy)
    p.cubicTo(cx - rx, cy - ry * k, cx - rx * k, cy - ry, cx, cy - ry)
    p.cubicTo(cx + rx * k, cy - ry, cx + rx, cy - ry * k, cx + rx, cy)
    p.close(); return p


def build():
    os.makedirs(OUT, exist_ok=True)
    parts = []
    diff = skia.PathOp.kDifference_PathOp

    # chicken silhouette: body, neck, head
    body = sk("M1150 2700 C1150 2440 1650 2330 2250 2330 C2800 2330 3200 2400 3330 2560 "
              "C3420 2680 3330 2900 2900 2980 C2500 3050 1900 3050 1500 2980 C1260 2930 1150 2830 1150 2700 Z")
    neck = sk("M3020 2560 C3080 2420 3170 2300 3250 2200 L3560 2290 C3480 2420 3420 2560 3360 2700 Z")
    head = oval(3430, 2150, 210, 200)
    chick = union([body, neck, head])

    # tail feathers behind the body
    tail = union([sk("M1350 2620 C1150 2500 980 2300 900 2080 C1100 2160 1300 2350 1450 2540 Z"),
                  sk("M1300 2680 C1050 2620 850 2480 730 2300 C960 2330 1180 2450 1350 2600 Z"),
                  sk("M1280 2760 C1030 2760 820 2680 680 2560 C900 2540 1120 2600 1300 2700 Z")])
    tail_out = stroked(tail, LINE)
    parts.append(f'<path d="{svg_d(skia.Op(tail, chick, diff))}" fill="{RED}"/>')
    parts.append(f'<path d="{svg_d(skia.Op(tail_out, chick, diff))}" fill="{INK}"/>')

    # comb and wattle behind the head outline
    comb = union([oval(3330, 1960, 70, 80), oval(3430, 1930, 75, 90), oval(3530, 1965, 70, 80)])
    parts.append(f'<path d="{svg_d(skia.Op(comb, head, diff))}" fill="{RED}" stroke="{INK}" stroke-width="{LINE * 0.7:.0f}" stroke-linejoin="round"/>')
    parts.append(f'<path d="M3560 2260 C3640 2300 3650 2420 3580 2440 C3520 2420 3510 2320 3540 2270 Z" fill="{RED}" stroke="{INK}" stroke-width="{LINE * 0.7:.0f}" stroke-linejoin="round"/>')

    # chicken outline (shirt shows through), wing, eye, beak
    parts.append(f'<path d="{svg_d(chick)}" fill="none" stroke="{INK}" stroke-width="{LINE}" stroke-linejoin="round"/>')
    parts.append(f'<path d="M1900 2560 C2150 2470 2550 2480 2750 2620 C2600 2650 2500 2760 2350 2780 '
                 f'C2250 2700 2050 2640 1900 2560 Z" fill="none" stroke="{INK}" stroke-width="{LINE * 0.8:.0f}" stroke-linejoin="round"/>')
    parts.append(f'<path d="M2300 2700 C2400 2690 2500 2700 2580 2680 M2420 2750 C2500 2740 2560 2730 2620 2710" stroke="{INK}" stroke-width="26" stroke-linecap="round" fill="none"/>')
    parts.append(f'<circle cx="3490" cy="2110" r="34" fill="{INK}"/>')
    parts.append(f'<path d="M3620 2140 L3800 2200 L3615 2250 Z" fill="{BUN}" stroke="{INK}" stroke-width="{LINE * 0.7:.0f}" stroke-linejoin="round"/>')

    # tomato slice and bottom bun
    parts.append(f'<path d="M1000 2960 C1500 2920 3000 2920 3500 2960 C3560 2970 3560 3080 3500 3090 '
                 f'C3000 3120 1500 3120 1000 3090 C940 3080 940 2970 1000 2960 Z" fill="{RED}" stroke="{INK}" stroke-width="{LINE}" stroke-linejoin="round"/>')
    parts.append(f'<path d="M950 3110 L3550 3110 C3600 3110 3610 3160 3600 3200 C3560 3360 3400 3420 3200 3420 '
                 f'L1300 3420 C1100 3420 940 3360 900 3200 C890 3160 900 3110 950 3110 Z" fill="{BUN}" stroke="{INK}" stroke-width="{LINE}" stroke-linejoin="round"/>')

    # top bun with sesame seeds cut out
    top = sk("M1000 2320 C960 1950 1500 1680 2150 1680 C2800 1680 3250 1910 3200 2320 "
             "C3190 2380 3150 2410 3080 2410 L1120 2410 C1050 2410 1010 2380 1000 2320 Z")
    seeds = []
    for x, y, a in ((1500, 2100, -25), (1800, 1990, -12), (2150, 1950, 0), (2500, 1990, 12), (2850, 2100, 25),
                    (1650, 2300, -10), (2000, 2210, -5), (2350, 2220, 5), (2700, 2300, 10)):
        s = oval(0, 0, 55, 28)
        m = skia.Matrix(); m.setTranslate(x, y - 150); m.preRotate(a)
        s.transform(m); seeds.append(s)
    parts.append(f'<path d="{svg_d(skia.Op(top, union(seeds), diff))}" fill="{BUN}" fill-rule="evenodd"/>')
    parts.append(f'<path d="{svg_d(stroked(top, LINE))}" fill="{INK}" fill-rule="nonzero"/>')

    # type
    size = 700
    a, b = "HAM ", "BIRDER"
    wa, wb = tp.width(a, size, "Inter-Black", -0.02), tp.width(b, size, "Inter-Black", -0.02)
    if wa + wb > 3900:
        size *= 3900 / (wa + wb)
        wa, wb = tp.width(a, size, "Inter-Black", -0.02), tp.width(b, size, "Inter-Black", -0.02)
    sx, base = W / 2 - (wa + wb) / 2, 4350
    parts.append(f'<path d="{tp.path(a, size, sx, base, "Inter-Black", "start", -0.02)}" fill="{RED}"/>')
    parts.append(f'<path d="{tp.path(b, size, sx + wa, base, "Inter-Black", "start", -0.02)}" fill="{INK}"/>')

    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<title>Ham Birder, front</title><g transform="translate(0 -150)">' + "\n".join(parts) + "</g></svg>")
    open(os.path.join(OUT, "front.svg"), "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(OUT, "front.png"), output_width=W, output_height=H, dpi=300)


if __name__ == "__main__":
    build()
