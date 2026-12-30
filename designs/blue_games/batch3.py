"""BLUE PHONE EDIT: game shirts, working up from the bottom of the list."""
from kit import *


def madness():
    N, R_, Y, G = "#1f1d2b", "#e23a24", "#f7b52f", "#3c8c46"
    a = Art(N, 11)
    # tickets on the rail
    a.put(R(110, 118, 1280, 34, 12), N)
    rng = np.random.default_rng(2)
    for i, (x, h, r) in enumerate(((170, 250, -3), (395, 200, 4), (985, 215, -5), (1210, 260, 4))):
        z = lambda g: T(g, x, 134, 1, r)
        tk = Polygon([(0, 0), (160, 0), (160, h)] + [(160 - k * 20, h + (16 if k % 2 else 0)) for k in range(1, 8)] + [(0, h)])
        a.put(z(tk), PAPER, 9, edge=8)
        for k in range(int((h - 60) / 34)): a.put(z(R(22, 44 + k * 34, [104, 70, 90, 50, 84][(k + i) % 5], 10)), N); a.put(z(C(140, 49 + k * 34, 8)), [R_, G, Y][(k + i) % 3])
    # fire
    def flame(p, c, e=0): a.put(sm(p, n=10), c, 10 if e else None, edge=e)
    def tongue(x, y, w, h, lean, c, k=None):
        q = [(x - w, y), (x - w * .95, y - h * .34), (x - w * .35 + lean * .3, y - h * .62), (x + lean, y - h), (x + w * .28 + lean * .5, y - h * .66), (x + w * .95, y - h * .36), (x + w, y)]
        a.put(U(sm(q[:4] + [(x + lean + 1, y - h + 4)] + q[4:], n=12, t=.4)), c, k, edge=0)
    big = [(262, 1235, 62, 330, -46), (1238, 1235, 62, 330, 46), (352, 1262, 88, 385, -38), (1148, 1262, 88, 385, 38), (470, 1270, 95, 330, -10), (1030, 1270, 95, 330, 10), (600, 1275, 95, 300, 0), (750, 1275, 95, 300, 0), (900, 1275, 95, 300, 0)]
    for g in big: tongue(*g, R_, 20)
    for g in big: tongue(*g, R_)
    a.put(R(300, 1170, 900, 110), R_)
    for x, y, w, h, l in [(280, 1245, 34, 180, -22), (1220, 1245, 34, 180, 22), (372, 1275, 56, 250, -22), (1128, 1275, 56, 250, 22), (500, 1290, 66, 190, 0), (1000, 1290, 66, 190, 0), (630, 1290, 66, 160, 0), (750, 1290, 66, 150, 0), (870, 1290, 66, 160, 0)]: tongue(x, y, w, h, l, Y)
    # wok
    wok = S("M330 850 L1170 850 C1150 1010 1000 1120 750 1120 C500 1120 350 1010 330 850 Z")
    a.put(S("M1140 846 L1420 762 Q1462 752 1470 786 Q1474 816 1440 828 L1150 910 Z"), R_, 11, edge=9); a.put(C(1430, 792, 11), PAPER, 7)
    a.put(S("M336 850 L262 836 Q236 800 262 776 L330 800 Z"), N, edge=8)
    a.put(wok, N, edge=9); a.put(dots(wok.intersection(box(330, 990, 1170, 1130)), 17, lambda x, y: (y - 980) / 200), R_)
    a.put(taper(sm([(388, 905), (440, 1000), (560, 1066)], False), 5, 5, 20), PAPER)
    a.put(C(750, 850, 432, 66), R_, 11); a.put(C(750, 856, 385, 46), N)
    # noodles going up and coming back down
    def noodle(p, w=30):
        q = sm(p, False, 16); a.put(line(q, w + 20), N); a.put(line(q, w), Y); a.put(taper([(x - 4, y - 5) for x, y in q[6:-6]], 2, 2, 7), PAPER)
    noodle([(470, 858), (430, 700), (520, 560), (640, 600), (620, 730), (520, 720), (540, 600), (690, 500), (800, 560)])
    noodle([(1010, 862), (1060, 720), (1000, 590), (880, 600), (880, 720), (980, 740), (1020, 640), (900, 480), (770, 470)])
    noodle([(610, 862), (640, 760), (740, 690), (830, 740), (790, 820), (700, 800), (720, 660), (830, 560), (850, 420), (740, 370), (650, 440), (700, 560)])
    noodle([(860, 864), (930, 800), (900, 700), (780, 640)])
    a.put(C(750, 856, 385, 46).intersection(box(0, 858, 1500, 1000)).difference(C(750, 846, 385, 40)), N)
    noodle([(500, 868), (620, 892), (760, 860), (880, 894), (1010, 868)], 26)
    def brocc(x, y, s, r):
        z = lambda g: T(g, x, y, s, r); a.put(z(S("M-16 0 L16 0 L24 70 L-24 70 Z")), G, 9, edge=7); a.put(z(U(C(-40, -10, 32), C(40, -10, 32), C(0, -36, 40), C(-18, 6, 26), C(20, 6, 26))), G, 10, edge=7)
        for q in ((-36, -18), (0, -46), (36, -18), (4, -10)): a.put(z(taper(sm([(q[0] - 12, q[1] + 6), (q[0], q[1] - 6), (q[0] + 12, q[1] + 6)], False), 6, 6)), N)
    def carrot(x, y, s, r): z = lambda g: T(g, x, y, s, r); a.put(z(C(0, 0, 40, 30)), R_, 9, edge=7); a.put(z(C(0, 0, 18, 12)), Y)
    def nut(x, y, s, r): z = lambda g: T(g, x, y, s, r); a.put(z(S("M0 -44 C34 -20 38 40 0 46 C-38 40 -34 -20 0 -44 Z")), Y, 9, edge=7); a.put(z(U(line([(0, -26), (0, 30)], 6), line([(-14, -4), (-12, 26)], 6), line([(14, -4), (12, 26)], 6))), N)
    brocc(370, 560, 1.05, -28); brocc(1160, 600, .95, 32); carrot(560, 440, 1, 20); carrot(990, 420, .85, -30); carrot(265, 690, .8, 40); carrot(1255, 745 - 60, .8, 0); nut(450, 420, .8, -40); nut(1105, 470, .8, 30); nut(300, 470, .65, 60); nut(1235, 520, .7, -20)
    # ribbon
    def bow(x, y): return x, y + 60 * ((x - 750) / 700) ** 2 - 20
    for s in (1, -1):
        t = P(*[(750 + s * q[0], q[1]) for q in ((560, 1330), (715, 1330), (670, 1430), (715, 1530), (560, 1530))]); a.put(warp(t, bow), R_, 11, edge=10); a.put(warp(P(*[(750 + s * q[0], q[1]) for q in ((560, 1530), (600, 1530), (600, 1480))]), bow), N)
    band = warp(R(150, 1290, 1200, 200), bow); a.put(band, R_, 12, edge=10)
    t = warp(fit(text("WELCOME TO THE", "bowlby", 200, track=.02), 215, 1285, 1328, 1450), bow); a.put(T(t, 7, 8), N); a.put(t, PAPER)
    t = fit(text("MADNESS", "bowlby", 200, track=.03), 120, 1380, 1520, 1740); t = warp(t, lambda x, y: (x, y + 22 * math.sin((x - 120) / 1260 * math.pi * 7) * .55 + 24))
    a.put(extrude(t, 14, 20).buffer(14, join_style="mitre", mitre_limit=2), N, edge=11); a.put(t, Y); a.put(dots(t.intersection(box(0, 1660, 1500, 1800)), 15, lambda x, y: min(.75, (y - 1640) / 130)), R_)
    return a, dict(name="Welcome to the Madness", front="a flaming wok with noodles, broccoli and carrots flying out of it under a rail of order tickets, WELCOME TO THE on a red ribbon and a shaky MADNESS below", shirt="white, natural, light grey", bg="#f6f0e2", tags=["chef shirt", "line cook shirt", "kitchen humor", "noodle shirt", "restaurant worker gift"])


def topowars():
    N, B, R_, G = "#17293a", "#2674c8", "#e2452d", "#8fae5d"
    a = Art(N, 9)
    from skimage import measure
    from scipy.ndimage import gaussian_filter
    disc = C(750, 740, 640); r_ = 4; w = int(1320 / r_)
    rng = np.random.default_rng(27); yy, xx = np.mgrid[0:w, 0:w] * r_
    z = gaussian_filter(rng.standard_normal((w, w)), 26); z = z / z.std() * .42 + gaussian_filter(rng.standard_normal((w, w)), 9) * 1.1
    for px_, py_, h, s in ((900, 420, 2.6, 215), (380, 830, 1.9, 190), (1010, 900, 1.2, 150)): z += h * np.exp(-((xx - px_) ** 2 + (yy - py_) ** 2) / 2 / s ** 2)
    rv = 560 + 210 * np.sin(yy / 260 + .4) + 60 * np.sin(yy / 90); z -= 1.5 * np.exp(-((xx - rv) / 95) ** 2)
    z = np.pad(z, 1, constant_values=-9); pos = lambda q: [(90 + (x - 1) * r_, 80 + (y - 1) * r_) for y, x in q]
    lvl = lambda v: rings_fast([pos(q) for q in measure.find_contours(z, v) if len(q) > 24]).intersection(disc)
    a.put(disc, B)
    a.put(lvl(-.72), PAPER); a.put(lvl(.45), G); 
    hi = lvl(1.5); a.put(hi, PAPER); a.put(dots(lvl(.45).difference(hi), 15, lambda x, y: .2), N)
    for i, v in enumerate(np.arange(-.72, 3.4, .23)):
        c = lvl(v)
        if not c.is_empty: a.put(unary_union([p.boundary for p in polys(c)]).buffer(5.2 if i % 4 == 0 else 2.6).intersection(disc.buffer(-6)), N)
    # map grid and roads
    road = sm([(150, 560), (330, 600), (500, 560), (640, 640), (820, 690), (980, 660), (1180, 720), (1390, 700)], False); a.put(line(road, 26).intersection(disc), N); a.put(line(road, 13).intersection(disc), PAPER)
    ring = C(750, 740, 668).difference(C(750, 740, 634)); a.put(ring, N)
    for i in range(72):
        if i % 2: q = 2 * math.pi * i / 72; a.put(line([(750 + 640 * math.cos(q), 740 + 640 * math.sin(q)), (750 + 662 * math.cos(q), 740 + 662 * math.sin(q))], 7), PAPER)
    # advance arrows
    def arrow(p, c):
        q = sm(p, False, 14); (x0, y0), (x1, y1) = q[-5], q[-1]; d = math.atan2(y1 - y0, x1 - x0)
        hd = T(P((74, 0), (-34, -62), (-12, 0), (-34, 62)), x1, y1, 1, math.degrees(d)); g = U(taper(q, 16, 48), hd); a.put(g.buffer(9), N, edge=7); a.put(g, c)
    arrow([(360, 1080), (420, 930), (560, 820), (740, 790), (870, 700)], B); arrow([(520, 1200), (760, 1180), (960, 1060), (1060, 860)], B)
    arrow([(1120, 330), (1230, 470), (1240, 600)], R_)
    # soldiers
    def man(x, y, s, c, flip=False):
        z_ = lambda g: T(g, x, y, s, 0, (0, 0), flip)
        a.put(z_(C(0, 116, 70, 18)), N, edge=8)
        b = U(P((-34, 116), (-30, 30), (-36, -36), (34, -36), (30, 30), (36, 116), (6, 116), (0, 50), (-8, 116)), P((-30, -30), (-62, 24), (-40, 34), (-10, 0)), P((20, -30), (76, -10), (66, 14), (14, 6)))
        a.put(z_(b), c, 9, edge=8); a.put(z_(C(0, -62, 25)), PAPER, 8); a.put(z_(S("M-36 -64 C-36 -106 36 -106 36 -64 L44 -58 L-40 -58 Z")), c, 9)
        a.put(z_(P((20, -18), (132, -34), (133, -22), (62, 0), (30, 6))), N); a.put(z_(R(-32, 20, 62, 13)), N)
    man(330, 1010, 1.1, B); man(480, 1130, .95, B); man(1255, 585, 1.0, R_, True); man(1120, 800, .85, R_, True)
    # flags on the two commanders
    def flag(x, y, s, c, flip=False):
        z_ = lambda g: T(g, x, y, s, 0, (0, 0), flip); a.put(z_(R(-7, -230, 14, 240, 6)), N, edge=7); a.put(z_(S("M7 -226 C60 -262 110 -186 176 -222 L160 -168 L176 -112 C110 -78 60 -150 7 -116 Z")), c, 10, edge=7)
        st = P(*[(78 + (38 if i % 2 == 0 else 16) * math.sin(i * math.pi / 5), -168 - (38 if i % 2 == 0 else 16) * math.cos(i * math.pi / 5)) for i in range(10)]); a.put(z_(st), PAPER)
    flag(1000, 490, 1.25, R_); flag(465, 850, 1.05, B, True)
    # words
    def w_(s, x0, x1, y0, y1, c):
        t = fit(text(s, "black-ops", 200, track=.02), x0, x1, y0, y1); a.put(extrude(t, 0, 24).buffer(16, join_style="mitre", mitre_limit=2), N, edge=12); a.put(t, c); return t
    t = w_("TOPO WARS", 70, 1430, 1420, 1680, PAPER)
    f = lambda k: [(x, 1550 + k + 38 * math.sin(x / 105) + 15 * math.sin(x / 41 + 1)) for x in range(40, 1460, 6)]
    lo = Polygon(f(0) + [(1460, 1800), (40, 1800)]).buffer(0); a.put(lo.intersection(t), R_)
    for k in range(-120, 0, 30): a.put(LineString(f(k)).buffer(3.2).intersection(t), N)
    for k in range(34, 160, 34): a.put(LineString(f(k)).buffer(3.6).intersection(t), PAPER)
    return a, dict(name="Topo Wars", front="blue and red armies fighting over a real looking contour map with two peaks, a river and a road, flags on both commanders, TOPO WARS underneath with contour lines running through the letters", shirt="natural, white, light grey", bg="#f1ead6", tags=["map shirt", "topographic map shirt", "strategy game shirt", "wargamer gift", "cartography shirt"])


def tanks():
    N, G, Y, B = "#17202c", "#6fc243", "#fcc632", "#1d6fe0"
    a = Art(N, 11)
    a.put(R(70, 330, 1360, 960, 40), B, 12)
    fr = R(76, 336, 1348, 948, 34)
    a.put(dots(fr.intersection(box(70, 640, 1430, 1000)), 19, lambda x, y: (y - 620) / 330), PAPER)
    # the sun, off duty
    a.put(rays(1130, 560, 120, 215, 16, .55), Y, 9, edge=6); a.put(C(1130, 560, 132), Y, 11)
    a.put(U(R(1040, 520, 78, 50, 16), R(1142, 520, 78, 50, 16), R(1030, 520, 200, 13)), N); a.put(U(line([(1056, 556), (1078, 534)], 8), line([(1158, 556), (1180, 534)], 8)), PAPER)
    a.put(taper(sm([(1080, 610), (1130, 644), (1184, 606)], False), 10, 10), N)
    for x, y, s in ((210, 470, 1.1), (620, 420, .8)):
        c = U(C(0, 0, 44), C(62, -26, 56), C(130, 0, 44), R(-30, 4, 190, 38, 18)); a.put(T(c, x, y, s), PAPER, 9)
    a.put(P((880, 1010), (930, 760), (1340, 760), (1400, 1010)).intersection(fr), PAPER, 10); a.put(U(R(890, 830, 520, 8), R(890, 915, 520, 8)).intersection(P((880, 1010), (930, 760), (1340, 760), (1400, 1010))), N)
    grd = box(76, 1010, 1424, 1284).intersection(fr); a.put(grd, Y); a.put(R(76, 1004, 1348, 12), N); a.put(dots(grd, 19, lambda x, y: max(0, (y - 1110) / 300)), N)
    # sign from the game
    a.put(R(136, 760, 20, 280), N); a.put(R(300, 760, 20, 280), N); a.put(T(R(92, 640, 278, 128, 8), 0, 0, 1, -4, (230, 700)), PAPER, 11, edge=8)
    for s_, y0, y1 in (("LAST GAS", 662, 702), ("EVER", 712, 752)): a.put(T(fit(text(s_, "bangers", 100, track=.05), 116 if s_ != "EVER" else 172, 346 if s_ != "EVER" else 290, y0, y1), 0, 0, 1, -4, (230, 700)), N)
    # zombies
    def zed(x, y, s, sh, flip=True, arm=0, mouth=1):
        z = lambda g: T(g, x, y, s, 0, (0, 0), flip)
        a.put(z(U(R(-46, 150, 38, 110, 6), R(8, 150, 38, 110, 6))), N, edge=8); a.put(z(U(R(-54, 246, 56, 24, 10), R(6, 246, 60, 24, 10))), PAPER, 8)
        a.put(z(R(-56, 30, 112, 138, 18)), sh, 10, edge=8); a.put(z(P((-56, 150), (-30, 172), (-14, 146), (12, 176), (30, 148), (56, 168), (56, 190), (-56, 190))), sh, 0)
        for dy in (0, 44): a.put(z(T(U(R(30, 52 + dy, 118, 30, 13)), 0, 0, 1, arm - dy * .2, (30, 60))), G, 9, edge=6)
        hd = S("M-66 -22 C-70 -96 -30 -118 4 -118 C50 -118 74 -84 70 -20 C68 24 40 44 4 44 C-34 44 -62 22 -66 -22 Z"); a.put(z(hd), G, 11, edge=9)
        a.put(z(C(-12, -38, 25)), PAPER, 8); a.put(z(C(42, -42, 18)), PAPER, 8); a.put(z(C(-6, -34, 8)), N); a.put(z(C(46, -46, 6)), N)
        a.put(z(R(-20, -2, 70, 26, 8)), N); a.put(z(U(P((-10, -2), (6, -2), (-2, 13)), P((26, 24), (42, 24), (34, 8)))), PAPER)
        a.put(z(U(line([(-40, -92), (-14, -76)], 7), line([(-34, -74), (-20, -94)], 6))), N)
        a.put(z(U(P((-46, -92), (-60, -130), (-22, -112)), P((-14, -112), (-6, -146), (14, -114)))), N)
    zed(1370, 960, .72, B); zed(1220, 940, .78, PAPER, arm=-14); zed(1040, 960, .85, Y, arm=-6); zed(1300, 1010, 1.0, PAPER, arm=-22); zed(1110, 1020, 1.08, B, arm=-12)
    # tank
    sh_ = S("M150 1130 L190 1010 L700 1010 L770 1080 L752 1130 Z")
    a.put(S("M640 905 L940 868 L946 916 L650 962 Z"), G, 12, edge=10); a.put(P((920, 852), (985, 842), (994, 926), (930, 934)), Y, 11, edge=8)
    a.put(S("M290 1014 C290 900 340 856 440 850 L570 850 C650 856 690 910 696 1014 Z"), G, 12, edge=10)
    a.put(dots(S("M290 1014 C290 900 340 856 440 850 L570 850 C650 856 690 910 696 1014 Z").intersection(box(280, 930, 700, 1020)), 15, lambda x, y: (y - 920) / 150), N)
    a.put(sh_, G, 12, edge=10); a.put(R(196, 1056, 540, 22), B, 7)
    st = lambda x, y, r: P(*[(x + (r if i % 2 == 0 else r * .42) * math.sin(i * math.pi / 5), y - (r if i % 2 == 0 else r * .42) * math.cos(i * math.pi / 5)) for i in range(10)])
    a.put(st(430, 940, 46), PAPER, 8)
    a.put(S("M120 1190 C110 1130 150 1112 200 1112 L720 1112 C780 1112 812 1138 800 1190 C790 1236 740 1250 690 1250 L230 1250 C170 1250 130 1236 120 1190 Z"), N, edge=10)
    for x in (212, 330, 448, 566, 690): a.put(C(x, 1182, 43), Y, 0); a.put(C(x, 1182, 18), N)
    # driver out of the hatch
    a.put(R(390, 800, 190, 56, 16), G, 11, edge=8)
    a.put(C(484, 730, 78), G, 11, edge=9); a.put(S("M402 724 C398 640 440 622 486 622 C536 622 570 650 566 716 L604 722 Q606 742 584 742 L404 738 Z"), B, 11); a.put(st(486, 676, 23), Y)
    a.put(C(462, 756, 19), PAPER, 7); a.put(C(520, 756, 19), PAPER, 7); a.put(C(468, 757, 7), N); a.put(C(526, 757, 7), N); a.put(taper(sm([(456, 785), (490, 800), (528, 783)], False), 8, 8), N)
    # shot
    a.put(rays(1000, 878, 20, 95, 9, .8, .2).intersection(box(1000, 700, 1200, 1000)), Y, 9, edge=6); sh2 = S("M860 0"); 
    # words
    def w_(s, x0, x1, y0, y1, c, k):
        t = fit(text(s, "bangers", 200, track=.03), x0, x1, y0, y1); t = warp(t, lambda x, y: (x, y - (x - 750) * k)); a.put(extrude(t, 14, 18).buffer(17, join_style="mitre", mitre_limit=2), N, edge=12); a.put(t, c)
    w_("TANKS", 300, 1200, 90, 330, Y, .06)
    w_("& ZOMBIES", 110, 1390, 1360, 1640, G, .06)
    return a, dict(name="Tanks & Zombies", front="a little green tank with its driver popped out of the hatch firing on a crowd of zombies in the desert, the sun watching in sunglasses, a sign that says LAST GAS EVER, TANKS on top and & ZOMBIES underneath", shirt="white, light blue, natural", bg="#eef3f6", tags=["zombie shirt", "tank shirt", "cartoon zombie", "retro arcade shirt", "apocalypse shirt"])


def pixeltown():
    N, G, T_, R_ = "#33241a", "#5aa53f", "#d9a05b", "#d9482f"
    B = "#2f7fc9"; a = Art(N, 8); n = 46; px = 27.5; x0, y0 = 750 - n * px / 2, 90
    rng = np.random.default_rng(6); m = np.full((n, n), "", object)
    def inside(i, j):
        x = (i + .5 - n / 2) / (n / 2) * 1.22; y = -((j + .5) / n * 2.42 - 1.25); return (x * x + y * y - 1) ** 3 - x * x * y ** 3 < 0
    H_ = np.array([[inside(i, j) for i in range(n)] for j in range(n)]); m[H_] = "g"
    # river
    for j in range(n):
        c = int(33 + 3.4 * math.sin(j / 4.3) - j * .14)
        for i in range(c, c + 3):
            if 0 <= i < n and H_[j, i]: m[j, i] = "w"
    ro = [13, 27]; co = [10, 22, 37]
    vr = [7, 14, 20, 30]
    for j in vr:
        for i in range(n):
            if H_[j, i]: m[j, i] = "b" if m[j, i] == "w" else "r"
    for i in (8, 15, 22, 39):
        for j in range(n):
            if H_[j, i] and m[j, i] != "w": m[j, i] = "r"
    def free(i, j, w, h): return j + h <= n and i + w <= n and all(m[y, x] == "g" for y in range(j, j + h) for x in range(i, i + w))
    houses, fields, trees = [], [], []
    for _ in range(420):
        i, j = rng.integers(0, n - 4, 2); w, h = rng.integers(2, 4), 2
        near = any(0 <= j + dy < n and 0 <= i + dx < n and m[j + dy, i + dx] == "r" for dy in (-1, h) for dx in range(w)) or any(0 <= i + dx < n and m[min(j + dy, n - 1), i + dx] == "r" for dx in (-1, w) for dy in range(h))
        if near and free(i, j, w, h) and len(houses) < 62: m[j:j + h, i:i + w] = "h"; houses.append((i, j, w, h))
    for _ in range(300):
        i, j = rng.integers(0, n - 6, 2); w, h = rng.integers(4, 6), rng.integers(3, 5)
        if free(i, j, w, h) and len(fields) < 15: m[j:j + h, i:i + w] = "f"; fields.append((i, j, w, h))
    q = lambda i, j, w=1, h=1: box(x0 + i * px, y0 + j * px, x0 + (i + w) * px, y0 + (j + h) * px)
    cells = lambda k: unary_union([q(i, j).buffer(.2, join_style="mitre") for j in range(n) for i in range(n) if m[j, i] in k])
    land = cells(["g", "w", "r", "b", "h", "f"]); a.put(land.buffer(px * .75, join_style="mitre"), N); a.put(T(land.buffer(px * .75, join_style="mitre"), 0, px * 1.3), N); a.put(land, G)
    a.put(cells(["w"]), B); a.put(unary_union([box(x0 + i * px + 5, y0 + j * px + 11, x0 + i * px + 20, y0 + j * px + 16) for j in range(n) for i in range(n) if m[j, i] == "w" and (i * 3 + j * 5) % 7 == 0]), PAPER)
    a.put(cells(["r", "b"]), PAPER)
    rd = [box(x0 + i * px + 9, y0 + j * px + 11.5, x0 + i * px + 18.5, y0 + j * px + 16) for j in vr for i in range(n) if m[j, i] in ("r", "b") and i % 2 == 0]
    rd += [box(x0 + i * px + 11.5, y0 + j * px + 9, x0 + i * px + 16, y0 + j * px + 18.5) for i in (8, 15, 22, 39) for j in range(n) if m[j, i] == "r" and j % 2 == 0 and j not in vr]; a.put(unary_union(rd), T_)
    for k, (i, j, w, h) in enumerate(fields):
        a.put(q(i, j, w, h), T_)
        a.put(unary_union([box(x0 + i * px + 5, y0 + (j + t) * px + 3, x0 + (i + w) * px - 5, y0 + (j + t) * px + 9) for t in np.arange(.12, h - .1, .5)]), [N, G, PAPER][k % 3])
    for k, (i, j, w, h) in enumerate(houses):
        c = [R_, R_, B, T_, PAPER][k % 5]; a.put(T(q(i, j, w, h).buffer(-3), 5, 6), N); b = q(i, j, w, h).buffer(-4, join_style="mitre"); a.put(b, c, 5)
        cx, cy = x0 + (i + w / 2) * px, y0 + (j + h / 2) * px; a.put(R(x0 + i * px + 5, cy - 2.4, w * px - 10, 4.8), N); a.put(R(x0 + i * px + 12, y0 + j * px + 10, 9, 9), PAPER if c != PAPER else R_)
    for j in range(n):
        for i in range(n):
            if m[j, i] == "g" and rng.random() < .5:
                cx, cy = x0 + (i + .5) * px, y0 + (j + .5) * px; s = 9.5; a.put(box(cx - s, cy - s + 3, cx + s, cy + s + 3), N); a.put(box(cx - s + 3.6, cy - s + 1, cx + s - 6, cy + s - 5), G)
    # traffic
    for k in range(26):
        opts = [(i, j) for j in vr for i in range(n) if m[j, i] in ("r", "b") and i % 3 == 1]; i, j = opts[rng.integers(len(opts))]
        cx, cy = x0 + (i + .5) * px, y0 + (j + .5) * px; a.put(box(cx - 13, cy - 8, cx + 13, cy + 8), N); a.put(box(cx - 9.5, cy - 4.6, cx + 9.5, cy + 4.6), [R_, B, T_][k % 3])
    def w_(s, x_0, x_1, y_0, y_1, c, u):
        t = fit(text(s, "press", 80), x_0, x_1, y_0, y_1).buffer(1.2, join_style="mitre"); g = t.buffer(u, join_style="mitre"); a.put(U(g, T(g, 0, u * 1.6)).buffer(9, join_style="mitre").buffer(-9, join_style="mitre"), N, edge=10); a.put(t, c)
    w_("TOPDOWN", 200, 1300, 1400, 1525, R_, 17); w_("PIXELTOWN", 60, 1440, 1610, 1748, T_, 17)
    return a, dict(name="Topdown Pixeltown", front="a whole pixel town seen from above in the shape of a heart, with farms, roads, traffic, rooftops and a river, TOPDOWN PIXELTOWN underneath in pixel letters", shirt="natural, white, light blue", bg="#f2ead9", tags=["pixel art shirt", "city builder shirt", "heart town shirt", "retro gamer gift", "cozy game shirt"])
