#!/usr/bin/env python3
"""Grape Coupon. BLUE PHONE EDIT. A guy with his hand out asking for a grape coupon. Front only, five inks."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import cairosvg
import textpath as tp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "grape-coupon")
W, H = 4500, 5400
INK, GRAPE, SKIN, BLUE = "#1d2733", "#7b3fb0", "#f2bd8f", "#2f6fe0"
L = 56


def shape(d, fill, w=L):
    return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def ln(d, w=L, c=INK):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def oval(x, y, rx, ry, fill, w=0):
    s = f' stroke="{INK}" stroke-width="{w}"' if w else ""
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}"{s}/>'


def guy():
    o = []
    # jacket, shirt and tie
    o.append(shape("M640 5180 C640 4560 720 4130 1000 3980 C1180 3890 1340 3860 1450 3800 L2130 3800 "
                   "C2260 3860 2440 3900 2590 3990 C2800 4130 2840 4560 2840 5180 Z", BLUE))
    o.append(shape("M1410 3790 L1790 4880 L2170 3790 Z", "#ffffff"))
    o.append(shape("M1690 4060 L1890 4060 L1930 4210 L1985 4560 L1790 4880 L1595 4560 L1650 4210 Z", GRAPE))
    o.append(ln("M1655 4215 L1925 4215", 44))
    o.append(shape("M1400 3760 L1180 3950 L1330 4200 L1210 4290 L1770 5180 L1790 4880 Z", BLUE))
    o.append(shape("M2180 3760 L2400 3950 L2250 4200 L2370 4290 L1810 5180 L1790 4880 Z", BLUE))
    o.append(ln("M1000 5180 L1030 4620", 48))
    # neck and collar
    o.append(shape("M1500 3300 L1500 3800 Q1790 4290 2080 3800 L2080 3300 Z", SKIN))
    o.append(ln("M1540 3560 Q1790 3760 2040 3560", 40))
    o.append(shape("M1480 3690 L1790 4060 L1600 4260 L1370 3800 Z", "#ffffff"))
    o.append(shape("M2100 3690 L1790 4060 L1980 4260 L2210 3800 Z", "#ffffff"))
    # head
    o.append(shape("M1180 2800 C1010 2720 960 2900 1020 3020 C1070 3120 1160 3130 1230 3080 Z", SKIN))
    o.append(shape("M2400 2800 C2570 2720 2620 2900 2560 3020 C2510 3120 2420 3130 2350 3080 Z", SKIN))
    o.append(shape("M1190 2500 C1170 2950 1200 3200 1340 3400 C1470 3580 1620 3650 1790 3650 "
                   "C1960 3650 2110 3580 2240 3400 C2380 3200 2410 2950 2390 2500 C2340 2120 1240 2120 1190 2500 Z", SKIN))
    # neat side part
    o.append(shape("M1175 2830 C1080 2420 1160 2130 1420 2040 C1700 1930 2110 1930 2330 2120 C2500 2270 2490 2560 2405 2830 "
                   "C2370 2700 2340 2600 2300 2520 C2060 2560 1760 2500 1560 2330 C1480 2480 1260 2560 1175 2830 Z", INK))
    o.append(ln("M1640 2180 C1820 2320 2030 2370 2230 2350", 34, "#ffffff"))
    o.append(ln("M1800 2110 C1940 2200 2090 2230 2240 2210", 34, "#ffffff"))
    # hopeful face, looking toward his hand
    for x in (1545, 2035):
        o.append(oval(x, 2890, 128, 150, "#ffffff", 42))
        o.append(oval(x + 38, 2905, 62, 80, INK))
        o.append(oval(x + 60, 2872, 20, 24, "#ffffff"))
    o.append(ln("M1390 2650 Q1510 2540 1650 2630", 60))
    o.append(ln("M1930 2630 Q2070 2540 2190 2650", 60))
    o.append(ln("M1800 2930 C1870 3040 1890 3120 1780 3140", 46))
    o.append(shape("M1530 3270 Q1800 3330 2060 3260 Q2020 3510 1800 3515 Q1590 3510 1530 3270 Z", INK, 46))
    o.append('<path d="M1590 3300 Q1800 3345 2005 3293 L1990 3360 Q1800 3400 1610 3366 Z" fill="#ffffff"/>')
    # the arm, the cuff and the open hand
    arm = "M2520 4260 L2800 4900 L3330 4560"
    o.append(ln(arm, 540))
    o.append(ln(arm, 540 - 2 * L, BLUE))
    o.append(ln("M2700 4560 Q2770 4640 2880 4640", 42))
    o.append(shape("M3610 4150 C3560 4010 3560 3870 3620 3790 C3680 3720 3790 3760 3790 3850 C3790 3960 3800 4060 3850 4180 Z", SKIN))
    o.append(shape("M3400 4260 C3530 4150 3680 4130 3820 4160 C3970 4190 4090 4120 4210 4060 C4310 4020 4380 4110 4310 4190 "
                   "C4350 4200 4370 4280 4300 4330 C4330 4370 4310 4440 4230 4470 C4240 4530 4180 4580 4090 4600 "
                   "C3900 4650 3700 4680 3560 4700 Z", SKIN))
    for d in ("M4310 4190 C4200 4250 4100 4290 3990 4310", "M4300 4330 C4190 4390 4090 4410 3980 4420", "M4230 4470 C4140 4510 4060 4520 3970 4520"):
        o.append(ln(d, 42))
    o.append(shape("M3260 4290 L3440 4190 L3640 4670 L3460 4770 Z", "#ffffff"))
    return "\n".join(o)


def bubble():
    o = [ln("M560 250 L3940 250 Q4200 250 4200 510 L4200 1430 Q4200 1690 3940 1690 L3060 1690 L2560 2080 L2600 1690 "
            "L560 1690 Q300 1690 300 1430 L300 510 Q300 250 560 250 Z", 76)]
    for t, size, y, c in (("GRAPE", 700, 880, GRAPE), ("COUPON?", 700, 1500, INK)):
        o.append(f'<path d="{tp.path(t, size, 2250, y + 35, "Inter-Black", "middle", -0.01)}" fill="{c}"/>')
    return "\n".join(o)


def build():
    os.makedirs(OUT, exist_ok=True)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<title>Grape Coupon, front</title>{guy()}\n{bubble()}</svg>')
    open(os.path.join(OUT, "front.svg"), "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(OUT, "front.png"), output_width=W, output_height=H, dpi=300)


if __name__ == "__main__":
    build()
