#!/usr/bin/env python3
"""Okra Wind-Free. An okra with a face saying wow there's no wind today. Front only, two inks: green and dark navy."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import cairosvg
import skia
import svgelements as se
import textpath as tp
from screenprint import svg_d, to_skia, union

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "okra-wind-free")
W, H = 4500, 5400
GREEN, INK = "#4f9a3a", "#1d2733"
L = 50


def sk(d):
    return to_skia(se.Path(d))


def ln(d, w=L):
    return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def dot(x, y, rx, ry):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{INK}"/>'


def oval_d(x, y, rx, ry):
    return f"M{x - rx} {y} A{rx} {ry} 0 1 1 {x + rx} {y} A{rx} {ry} 0 1 1 {x - rx} {y} Z"


def okra():
    o = []
    pod = ("M830 1290 C760 1650 800 2150 960 2600 C1080 2940 1250 3260 1560 3560 "
           "C1610 3600 1660 3560 1640 3500 C1600 3240 1700 2900 1790 2500 C1890 2060 1900 1620 1830 1290 Z")
    eyes = [oval_d(1195, 1800, 135, 170), oval_d(1500, 1800, 135, 170)]
    # the eyes are cut out of the green so the shirt shows through
    body = skia.Op(sk(pod), union([sk(e) for e in eyes]), skia.PathOp.kDifference_PathOp)
    o.append(f'<path d="{svg_d(body)}" fill="{GREEN}" fill-rule="evenodd"/>')
    # ridges run the length of the pod and leave room for the face
    o.append(ln("M960 1330 C900 1800 960 2300 1130 2700 C1230 2960 1370 3200 1530 3400", 40))
    o.append(ln("M1720 1330 C1780 1800 1740 2250 1650 2620 C1590 2900 1560 3130 1560 3330", 40))
    o.append(ln("M1240 2480 C1300 2760 1400 3000 1520 3220", 40))
    o.append(ln("M1480 2480 C1480 2720 1500 2920 1535 3080", 40))
    o.append(ln(pod))
    # face
    for e in eyes:
        o.append(ln(e, 40))
    o += [dot(1228, 1810, 62, 80), dot(1533, 1810, 62, 80)]
    o.append(ln("M1080 1540 Q1180 1450 1280 1520", 46))
    o.append(ln("M1415 1520 Q1515 1450 1615 1540", 46))
    o.append(dot(1350, 2190, 115, 145))
    # cap and stem
    o.append(f'<path d="M1220 1010 C1230 880 1200 760 1130 640 L1330 590 C1410 730 1440 880 1440 1010 Z" fill="{GREEN}" stroke="{INK}" stroke-width="{L}" stroke-linejoin="round"/>')
    o.append(f'<path d="M760 1300 C760 1090 1000 980 1330 980 C1660 980 1900 1090 1900 1300 '
             f'C1900 1370 1830 1390 1760 1350 C1690 1310 1620 1310 1550 1350 C1480 1390 1400 1390 1330 1350 '
             f'C1260 1390 1180 1390 1110 1350 C1040 1310 970 1310 900 1350 C830 1390 760 1370 760 1300 Z" '
             f'fill="{GREEN}" stroke="{INK}" stroke-width="{L}" stroke-linejoin="round"/>')
    return "\n".join(o)


def bubble():
    o = [ln("M2420 780 L3960 780 Q4140 780 4140 960 L4140 2000 Q4140 2180 3960 2180 L2700 2180 "
            "L2060 2400 L2400 2176 Q2240 2160 2240 2000 L2240 960 Q2240 780 2420 780 Z", 56)]
    for t, y in (("WOW", 1330), ("THERE'S NO", 1640), ("WIND TODAY", 1920)):
        size = 420 if t == "WOW" else 240
        o.append(f'<path d="{tp.path(t, size, 3190, y, "Inter-Black", "middle", -0.01)}" fill="{INK}"/>')
    return "\n".join(o)


def build():
    os.makedirs(OUT, exist_ok=True)
    a, b, tr = "OKRA ", "WIND-FREE", -0.02
    unit = tp.width(a, 100, "Inter-Black", tr) + tp.width(b, 100, "Inter-Black", tr)
    size = 100 * 3900 / unit
    wa = tp.width(a, size, "Inter-Black", tr)
    title = (f'<path d="{tp.path(a, size, 300, 4270, "Inter-Black", "start", tr)}" fill="{GREEN}"/>'
             f'<path d="{tp.path(b, size, 300 + wa, 4270, "Inter-Black", "start", tr)}" fill="{INK}"/>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<title>Okra Wind-Free, front</title><g transform="translate(0 270)">{okra()}\n{bubble()}\n{title}</g></svg>')
    open(os.path.join(OUT, "front.svg"), "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(OUT, "front.png"), output_width=W, output_height=H, dpi=300)


if __name__ == "__main__":
    build()
