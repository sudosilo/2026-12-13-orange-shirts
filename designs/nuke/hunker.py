#!/usr/bin/env python3
"""She's A Hunker. A Canada goose with an attitude over the words. Three inks."""
import cairosvg
from kit import *

BRN = "#9a6a3c"
SMALL, BIG = "SHE\u2019S A", "HUNKER"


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
        for i in range(n):
            x, y = x0 + i * dx, y0 + i * dy
            a.clip(w, f"M{x+88} {y-70} C{x+84} {y+66} {x-70} {y+76} {x-92} {y-44}", 60)
            a.clip(w, f"M{x+88} {y-82} C{x+84} {y+52} {x-70} {y+62} {x-92} {y-56}", 24, "W")
    a.f(op(P("M-820 -110 C-980 -60 -1150 -70 -1400 -130 C-1200 90 -980 190 -780 230 C-860 110 -870 0 -820 -110 Z"), w, IN), INK)
    a.clip(w, "M-1190 -50 C-1080 20 -990 60 -880 80 M-1080 -45 C-1010 -10 -950 0 -880 5", 16, "W")
    a.l(w, 44)
    # neck and head
    neck = P("M300 -600 C540 -720 640 -960 600 -1240 C560 -1500 700 -1640 890 -1640 C1080 -1640 1150 -1510 1110 -1380 C1080 -1270 960 -1210 930 -1090 C890 -900 950 -760 830 -440 C700 -340 460 -400 300 -600 Z")
    a.o(neck, INK, 30)
    a.l("M690 -1050 C690 -860 640 -720 560 -620", 30, "W")
    # wide open beak
    a.f(P("M1040 -1500 L1330 -1400 L1190 -1190 L1000 -1290 Z"), INK)
    a.f(P("M1050 -1400 C1130 -1400 1190 -1330 1255 -1235 C1210 -1200 1110 -1210 1030 -1290 Z"), RED)
    a.o("M1020 -1590 C1180 -1610 1330 -1540 1470 -1440 C1480 -1400 1440 -1380 1400 -1395 C1290 -1430 1180 -1440 1060 -1410 Z", INK, 24)
    a.o("M1010 -1270 C1090 -1190 1190 -1150 1310 -1140 C1345 -1165 1340 -1200 1300 -1215 C1200 -1225 1110 -1260 1050 -1330 Z", INK, 24)
    a.l("M1140 -1535 C1230 -1525 1300 -1490 1360 -1450", 18, "W"); a.l("M1215 -1505 L1255 -1488", 12)
    # chinstrap
    a.f(P("M700 -1480 C650 -1390 680 -1240 790 -1180 C860 -1145 930 -1180 965 -1240 C900 -1290 860 -1370 850 -1460 C830 -1540 740 -1550 700 -1480 Z"), "W")
    # side eye
    a.f(E(965, -1505, 66, 56), "W"); a.f(C(985, -1494, 27), INK); a.f(P("M870 -1600 L1060 -1545 L1050 -1505 L880 -1530 Z"), INK)
    # honk
    for d in ("M1500 -1290 L1720 -1290", "M1480 -1180 L1670 -1085", "M1530 -1530 L1700 -1640"): a.l(d, 56, RED)
    return a


if __name__ == "__main__":
    tilt = float(os.environ.get("TILT", "0.07"))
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
