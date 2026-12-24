#!/usr/bin/env python3
"""Truck Feud. Two pickups on leashes marking each other's beds, one worn out owner holding both. No words, four inks."""
import cairosvg
from kit import *

BLU, YEL = "#2f7fb5", "#f5b81f"


def truck(col):
    """Faces left, rear at x=0, ground at y=0, rear end hiked up."""
    a = Art(); b = Art()
    def wheel(q, x, y, r=235):
        q.o(C(x, y, r), INK, 0); q.f(C(x, y, r * .6), "W"); q.f(C(x, y, r * .42), col); q.f(C(x, y, r * .15), "W")
    # far side bed wall and body
    b.o(R(-1010, -790, -10, -600, 20), INK, 30)
    body = P("M-1770 -330 L-1770 -560 C-1770 -680 -1720 -720 -1600 -735 L-1330 -760 L-1190 -1090 C-1170 -1140 -1130 -1160 -1080 -1160 L-790 -1160 C-730 -1160 -700 -1130 -700 -1070 L-700 -740 L0 -740 L0 -290 L-1700 -290 Z")
    b.o(body, col, 46)
    b.f(op(op(body, moved(body, 0, -90), DI), R(-1750, -420, -20, -200), IN), INK)
    b.o("M-1230 -790 L-1125 -1050 C-1118 -1068 -1105 -1075 -1085 -1075 L-800 -1075 L-800 -790 Z", "W", 34)
    # eye in the side window, half shut and smug
    b.o(E(-985, -905, 118, 92), "W", 26); b.f(C(-935, -890, 44), INK)
    b.f(op(E(-985, -905, 118, 92), R(-1150, -1010, -850, -915), IN), col); b.l("M-1100 -915 L-870 -915", 26)
    b.l("M-700 -740 L-700 -330 M-1240 -760 L-1240 -340 M-1240 -340 L-700 -340", 24)
    b.l("M-820 -650 L-750 -650", 34)
    b.l("M-1580 -665 L-1390 -688 M-600 -655 L-90 -655", 30, "W")
    # collar and tag behind the hood
    b.o(R(-1370, -790, -1270, -300, 30), YEL, 28)
    b.o(C(-1320, -270, 60), "W", 26)
    # headlight, grin, bumpers, tail light
    b.o(E(-1715, -600, 62, 72), YEL, 28); b.l("M-1765 -455 C-1690 -400 -1620 -420 -1590 -480", 30)
    b.o(R(-1850, -375, -1560, -265, 40), "W", 34); b.o(R(-190, -365, 60, -265, 40), "W", 34)
    b.o(R(-70, -620, 20, -470, 16), RED if col != RED else YEL, 26)
    # arches
    b.f(C(-1500, -245, 268), INK); b.f(op(C(-470, -290, 270), R(-900, -700, 0, -270), IN), INK)
    t = Art().add(b, 1500, 235)
    a.add(t, -1500, -235, -9)
    wheel(a, -1500, -235)
    # cocked rear leg
    a.l("M-560 -400 C-420 -300 -240 -300 -110 -420", 110); a.l("M-560 -400 C-420 -300 -240 -300 -110 -420", 46, "W")
    wheel(a, -50, -520, 215)
    for d in (0, 85): a.l(f"M{205+d} {-640} C{235+d} {-570} {235+d} {-480} {205+d} {-410}", 30)
    return a


def owner():
    a = Art()
    for s in (-1, 1):
        a.o(f"M{s*20} -900 L{s*300} -900 L{s*270} -150 L{s*50} -150 Z", BLU, 42)
        a.o(f"M{s*30} -190 L{s*280} -190 L{s*290} -110 C{s*400} -110 {s*430} -60 {s*430} 0 L{s*30} 0 Z", INK, 20)
    # flannel shirt
    sh = P("M-330 -1760 C-420 -1700 -400 -1200 -350 -860 L350 -860 C400 -1200 420 -1700 330 -1760 C200 -1830 -200 -1830 -330 -1760 Z")
    a.f(sh, "W")
    for x in (-270, -90, 90, 270): a.clip(sh, f"M{x} -1900 L{x} -800", 64, RED)
    for y in (-1640, -1420, -1200, -980): a.clip(sh, f"M-500 {y} L500 {y}", 64, RED)
    for x in (-180, 180): a.clip(sh, f"M{x} -1900 L{x} -800", 12)
    for y in (-1530, -1310, -1090): a.clip(sh, f"M-500 {y} L500 {y}", 12)
    a.l(sh, 42); a.l("M0 -1700 L0 -870", 22)
    # arms out to the leashes
    for s in (-1, 1):
        arm = join([limb(s * 330, -1610, 120, s * 560, -1330, 105), limb(s * 560, -1330, 105, s * 640, -1560, 88)])
        a.f(arm, "W")
        for k in range(-4, 9): a.clip(arm, f"M{s*(330+k*95)} -1100 L{s*(230+k*95)} -1800", 40, RED)
        a.l(arm, 42)
        x0, x1 = sorted((s * 540, s * 750)); a.o(R(x0, -1690, x1, -1610, 36), RED, 32)
        for i in range(3): a.o(limb(s * 575, -1900 + i * 72, 48, s * 715, -1900 + i * 72, 46), "W", 28)
    # head: beard, face, cap split down the middle
    a.o(R(-110, -1890, 110, -1720, 40), "W", 38)
    for s in (-1, 1): a.o(E(s * 265, -2110, 55, 80), "W", 34)
    a.o(R(-250, -2330, 250, -1830, 210), "W", 40)
    beard = P("M-262 -2090 C-190 -2050 -150 -2020 -110 -2010 C-50 -2050 50 -2050 110 -2010 C150 -2020 190 -2050 262 -2090 C270 -1880 170 -1750 0 -1740 C-170 -1750 -270 -1880 -262 -2090 Z")
    a.o(beard, INK, 20); a.l("M-85 -1935 L85 -1935", 34, "W")
    a.o(E(0, -2070, 62, 48), "W", 30)
    for s in (-1, 1):
        a.o(E(s * 110, -2175, 72, 54), "W", 26); a.f(C(s * 110, -2160, 26), INK)
        a.f(R(s * 110 - 86, -2250, s * 110 + 86, -2178), "W"); a.l(f"M{s*110-78} -2180 L{s*110+78} -2180", 28)
        a.l(f"M{s*60} -2098 C{s*90} -2085 {s*140} -2085 {s*165} -2100", 18)
    crown = P("M-275 -2255 C-290 -2500 -170 -2600 0 -2600 C170 -2600 290 -2500 275 -2255 Z")
    a.f(crown, RED); a.f(op(crown, R(0, -2700, 400, -2200), IN), BLU); a.l(crown, 42); a.l("M0 -2590 L0 -2260", 24)
    a.f(C(0, -2600, 34), INK)
    brim = P("M-345 -2240 C-300 -2330 300 -2330 345 -2240 C200 -2275 -200 -2275 -345 -2240 Z")
    a.o(brim, INK, 40)
    return a


def design():
    a = Art()
    a.o("M-900 40 C-800 -60 800 -60 900 40 C700 130 -700 130 -900 40 Z", YEL, 38)
    a.add(owner())
    k = .98; off = 420
    t1, t2 = truck(RED), truck(BLU)
    # leashes from each fist down to each collar
    for s in (-1, 1):
        d = f"M{s*660} -1830 C{s*1050} -2050 {s*1250} -1700 {s*(off+1330)} -860"
        a.l(d, 62); a.l(d, 26, YEL)
        lp = f"M{s*600} -1690 C{s*560} -1560 {s*700} -1560 {s*680} -1690"
        a.l(lp, 54); a.l(lp, 22, YEL)
    # streams, each one landing in the other truck's bed
    def stream(s):
        d = f"M{s*(off+240)} -560 C{s*290} -1270 {-s*330} -1500 {-s*(off+560)} -860"
        a.l(d, 104); a.l(d, 58, YEL)
    stream(-1); stream(1)
    a.add(t1, -off, 0, 0, k); a.add(t2, off, 0, 0, -k)
    for s in (-1, 1):
        x = s * (off + 560)
        for dx, dy, h in ((-190, -60, 70), (-90, -190, 60), (100, -190, 60), (200, -60, 70)):
            a.o(f"M{x+dx} {-1010+dy-h} C{x+dx+44} {-1010+dy-10} {x+dx+40} {-1010+dy+36} {x+dx} {-1010+dy+36} C{x+dx-40} {-1010+dy+36} {x+dx-44} {-1010+dy-10} {x+dx} {-1010+dy-h} Z", YEL, 24)
    a.l("M-2380 0 L-960 0 M960 0 L2380 0", 44)
    return a


if __name__ == "__main__":
    d = design(); x0, y0, x1, y1 = d.bounds(); k = min(4200 / (x1 - x0), 4600 / (y1 - y0))
    tilt = float(os.environ.get("TILT", "0.07"))  # hair of rotation keeps overlapping edges apart for clean ink separations
    page = Art().add(d, W / 2 - (x0 + x1) / 2 * k, 700 - y0 * k, tilt, k)
    out = os.path.join(HERE, "..", "..", "truck-feud"); os.makedirs(out, exist_ok=True)
    s = svg(page, "Truck Feud"); open(os.path.join(out, "front.svg"), "w").write(s)
    cairosvg.svg2png(bytestring=s.encode(), write_to=os.path.join(out, "front.png"), output_width=W, output_height=H, dpi=300)
