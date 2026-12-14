#!/usr/bin/env python3
"""Urban Camelflage. A camel dressed hip: beanie, round shades, plaid flannel, sneakers. Front only, three inks."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import cairosvg
import skia
import svgelements as se
import textpath as tp
from screenprint import to_skia, svg_d, union

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "urban-camel")
W, H = 4500, 5400
INK, TAN, RED = "#1d2733", "#c98a3e", "#c8202a"
LINE = 48


def sk(d):
    return to_skia(se.Path(d))


def rect(x0, y0, x1, y1):
    p = skia.Path(); p.addRect(skia.Rect(x0, y0, x1, y1)); return p


def op(a, b, kind):
    return skia.Op(a, b, kind)


BODY = ("M1400 3150 C1250 3080 1230 2800 1300 2620 C1380 2420 1560 2330 1700 2250 "
        "C1820 2180 1900 1700 2170 1680 C2430 1660 2480 2080 2620 2180 "
        "C2760 2280 2930 2230 3020 2110 C3120 1960 3120 1700 3180 1520 "
        "C3220 1380 3330 1240 3500 1240 C3650 1240 3760 1300 3860 1360 "
        "C3950 1415 3950 1540 3860 1570 C3740 1610 3600 1590 3500 1620 "
        "C3420 1650 3400 1760 3390 1900 C3370 2200 3330 2500 3260 2800 "
        "C3220 2990 3160 3130 3000 3190 C2600 3300 1800 3300 1400 3150 Z")


def leg(x, top, bottom, knee_dx=0):
    k = (top + bottom) / 2 + 80
    d = f"M{x} {top} L{x + knee_dx} {k} L{x} {bottom}"
    return d


def stroke_pair(d, width, color, cap="round"):
    return (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{width + LINE * 2}" stroke-linecap="{cap}" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="{cap}" stroke-linejoin="round"/>')


def sneaker(x, y):
    """Sneaker with toe pointing right, sole bottom at y, heel near x."""
    upper = (f"M{x - 120} {y - 60} L{x - 120} {y - 230} C{x - 120} {y - 300} {x + 60} {y - 300} {x + 80} {y - 230} "
             f"C{x + 120} {y - 170} {x + 300} {y - 190} {x + 320} {y - 90} L{x + 320} {y - 60} Z")
    sole = f"M{x - 150} {y - 90} L{x + 350} {y - 90} C{x + 370} {y - 90} {x + 370} {y} {x + 330} {y} L{x - 130} {y} C{x - 170} {y} {x - 170} {y - 90} {x - 150} {y - 90} Z"
    return (f'<path d="{upper}" fill="{RED}" stroke="{INK}" stroke-width="{LINE}" stroke-linejoin="round"/>'
            f'<path d="{sole}" fill="{INK}"/>'
            f'<path d="M{x - 40} {y - 230} L{x + 40} {y - 200} M{x - 40} {y - 170} L{x + 60} {y - 140}" stroke="{INK}" stroke-width="30" stroke-linecap="round" fill="none"/>')


def build():
    os.makedirs(OUT, exist_ok=True)
    parts = []
    body = sk(BODY)

    # tail
    parts.append(stroke_pair("M1300 2700 C1220 2800 1200 2950 1220 3080", 60, TAN))
    parts.append(f'<path d="M1180 3060 C1150 3160 1190 3260 1230 3280 C1280 3250 1300 3150 1260 3060 Z" fill="{INK}"/>')

    # legs behind body (far side) then near side
    legs = [(1560, 1680, -50, False), (2830, 2960, 50, False), (1720, 1840, -50, True), (3000, 3120, 50, True)]
    for x, _, kdx, near in legs:
        if not near:
            parts.append(stroke_pair(leg(x, 3000, 4330, kdx), 120, TAN))
    for x, _, kdx, near in legs:
        if not near:
            parts.append(sneaker(x, 4480))

    # body
    parts.append(f'<path d="{BODY}" fill="{TAN}" stroke="{INK}" stroke-width="{LINE}" stroke-linejoin="round"/>')

    # flannel: front half of body, hump front half included, collar at neck base
    cover = sk("M2100 3400 C1980 3000 1980 2600 2050 2250 C2150 2000 2300 1800 2500 1600 L3500 1900 L3500 3400 Z")
    neckcut = sk("M2990 2110 C3040 1960 3080 1700 3140 1450 L3700 1450 L3700 2200 L3380 2200 C3300 2150 3150 2150 3000 2100 Z")
    flannel = op(op(body, cover, skia.PathOp.kIntersect_PathOp), neckcut, skia.PathOp.kDifference_PathOp)
    fd = svg_d(flannel)
    parts.append(f'<path d="{fd}" fill="{RED}" fill-rule="evenodd"/>')
    bands = union([rect(x, 1500, x + 80, 3400) for x in range(1900, 3500, 320)] +
                  [rect(1900, y, 3500, y + 80) for y in range(1600, 3400, 320)])
    thin = union([rect(x, 1500, x + 26, 3400) for x in range(2060, 3500, 320)] +
                 [rect(1900, y, 3500, y + 26) for y in range(1760, 3400, 320)])
    thin = op(thin, bands, skia.PathOp.kDifference_PathOp)
    plaid = op(bands, flannel, skia.PathOp.kIntersect_PathOp)
    parts.append(f'<path d="{svg_d(plaid)}" fill="{INK}" fill-rule="evenodd"/>')
    tplaid = op(thin, flannel, skia.PathOp.kIntersect_PathOp)
    parts.append(f'<path d="{svg_d(tplaid)}" fill="{TAN}" fill-rule="evenodd"/>')
    parts.append(f'<path d="{fd}" fill="none" stroke="{INK}" stroke-width="{LINE}" stroke-linejoin="round"/>')
    # collar flaps
    parts.append(f'<path d="M3000 2110 L3200 2330 L3270 2120 Z" fill="{RED}" stroke="{INK}" stroke-width="{LINE}" stroke-linejoin="round"/>')
    parts.append(f'<path d="M3290 2170 L3330 2400 L3390 2180 Z" fill="{RED}" stroke="{INK}" stroke-width="{LINE}" stroke-linejoin="round"/>')
    # placket and buttons
    parts.append(f'<path d="M3250 2340 C3240 2600 3200 2850 3140 3120" fill="none" stroke="{INK}" stroke-width="40" stroke-linecap="round"/>')
    for bx, by in ((3245, 2480), (3220, 2700), (3180, 2920)):
        parts.append(f'<circle cx="{bx - 60}" cy="{by}" r="38" fill="{TAN}" stroke="{INK}" stroke-width="26"/>')

    # near legs with rolled flannel cuffs
    for x, _, kdx, near in legs:
        if near:
            parts.append(stroke_pair(leg(x, 3050, 4330, kdx), 120, TAN))
    for x, _, kdx, near in legs:
        if near:
            parts.append(sneaker(x + 20, 4500))

    # head details: ear, eye shades, nostril, smile
    parts.append(f'<path d="M3330 1300 C3270 1180 3290 1100 3360 1110 C3410 1150 3420 1240 3390 1300 Z" fill="{TAN}" stroke="{INK}" stroke-width="{LINE}" stroke-linejoin="round"/>')
    # beanie
    parts.append(f'<path d="M3300 1290 C3300 1000 3700 980 3720 1290 Z" fill="{INK}"/>')
    parts.append(f'<rect x="3270" y="1210" width="480" height="130" rx="50" fill="{RED}" stroke="{INK}" stroke-width="{LINE}"/>')
    for rx in range(3330, 3720, 70):
        parts.append(f'<path d="M{rx} 1240 L{rx} 1310" stroke="{INK}" stroke-width="24" stroke-linecap="round" fill="none"/>')
    parts.append(f'<circle cx="3520" cy="930" r="95" fill="{RED}" stroke="{INK}" stroke-width="{LINE}"/>')
    # round shades
    parts.append(f'<path d="M3420 1430 L3560 1420" stroke="{INK}" stroke-width="34" stroke-linecap="round" fill="none"/>')
    parts.append(f'<circle cx="3660" cy="1430" r="105" fill="{INK}"/>')
    parts.append(f'<path d="M3610 1380 L3650 1350" stroke="{TAN}" stroke-width="26" stroke-linecap="round" fill="none"/>')
    parts.append(f'<path d="M3870 1440 C3890 1440 3900 1460 3890 1470" stroke="{INK}" stroke-width="30" stroke-linecap="round" fill="none"/>')
    parts.append(f'<path d="M3720 1545 C3780 1565 3840 1545 3880 1520" stroke="{INK}" stroke-width="30" stroke-linecap="round" fill="none"/>')

    # type
    size = 560
    a, b = "URBAN ", "CAMELFLAGE"
    wa, wb = tp.width(a, size, "Inter-Black", -0.02), tp.width(b, size, "Inter-Black", -0.02)
    if wa + wb > 4000:
        size *= 4000 / (wa + wb)
        wa, wb = tp.width(a, size, "Inter-Black", -0.02), tp.width(b, size, "Inter-Black", -0.02)
    sx, base = W / 2 - (wa + wb) / 2, 5150
    parts.append(f'<path d="{tp.path(a, size, sx, base, "Inter-Black", "start", -0.02)}" fill="{INK}"/>')
    parts.append(f'<path d="{tp.path(b, size, sx + wa, base, "Inter-Black", "start", -0.02)}" fill="{RED}"/>')

    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<title>Urban Camelflage, front</title><g transform="translate(-250 0)">' + "\n".join(parts[:-2]) + "</g>"
           + "\n".join(parts[-2:]) + "</svg>")
    open(os.path.join(OUT, "front.svg"), "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(OUT, "front.png"), output_width=W, output_height=H, dpi=300)


if __name__ == "__main__":
    build()
