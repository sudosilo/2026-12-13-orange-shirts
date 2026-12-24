#!/usr/bin/env python3
"""Truck BFFs. Two rival pickups share a driveway, each windshield has a giant sticker peeing on the other one's
made up logo, and the plates say BF1 and BF2. Four inks."""
import cairosvg
from kit import *

BLU, YEL = "#2f7fb5", "#f5b81f"


def cactus(a, c):
    """Made up truck brand one: winged shield with a saguaro."""
    for q in (-1, 1):
        for i, (w, y) in enumerate(((262, -92), (228, -36), (190, 20))):
            a.o(P(f"M{q*60} {y} L{q*w} {y} L{q*(w-34)} {y+46} L{q*60} {y+46} Z"), "W", 20)
    sh = "M-128 -150 C-70 -150 -30 -160 0 -182 C30 -160 70 -150 128 -150 L128 10 C128 95 60 145 0 178 C-60 145 -128 95 -128 10 Z"
    a.o(sh, "W", 30)
    g = Art(); g.f(P(sh), c); a.add(g, 0, 0, 0, .8)
    a.f(join([limb(0, -88, 21, 0, 92, 21.1), stroke(P("M0 32 L-46 32 L-46 -18"), 27), stroke(P("M0 6 L46 6 L46 -46"), 27)]), "W")


def fish(a, c):
    """Made up truck brand two: wide chrome plate with a leaping fish cut into a bar."""
    hx = "M-190 -122 L190 -122 L258 0 L190 122 L-190 122 L-258 0 Z"
    a.o(hx, "W", 30)
    g = Art(); g.f(P("M-184 -96 L184 -96 L240 0 L184 96 L-184 96 L-240 0 Z"), c); a.add(g, 0, 0, 0, .93)
    f = Art()
    f.f(P("M-158 6 C-110 -66 10 -78 84 -14 L158 -62 L132 4 L158 66 L84 24 C10 78 -110 72 -158 6 Z"), "W")
    f.f(C(-96, -8, 13), c); f.l("M-52 -40 C-28 -12 -28 16 -52 44", 13, c); f.l("M-8 0 L62 0", 13, c)
    a.add(f)


def badge(a, x, y, r, glyph, c, w=34):
    g = Art(); glyph(g, c); a.add(g, x, y, 0, r / 185)


def dude(c):
    """Grown man in a cap seen square from behind, hands out of sight in front. Feet at y=0."""
    a = Art()
    # elbows out, forearms going round the front
    for q in (-1, 1): a.o(join([limb(q * 88, -392, 44, q * 158, -282, 36), limb(q * 158, -282, 36, q * 80, -232, 30)]), c, 24)
    # legs in a wide stance, boots
    for q in (-1, 1):
        a.o(f"M{q*4} -230 L{q*104} -230 L{q*138} -34 L{q*52} -34 L{q*4} -150 Z", INK, 16)
        a.o(R(min(q * 40, q * 160), -46, max(q * 40, q * 160), 0, 18), YEL, 20)
    for q in (-1, 1): a.l(f"M{q*26} -196 L{q*78} -196 L{q*78} -152 L{q*52} -134 L{q*26} -152 Z", 9, "W")
    # shirt back
    a.o("M-60 -446 C-108 -436 -124 -408 -120 -370 L-104 -222 L104 -222 L120 -370 C124 -408 108 -436 60 -446 Z", c, 26)
    a.l("M-84 -372 C-40 -352 40 -352 84 -372", 13, "W")
    a.f(R(-100, -238, 100, -212), INK)
    # neck, ears, hair, cap from the back with its strap gap
    a.o(R(-48, -500, 48, -424, 10), "W", 20)
    for q in (-1, 1): a.o(E(q * 80, -528, 18, 26), "W", 18)
    a.o("M-76 -548 L76 -548 C80 -510 74 -492 60 -480 L-60 -480 C-74 -492 -80 -510 -76 -548 Z", INK, 12)
    a.o("M-84 -534 C-92 -640 -52 -668 0 -668 C52 -668 92 -640 84 -534 Z", c, 24)
    a.f(P("M-40 -546 C-40 -602 40 -602 40 -546 Z"), INK); a.l("M-78 -532 L78 -532", 26); a.l("M-76 -532 L76 -532", 12, c)
    a.f(C(0, -668, 15), INK)
    return a


def sticker(own, glyph, other):
    """Guy in the truck's own colour on the left with his back to us, stream landing on the rival badge."""
    a = Art()
    badge(a, 352, -205, 178, glyph, other, 28)
    a.o(E(255, -10, 200, 24), YEL, 18)
    d = "M-270 -178 C-130 -205 70 -345 222 -205"
    a.l(d, 58); a.l(d, 30, YEL)
    for x, y in ((196, -285), (262, -318), (150, -262)): a.f(C(x, y, 23), INK); a.f(C(x, y, 11), YEL)
    a.add(dude(own), -290, 0, 0, .9)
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
    a.f(R(-330, -890, 330, -600), INK)  # clear the bars behind the emblem
    badge(a, 0, -755, 205, glyph, c)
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
