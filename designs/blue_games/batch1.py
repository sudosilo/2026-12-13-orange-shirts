"""BLUE PHONE EDIT: game shirts, first batch."""
from kit import *


def submarine():
    N, B, O, Y = "#12283f", "#2f86c9", "#f0592b", "#f8b732"
    a = Art(N, 9)
    sun = C(750, 900, 640)
    top = [(x, 640 + 26 * math.sin(x / 62) + 12 * math.sin(x / 27 + 1)) for x in range(60, 1441, 8)]
    sea = Polygon(top + [(1441, 1700), (60, 1700)]).intersection(sun)
    a.put(sun.difference(sea), Y)
    a.put(rays(750, 660, 210, 900, 30, .5).intersection(sun).difference(sea), PAPER)
    a.put(C(750, 660, 205).intersection(sun).difference(sea), O)
    a.put(sea, B)
    a.put(dots(sea, 17, lambda x, y: max(0, (y - 900) / 640)), N)
    for i, (x, y, w) in enumerate([(210, 720, 130), (520, 745, 90), (980, 735, 150), (1230, 770, 90), (330, 800, 70), (1130, 830, 60)]):
        a.put(taper([(x + t * w, y + 7 * math.sin(t * 9 + i)) for t in np.linspace(-.5, .5, 20)], 2, 2, 11), PAPER)
    # seafloor ridge
    fl = Polygon([(100, 1600)] + [(x, 1430 + 34 * math.sin(x / 90) + 22 * math.sin(x / 37)) for x in range(100, 1401, 10)] + [(1400, 1600)]).intersection(sun)
    a.put(fl, N)
    # the boat
    hull = S("M95 960 C100 850 190 800 330 792 L1130 792 C1230 800 1330 850 1452 930 L1452 985 C1330 1050 1230 1110 1130 1122 L330 1122 C190 1118 100 1070 95 960 Z")
    sail = S("M470 800 L500 600 Q505 575 535 575 L760 575 Q800 575 815 610 L870 800 Z")
    plane = S("M560 660 L720 660 L700 705 L520 705 Z")
    a.put(U(R(600, 430, 22, 160), R(655, 480, 16, 110), R(600, 420, 62, 30, 10)), N, edge=8)
    a.put(C(662, 435, 9), PAPER)
    rud = U(P((1330, 860), (1405, 700), (1470, 700), (1450, 930)), P((1330, 1050), (1405, 1210), (1470, 1210), (1450, 985)))
    a.put(rud, O, 10)
    prop = U(*[T(C(0, 0, 16, 74), 1462, 957, .82, r, (0, 0)) for r in (12, 100)])
    a.put(prop, Y, 8)
    a.put(sail, B, 10); a.put(hull, N, 10)
    low = hull.intersection(box(0, 1010, 1600, 1200)); a.put(low, O)
    a.put(R(0, 1002, 1600, 9).intersection(hull), PAPER)
    a.put(dots(sail.intersection(box(690, 0, 900, 900)), 15, lambda x, y: (x - 680) / 190), N)
    a.put(plane, O, 9)
    a.put(taper(sm([(150, 905), (230, 838), (380, 822), (700, 820), (1050, 822), (1180, 838)], False), 3, 3, 15), B)
    a.put(taper([(220, 1085), (380, 1101), (700, 1104), (1050, 1101)], 3, 3, 11), Y)
    for x in range(230, 1290, 70):
        if not 820 < x < 1120: a.put(C(x, 975, 6), B)
    for x in (270, 380, 490): a.put(C(x, 905, 33), Y, 9, edge=9); a.put(taper([(x - 17, 912), (x - 6, 888)], 9, 6), PAPER)
    # the screen door, standing open
    hole = R(835, 806, 172, 292, 4); a.put(hole, B, 12, edge=8)
    a.put(P((835, 940), (880, 925), (930, 950), (980, 925), (1007, 940), (1007, 1098), (835, 1098)), PAPER)
    a.put(U(*[taper([(840 + t * 162, y + 7 * math.sin(t * 9 + y)) for t in np.linspace(0, 1, 20)], 3, 3, 9) for y in (980, 1020, 1060)]), B)
    d = P((1010, 800), (1190, 765), (1190, 1150), (1010, 1104))
    a.put(d, Y, 11, edge=9)
    f = lambda u, v: (1010 + 180 * u, (800 - 35 * u) + v * (304 + 81 * u))
    pane = lambda u0, v0, u1, v1: P(f(u0, v0), f(u1, v0), f(u1, v1), f(u0, v1))
    for q in (pane(.14, .06, .86, .46), pane(.14, .53, .86, .76)):
        a.put(q, PAPER)
        g = [line([f(u, 0), f(u, 1)], 3.4) for u in np.arange(.14, .87, .072)] + [line([f(0, v), f(1, v)], 3.4) for v in np.arange(.06, .8, .036)]
        a.put(U(*g).intersection(q), N); a.out(q, 8)
    a.put(pane(.14, .82, .86, .94), O, 7)
    a.put(C(*f(.93, .5), 9), N)
    # fish who found the door
    def fish(x, y, s, r, c, flip=False):
        z = lambda g: T(g, x, y, s, r, (0, 0), flip)
        a.put(z(P((62, 0), (118, -48), (102, 0), (118, 48))), c, 8, edge=6)
        a.put(z(S("M-85 0 C-55 -58 35 -58 80 0 C35 58 -55 58 -85 0 Z")), c, 8, edge=6)
        a.put(z(taper([(-28, -34), (-14, 0), (-28, 34)], 5, 5, 4)), N)
        a.put(z(C(-52, -10, 13)), PAPER); a.put(z(C(-54, -10, 7)), N)
        a.put(z(P((0, -10), (34, 0), (0, 16))), N)
    fish(918, 1010, .72, 0, O); fish(1060, 1235, .95, 24, Y); fish(1250, 1290, .7, 30, O); fish(860, 1300, .62, 34, PAPER)
    for x, y, r in [(150, 1200, 22), (195, 1150, 13), (170, 1110, 8), (1300, 1250, 16), (1330, 1200, 9), (420, 1240, 14), (455, 1205, 8), (640, 1290, 20), (680, 1240, 10)]:
        a.put(C(x, y, r).difference(C(x, y, r - 5)), PAPER)
    # words
    t1 = fit(text("SCREEN DOOR", "bungee", 200), 165, 1405, 130, 330); t1 = arch(t1, 70, 785, 620)
    a.put(extrude(t1, 0, 26).buffer(15, join_style="mitre", mitre_limit=2), N, edge=9)
    a.put(t1, Y)
    m = U(*[R(0, y, 1500, 3.6) for y in range(40, 360, 14)], *[R(x, 0, 3.6, 400) for x in range(100, 1400, 14)])
    a.put(m.intersection(t1.buffer(-7)), N)
    t2 = fit(text("SUBMARINE", "bungee", 200), 125, 1445, 1470, 1690)
    a.put(extrude(t2, 0, 28).buffer(16, join_style="mitre", mitre_limit=2), N, edge=12)
    a.put(t2, O); a.put(R(0, 1575, 1500, 11).intersection(t2), PAPER)
    return a, dict(name="Screen Door Submarine", front="a submarine with its screen door standing open and the fish already moving in, sun going down on the water, SCREEN DOOR in window mesh on top and SUBMARINE underneath", shirt="natural, white, light blue", bg="#f3ead8", tags=["submarine shirt", "screen door submarine", "funny navy shirt", "boat humor", "fishing gift"])


def coldsoup():
    B, R_, N, K_ = "#1f49cf", "#e8432e", "#18203c", "#f6a99a"
    a = Art(N, 8)
    a.put(C(750, 800, 520), R_)
    a.put(dots(C(750, 800, 520), 18, lambda x, y: max(0, (y - 860) / 520)), N)
    # far roofs
    def pagoda(x, y, s):
        for i in range(4):
            w = 190 - i * 34; yy = y - i * 92 * s
            a.put(P((x - w * .55 * s, yy), (x + w * .55 * s, yy), (x + w * .5 * s, yy - 60 * s), (x - w * .5 * s, yy - 60 * s)), PAPER, 6)
            for q in (-.3, 0, .3): a.put(R(x + q * w * s - 9 * s, yy - 40 * s, 18 * s, 40 * s), N)
            a.put(S(f"M{x - w * s} {yy - 50 * s} Q{x - w * .6 * s} {yy - 66 * s} {x - w * .42 * s} {yy - 104 * s} L{x + w * .42 * s} {yy - 104 * s} Q{x + w * .6 * s} {yy - 66 * s} {x + w * s} {yy - 50 * s} Z"), B, 6)
        a.put(R(x - 5 * s, y - 470 * s, 10 * s, 110 * s), N)
    pagoda(1125, 1010, 1.0)
    # torii
    for x in (345, 545): a.put(P((x - 17, 1020), (x + 17, 1020), (x + 12, 640), (x - 12, 640)), K_, 6)
    a.put(R(300, 690, 290, 26), K_, 6); a.put(S("M255 590 Q445 640 635 590 L622 640 Q445 672 268 640 Z"), K_, 6)
    # crowd, bits of paper people
    rng = np.random.default_rng(8)
    def foe(x, y, s, r, c):
        z = lambda g: T(g, x, y, s, r, (0, 0))
        a.put(z(P((-34, 60), (0, -34), (34, 60))), c, 6, edge=3); a.put(z(P((-10, -4), (-52, 26), (-8, 24))), c, 5); a.put(z(P((10, -4), (56, 6), (8, 24))), c, 5)
        a.put(z(C(0, -42, 17)), PAPER, 5); a.put(z(P((-34, -46), (0, -82), (34, -46))), N)
    row = [(x, 1075 + 34 * (i % 2) + 14 * math.sin(i * 2.2)) for i, x in enumerate(range(150, 1390, 62))]
    for i, (x, y) in enumerate(sorted(row, key=lambda q: q[1])): foe(x, y, .8, 0, [R_, K_, B, PAPER, R_][i % 5])
    # the slash: one enormous sweep
    th = np.linspace(math.radians(98), math.radians(347), 160)
    arc = [(750 + 640 * math.cos(q), 985 + 250 * math.sin(q) - 120 * math.cos(q)) for q in th]
    a.put(taper(arc, 2, 40, 150), PAPER); a.put(taper(arc, 2, 22, 122), B)
    in_ = [(750 + 640 * math.cos(q) * .985, 985 + 250 * math.sin(q) * .95 - 120 * math.cos(q)) for q in th]
    a.put(taper(in_, 1, 5, 44), PAPER)
    for k in (.88, 1.09): a.put(taper([(750 + 640 * k * math.cos(q), 985 + 250 * k * math.sin(q) - 120 * math.cos(q)) for q in th[40:150]], 1, 9, 5), N)
    for i in range(34):
        q = rng.uniform(math.radians(195), math.radians(400)); k = rng.uniform(1.0, 1.32)
        x, y = 750 + 640 * k * math.cos(q), 985 + 250 * k * math.sin(q) - 120 * math.cos(q) - rng.uniform(0, 130)
        if 60 < x < 1440 and y > 380:
            if i % 3 == 0: foe(x, y, rng.uniform(.55, .85), rng.uniform(40, 320), [R_, K_, PAPER][i % 9 // 3])
            else: s = rng.uniform(12, 30); a.put(T(P((-s, 0), (s * .2, -s), (s, s * .5)), x, y, 1, rng.uniform(0, 360)), [B, R_, N, K_][i % 4], edge=3)
    # the hero, folded like paper
    a.put(P((560, 1330), (600, 1080), (690, 960), (810, 960), (905, 1080), (950, 1330), (850, 1290), (755, 1345), (660, 1290)), B, 11, edge=13)
    a.put(P((690, 960), (750, 1120), (755, 1345), (660, 1290), (620, 1120)), N)
    a.put(P((750, 965), (712, 965), (752, 1080), (795, 965)), PAPER, 7)
    a.put(P((598, 1112), (906, 1088), (916, 1140), (592, 1164)), R_, 8); a.put(P((735, 1100), (800, 1094), (806, 1158), (741, 1164)), K_, 7)
    a.put(P((915, 1170), (935, 1290), (845, 1265), (850, 1170)), PAPER); a.put(U(*[line([(x, 1175), (x + 9, 1272)], 6) for x in (866, 886, 906)]), N)
    # sword arm and blade
    a.put(P((845, 985), (1010, 1010), (1042, 1085), (960, 1100), (850, 1070)), B, 10); a.put(C(1040, 1050, 27), K_, 8)
    a.put(P((1018, 1062), (1075, 1010), (1090, 1028), (1032, 1084)), N); a.put(T(R(-10, -34, 20, 68, 6), 1086, 1012, 1, -42), R_, 7)
    bl = taper(sm([(1094, 1006), (1190, 905), (1290, 770), (1362, 610)], False), 30, 5, 6); a.put(bl, PAPER, 8, edge=5)
    a.put(taper(sm([(1104, 1002), (1196, 903), (1292, 770)], False), 7, 2), B)
    # tray arm: the soup never moves
    a.put(P((660, 985), (520, 900), (452, 770), (508, 742), (590, 840), (715, 905)), B, 10); a.put(C(482, 748, 30), K_, 8)
    a.put(S("M300 716 L664 716 Q654 742 620 742 L344 742 Q310 742 300 716 Z"), N, edge=8)
    a.put(S("M352 600 L612 600 C606 670 560 712 482 712 C404 712 358 670 352 600 Z"), PAPER, 10, edge=8)
    a.put(S("M368 640 L596 640 L588 662 L376 662 Z"), B)
    a.put(C(482, 600, 130, 27), B, 9); a.put(U(P((440, 596), (468, 580), (478, 602)), P((510, 604), (540, 588), (548, 606))), PAPER)
    ice = U(P((452, 548), (496, 536), (508, 590), (460, 600))); a.put(ice, PAPER, 8); a.put(line([(464, 560), (470, 584)], 5), B)
    for x, y in ((400, 520), (482, 476), (560, 520)):
        a.put(U(*[line([(x - 24 * math.cos(q), y - 24 * math.sin(q)), (x + 24 * math.cos(q), y + 24 * math.sin(q))], 7) for q in (0, math.pi / 3, 2 * math.pi / 3)]), B, edge=6)
    # head and hat
    a.put(P((700, 900), (800, 900), (790, 968), (750, 992), (710, 968)), K_, 9)
    a.put(U(line([(722, 925), (742, 930)], 8), line([(762, 930), (784, 925)], 8)), N)
    a.put(P((560, 905), (750, 760), (944, 905), (750, 938)), K_, 11, edge=11); a.put(P((750, 760), (944, 905), (750, 938)), PAPER)
    a.out(P((560, 905), (750, 760), (944, 905), (750, 938)), 11); a.put(U(*[line([(750, 768), (x, 926 - abs(x - 750) * .1)], 5) for x in (640, 695, 805, 862)]), N)
    # title card
    card = P((205, 1420), (1310, 1360), (1340, 1660), (180, 1735)); a.put(T(card, 18, 20), R_, edge=4); a.put(card, PAPER, 12)
    t = fit(text("COLD SOUP", "playfair", 200), 262, 1262, 1455, 1650); t = warp(t, lambda x, y: (x, y - (x - 262) * .058 + 12))
    a.put(t, B)
    return a, dict(name="Cold Soup", front="a swordsman in a straw hat clearing the whole crowd with one swing while the bowl of soup in his other hand never spills, over a huge red sun, with COLD SOUP on a paper card", shirt="white, natural, light grey", bg="#f5f0e4", tags=["samurai shirt", "samurai soup", "ramen shirt", "sword shirt", "japanese style tee"])


def coffee():
    N, C_, O, Y = "#2a1a14", "#8a4b26", "#d8372a", "#f0a93a"
    a = Art(N, 10)
    ff = "alfa"
    # mug left
    mug = S("M250 470 L700 470 L672 850 Q666 890 620 890 L330 890 Q284 890 278 850 Z")
    a.put(S("M262 560 C120 540 90 760 282 780 L278 724 C190 720 190 610 266 618 Z"), O, 11)
    a.put(mug, O, 12); a.put(dots(mug.intersection(box(520, 480, 710, 900)), 17, lambda x, y: (x - 510) / 190), N)
    a.put(taper([(312, 530), (330, 800)], 16, 10), PAPER)
    a.put(C(475, 470, 225, 48), PAPER, 12); a.put(C(475, 474, 196, 35), C_, 8); a.put(taper([(330, 474), (400, 492), (500, 497)], 3, 3, 8), Y)
    br = text("{ }", "jetbrains", 280, 470, 760); a.put(br, PAPER)
    for i, x in enumerate((370, 470, 570)):
        s = sm([(x, 410), (x - 40, 350), (x + 34, 290), (x - 22, 225), (x + 20, 165)], False); a.put(taper(s, 5, 3, 26), N)
    # the crust, all that is left of the slice
    out = sm([(830, 560), (875, 480), (985, 445), (1110, 455), (1240, 500), (1330, 585), (1368, 700), (1340, 790), (1262, 812), (1200, 760), (1150, 690), (1060, 640), (960, 640), (880, 640)])
    a.put(out, Y, 12, edge=6)
    a.put(taper(sm([(872, 575), (930, 505), (1060, 490), (1200, 535), (1290, 625), (1312, 730)], False), 8, 8, 30), C_)
    a.put(U(C(960, 560, 14), C(1050, 545, 9), C(1130, 575, 17), C(1215, 640, 12), C(1262, 700, 16), C(1010, 590, 8), C(1180, 610, 7)), C_)
    bite = sm([(890, 642), (960, 644), (1060, 646), (1150, 698), (1205, 766), (1248, 806), (1222, 850), (1170, 806), (1130, 822), (1100, 762), (1050, 770), (1030, 706), (975, 722), (950, 680), (905, 690)])
    a.put(bite, O, 10); a.put(U(*[C(x, y, r) for x, y, r in ((985, 684, 13), (1070, 712, 16), (1150, 775, 12))]), Y)
    a.put(U(*[P((x, y), (x + s, y + s * .4), (x + s * .3, y + s)) for x, y, s in ((900, 860, 26), (1010, 830, 18), (1090, 880, 24), (1240, 890, 20), (960, 920, 14), (1170, 930, 14))]), C_)
    a.put(rays(1100, 640, 330, 400, 26, .32, .06).intersection(box(700, 180, 1410, 560)).difference(out.buffer(26)), N)
    a.put(R(150, 960, 1240, 14), N); a.put(R(150, 984, 1240, 6), N)
    def ln_(s, x0, x1, y0, y1, c, e=17):
        t = fit(text(s, ff, 200, track=.045), x0, x1, y0, y1); a.put(extrude(t, e, e), N, edge=7); a.put(t.buffer(3), c); return t
    ln_("COFFEE'S", 150, 1390, 1030, 1200, C_); a.put(fit(text("FOR", "oswald", 200), 150, 300, 1262, 1350), N)
    ln_("CODERS", 350, 1390, 1240, 1370, O)
    a.put(R(150, 1420, 1240, 10), N)
    ln_("CRUST", 150, 930, 1462, 1592, Y); a.put(fit(text("IS FOR", "oswald", 200), 1010, 1390, 1482, 1592), N)
    ln_("CLOSERS", 150, 1390, 1632, 1772, O)
    return a, dict(name="Coffee's For Coders, Crust Is For Closers", front="a steaming mug of coffee next to a bitten pizza crust over the words COFFEE'S FOR CODERS, CRUST IS FOR CLOSERS", shirt="white, natural, light yellow", bg="#f7efdf", tags=["coffee shirt", "coder shirt", "pizza crust shirt", "programmer gift", "funny sales shirt"])
