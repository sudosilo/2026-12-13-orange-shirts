#!/usr/bin/env python3
"""She's A Hunker. A Canada goose with an attitude over the words. Three inks."""
import cairosvg
from kit import *

BRN = "#9a6a3c"
SMALL, BIG = "SHE\u2019S A", "HUNKER"


def head():
    """Mid honk, side eye, saw tooth beak. Skull centred on 0,0, faces right."""
    a = Art()
    a.o(P("M-250 40 C-280 -130 -170 -245 0 -250 C90 -252 150 -215 200 -165 L190 90 C120 240 -40 300 -160 240 C-220 200 -242 120 -250 40 Z"), INK, 20)
    # mouth, tongue, teeth
    a.o("M170 40 L590 -130 C490 -10 440 170 500 300 C390 250 260 160 170 70 Z", INK, 10)
    a.o("M215 85 C300 60 380 95 430 60 C480 25 530 45 520 95 C505 170 420 215 350 185 C290 160 250 125 215 85 Z", RED, 22)
    a.l("M300 112 C350 135 400 135 450 105", 16)
    n = 7
    for i in range(n - 1):
        t = (i + .6) / n; x, y = 215 + t * 350, 18 - t * 142
        a.f(P(f"M{x-26} {y+4} L{x+24} {y-16} L{x+10} {y+44} Z"), "W")
    for i in range(n - 2):
        t = (i + .7) / n; x, y = 205 + t * 330, 96 + t * 215
        a.f(P(f"M{x-22} {y-10} L{x+22} {y+18} L{x+20} {y-40} Z"), "W")
    # beak
    a.o("M165 -185 C300 -200 470 -245 630 -250 C705 -250 725 -190 680 -160 C540 -110 340 -45 180 40 Z", INK, 24)
    a.o("M175 70 C290 170 410 260 550 312 C600 335 585 395 530 390 C370 370 200 300 80 190 Z", INK, 24)
    a.l("M158 -190 C225 -110 215 0 172 55 C150 110 110 160 62 200", 17, "W")
    a.l("M300 -160 C400 -178 500 -198 600 -208", 18, "W"); a.o(E(292, -112, 34, 13), "W", 0)
    a.l("M230 215 C310 275 400 315 480 335", 16, "W")
    # chinstrap
    a.f(P("M-92 -8 C-170 -60 -222 20 -205 112 C-185 215 -70 275 25 218 C62 192 52 158 18 138 C-40 105 -62 50 -92 -8 Z"), "W")
    # eye: round, fed up, looking right at you sideways
    a.f(C(38, -88, 92), "W")
    for d in ("M-44 -78 L-10 -84", "M-34 -48 L-6 -62", "M0 -14 L14 -40"): a.l(d, 9, RED)
    a.o(C(66, -72, 44), BRN, 14); a.f(C(72, -70, 25), INK); a.f(C(82, -80, 9), "W")
    a.f(P("M-90 -200 L170 -200 L150 -72 L-66 -138 Z"), INK)
    a.l("M-62 -176 L128 -112", 24, "W")
    # honk lines
    for q, r0, r1 in ((-14, 690, 860), (3, 640, 860), (19, 670, 830)):
        t = math.radians(q); a.l(f"M{r0*math.cos(t)} {70+r0*math.sin(t)} L{r1*math.cos(t)} {70+r1*math.sin(t)}", 50, RED)
    return a


def goose():
    a = Art()
    # legs, mid strut
    for d, f in (("M-60 480 L-90 900", (-90, 930)), ("M330 470 L420 890", (420, 920))):
        a.l(d, 92)
        x, y = f
        a.o(f"M{x-50} {y-60} C{x+60} {y-60} {x+200} {y+30} {x+330} {y+90} C{x+280} {y+130} {x+240} {y+90} {x+200} {y+120} C{x+150} {y+150} {x+110} {y+100} {x+60} {y+124} C{x} {y+140} {x-90} {y+130} {x-100} {y+90} C{x-100} {y+40} {x-60} {y+20} {x-50} {y-60} Z", INK, 14)
        a.l(f"M{x+30} {y-5} L{x+190} {y+80} M{x-10} {y+10} L{x+60} {y+85}", 14, "W")
    # tail and body
    a.o("M-980 -330 L-1560 -300 L-1470 -210 L-1600 -130 L-1440 -70 L-1500 30 L-900 130 Z", INK, 40)
    body = P("M620 -560 C960 -400 990 90 720 350 C440 610 -200 630 -620 410 C-860 290 -1000 190 -1230 10 C-1130 -160 -850 -340 -500 -480 C-150 -620 300 -680 620 -560 Z")
    a.o(body, BRN, 52)
    a.f(op(op(body, stroke(body, 52), DI), P("M420 -700 C560 -350 640 60 380 330 C200 520 -200 480 -640 320 L-1300 60 L-900 800 L1200 800 L1200 -700 Z"), IN), "W")
    for x, y in ((720, -230), (780, -90), (690, 20), (770, 130), (600, 180), (650, 290), (470, 370)): a.l(f"M{x-42} {y-14} C{x-20} {y+22} {x+20} {y+22} {x+42} {y-14}", 20)
    # wing with feather rows
    w = P("M470 -300 C300 -500 -250 -470 -640 -230 C-880 -80 -1080 -60 -1400 -130 C-1180 90 -860 230 -480 270 C-60 310 380 210 480 -40 C515 -130 510 -230 470 -300 Z")
    a.o(w, BRN, 44)
    for row, (x0, y0, n, dx, dy) in enumerate(((330, -300, 6, -168, 6), (380, -105, 7, -180, 6), (250, 90, 6, -180, 4))):
        for i in range(n - 1):
            x, y = x0 + i * dx, y0 + i * dy
            a.clip(w, f"M{x+88} {y-70} C{x+84} {y+66} {x-70} {y+76} {x-92} {y-44}", 60)
            a.clip(w, f"M{x+88} {y-82} C{x+84} {y+52} {x-70} {y+62} {x-92} {y-56}", 24, "W")
    a.f(op(P("M-820 -110 C-980 -60 -1150 -70 -1400 -130 C-1200 90 -980 190 -780 230 C-860 110 -870 0 -820 -110 Z"), w, IN), INK)
    a.clip(w, "M-1190 -50 C-1080 20 -990 60 -880 80 M-1080 -45 C-1010 -10 -950 0 -880 5", 16, "W")
    a.l(w, 44)
    # neck
    neck = P("M300 -600 C520 -700 640 -930 590 -1260 C560 -1420 620 -1560 760 -1560 L1000 -1400 C960 -1200 930 -1100 925 -960 C920 -780 900 -600 830 -440 C700 -340 460 -400 300 -600 Z")
    a.o(neck, INK, 30)
    a.l("M700 -1000 C700 -840 650 -720 570 -620", 30, "W")
    a.add(head(), 850, -1520, -4, 1.18)
    return a


if __name__ == "__main__":
    tilt = float(os.environ.get("TILT", "0"))
    page = Art(); g = goose(); x0, y0, x1, y1 = g.bounds(); k = min(3800 / (x1 - x0), 3000 / (y1 - y0))
    page.add(g, W / 2 - (x0 + x1) / 2 * k, 250 - y0 * k, tilt, k)
    bot = 250 + (y1 - y0) * k
    z = 3900 / tp.width(BIG, 1, "Inter-Black")
    s1 = 430; b1 = bot + 200 + s1 * .73; b2 = b1 + 130 + z * .73
    page.text(SMALL, s1, W / 2, b1, INK); page.text(BIG, z, W / 2, b2, RED)
    w1 = tp.width(SMALL, s1, "Inter-Black") / 2 + 110
    for q in (-1, 1): page.l(f"M{W/2+q*w1} {b1-s1*.36} L{W/2+q*1920} {b1-s1*.36}", 60)
    print("bottom", b2)
    out = os.path.join(HERE, "..", "..", "shes-a-hunker"); os.makedirs(out, exist_ok=True)
    s = svg(page, "She's A Hunker"); open(os.path.join(out, "front.svg"), "w").write(s)
    cairosvg.svg2png(bytestring=s.encode(), write_to=os.path.join(out, "front.png"), output_width=W, output_height=H, dpi=300)
