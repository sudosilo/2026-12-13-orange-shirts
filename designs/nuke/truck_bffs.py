#!/usr/bin/env python3
"""Truck BFFs. Two rival pickups share a driveway, each windshield has a giant sticker peeing on the other one's
made up logo, and the plates say BF1 and BF2. Four inks."""
import cairosvg
from kit import *

BLU, YEL = "#2f7fb5", "#f5b81f"


def cactus(a, x, y, k, c):
    g = Art()
    g.f(join([limb(0, -95, 34, 0, 110, 34.1), stroke(P("M0 40 L-72 40 L-72 -25"), 42), stroke(P("M0 10 L72 10 L72 -60"), 42)]), c)
    g.f(R(-110, 100, 110, 128, 12), c); a.add(g, x, y - 8 * k, 0, k)


def fish(a, x, y, k, c):
    g = Art()
    g.f(join([P("M-125 0 C-80 -85 30 -90 75 -8 L135 -72 C118 -25 118 25 135 72 L75 8 C30 90 -80 85 -125 0 Z")]), c)
    g.f(C(-65, -16, 15), "W"); g.l("M-22 -44 C2 -16 2 16 -22 44", 13, "W"); a.add(g, x, y, 0, k)


def badge(a, x, y, r, glyph, c, w=34):
    a.o(C(x, y, r), "W", w); a.l(C(x, y, r * .82), w * .4, c); glyph(a, x, y, r / 185, c)


def mini(c):
    """Little pickup cocking its back wheel, faces left, rear near x=0, ground y=0."""
    b = Art()
    body = P("M-600 -120 L-600 -215 C-600 -250 -580 -262 -550 -266 L-455 -276 L-405 -395 C-398 -412 -385 -418 -368 -418 L-262 -418 C-242 -418 -232 -408 -232 -388 L-232 -268 L0 -268 L0 -120 Z")
    b.o(body, c, 30); b.o("M-412 -282 L-376 -370 L-272 -370 L-272 -282 Z", "W", 20)
    b.f(R(-590, -148, -10, -112), INK); b.f(C(-150, -112, 82), INK); b.f(C(-570, -205, 20), YEL)
    a = Art(); a.add(Art().add(b, 505, 85), -505, -85, -11)
    for x, y in ((-505, -88), (5, -335)):
        if x > 0: a.l(f"M-150 -200 L{x} {y}", 40)
        a.f(C(x, y, 88), INK); a.f(C(x, y, 40), "W")
    return a


def sticker(own, glyph, other):
    """Own colour pickup on the left, peeing on the rival badge on the right."""
    a = Art()
    a.o(E(215, -12, 210, 26), YEL, 20)
    badge(a, 365, -215, 185, glyph, other, 28)
    d = "M-150 -150 C-40 -235 110 -250 222 -150"
    a.l(d, 58); a.l(d, 28, YEL)
    a.add(mini(own), -60, 0)
    for x, y in ((120, -275), (175, -330)): a.f(C(x, y, 24), INK); a.f(C(x, y, 11), YEL)
    return a


def pickup(c, glyph, plate, st):
    a = Art()
    for s in (-1, 1):
        x0, x1 = sorted((s * 590, s * 900)); a.o(R(x0, -480, x1, 0, 60), INK, 0)
        for y in (-70, -150, -230): a.l(f"M{x0+40} {y} L{x1-40} {y}", 18, "W")
        x0, x1 = sorted((s * 790, s * 1010)); a.o(R(x0, -1590, x1, -1330, 50), c, 40)
    for x in (-260, 0, 260): a.o(R(x - 60, -2060, x + 60, -1990, 24), YEL, 28)
    cab = P("M-800 -1120 L-690 -1930 C-680 -1990 -650 -2010 -590 -2010 L590 -2010 C650 -2010 680 -1990 690 -1930 L800 -1120 Z")
    a.o(cab, c, 46)
    a.o("M-715 -1200 L-630 -1870 C-625 -1900 -610 -1910 -580 -1910 L580 -1910 C610 -1910 625 -1900 630 -1870 L715 -1200 Z", "W", 40)
    a.add(st, 18 if c == RED else -18, -1250, 0, .98)
    a.l("M-560 -1190 L-150 -1215 M60 -1190 L470 -1215", 24)
    bd = P("M-930 -420 L-930 -940 C-930 -1080 -860 -1140 -720 -1150 C-300 -1180 300 -1180 720 -1150 C860 -1140 930 -1080 930 -940 L930 -420 Z")
    a.o(bd, c, 48)
    a.l("M-520 -1140 C-500 -1080 -520 -1020 -560 -960 M520 -1140 C500 -1080 520 -1020 560 -960", 24)
    a.l("M-840 -960 C-835 -1030 -800 -1060 -730 -1070", 34, "W")
    a.o(R(-890, -950, 890, -540, 60), "W", 38)
    a.o(R(-520, -900, 520, -590, 30), INK, 0)
    for y in (-835, -745, -655): a.l(f"M-470 {y} L470 {y}", 28, "W")
    for s in (-1, 1):
        a.o(C(s * 705, -745, 140), YEL, 34); a.f(op(op(C(s * 705, -745, 100), C(s * 705 + 22, -723, 100), DI), R(s * 705 - 110, -860, s * 705 + 20, -725), IN), "W")
    badge(a, 0, -765, 190, glyph, c)
    a.o(R(-990, -510, 990, -270, 70), "W", 46, (0, -46, c))
    a.o(R(-370, -560, 370, -200, 40), YEL, 38)
    for x in (-310, 310): a.f(C(x, -505, 16), INK)
    a.text(plate, 270, 0, -282)
    return a


def house():
    a = Art()
    # chimney, walls, roof
    a.o(R(1050, -3560, 1400, -2900, 10), RED, 42); a.o(R(1010, -3620, 1440, -3520, 14), "W", 38)
    for y in (-3440, -3350, -3260): a.l(f"M1070 {y} L1380 {y}", 16)
    wall = P("M-1950 -300 L-1950 -2680 L0 -3780 L1950 -2680 L1950 -300 Z")
    a.o(wall, YEL, 48)
    for y in range(-3500, -400, 130): a.clip(wall, f"M-2000 {y} L2000 {y}", 14)
    # garage door behind the trucks
    a.o(R(-1720, -2230, 1720, -300, 20), "W", 46)
    for y in (-2010, -1790, -1500): a.l(f"M-1700 {y} L1700 {y}", 22)
    # attic window
    for s in (-1, 1): a.o(R(*((s * 250, -3080, s * 250 + 130, -2560, 10) if s > 0 else (-380, -3080, -250, -2560, 10))), BLU, 30)
    a.o(R(-250, -3100, 250, -2540, 10), "W", 40); a.l("M0 -3090 L0 -2550 M-240 -2820 L240 -2820", 24)
    a.o(R(-300, -2560, 300, -2480, 14), "W", 32)
    for x in (-1130, 1130):
        a.o(C(x, -2470, 62), "W", 28); a.o(P(f"M{x-90} -2500 L{x+90} -2500 L{x+50} -2590 L{x-50} -2590 Z"), INK, 10)
    roof = P("M0 -4010 L2290 -2700 L2190 -2520 L0 -3770 L-2190 -2520 L-2290 -2700 Z")
    a.o(roof, INK, 40); a.l("M-2190 -2655 L0 -3905 L2190 -2655", 26, "W")
    return a


def design():
    a = Art().add(house())
    a.f(P("M-1900 -260 L1900 -260 L2230 420 L-2230 420 Z"), "W")
    a.l("M-1950 -250 L-2260 400 M1950 -250 L2260 400 M0 -200 L0 400", 40); a.l("M-2330 -250 L-1950 -250 M1950 -250 L2330 -250", 44)
    a.l("M-700 300 L-520 340 L-430 300 L-250 370 M900 320 L1040 280 L1130 330", 18)
    red, blu = sticker(RED, fish, BLU), sticker(BLU, cactus, RED)
    a.add(pickup(RED, cactus, "BF1", red), -1080, 200)
    a.add(pickup(BLU, fish, "BF2", Art().add(blu, 0, 0, 0, -1)), 1080, 200)
    return a


if __name__ == "__main__":
    d = design(); x0, y0, x1, y1 = d.bounds(); k = min(4200 / (x1 - x0), 4700 / (y1 - y0))
    tilt = float(os.environ.get("TILT", "0"))  # hair of rotation keeps overlapping edges apart for clean ink separations
    page = Art().add(d, W / 2 - (x0 + x1) / 2 * k, 350 - y0 * k, tilt, k)
    out = os.path.join(HERE, "..", "..", "truck-bffs"); os.makedirs(out, exist_ok=True)
    s = svg(page, "Truck BFFs"); open(os.path.join(out, "front.svg"), "w").write(s)
    cairosvg.svg2png(bytestring=s.encode(), write_to=os.path.join(out, "front.png"), output_width=W, output_height=H, dpi=300)
