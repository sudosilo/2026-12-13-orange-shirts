"""BLUE PHONE EDIT: game shirts, second half of the first batch."""
from kit import *


def boaty():
    N, R_, E_, Y = "#10303e", "#e6432c", "#17909a", "#f6b93b"
    a = Art(N, 10)
    a.put(C(750, 760, 560), Y); a.put(rays(750, 760, 250, 900, 26, .5, .06).intersection(C(750, 760, 560)), PAPER)
    a.put(C(750, 760, 250), Y)
    # clouds
    for x, y, s in ((300, 560, 1), (1230, 640, .8)):
        c = U(C(0, 0, 60), C(70, -32, 72), C(150, -8, 60), C(210, 14, 40), R(-30, 10, 250, 46, 20)); a.put(T(c, x - 100, y, s), PAPER, 9)
    # the wave that did it
    def wave(ph, y0, amp, ink, w=10):
        p = [(x, y0 + amp * math.sin(x / 118 + ph) + amp * .35 * math.sin(x / 51 + ph * 2)) for x in range(70, 1432, 8)]
        return Polygon(p + [(1431, 1420), (70, 1420)]).buffer(0)
    a.put(wave(.6, 1130, 34, E_), E_, 10)
    big = S("M70 1420 L70 1260 C230 1250 330 1180 420 1080 C520 965 640 930 770 960 C880 990 930 1075 905 1130 C880 1090 830 1075 790 1100 C740 1140 770 1230 880 1262 C1040 1300 1220 1240 1431 1270 L1431 1420 Z")
    a.put(big, E_, 11, edge=9)
    a.put(dots(big.intersection(box(60, 1080, 1440, 1430)), 17, lambda x, y: max(0, (y - 1130) / 330)), N)
    foam = S("M400 1105 C520 965 640 922 775 950 C892 978 952 1080 905 1140 C895 1095 850 1062 800 1084 C770 1040 700 1030 640 1062 C600 1040 540 1060 510 1100 C470 1085 430 1090 400 1105 Z")
    a.put(foam, PAPER, 10)
    for q in ((470, 1150, 300, 1290), (600, 1110, 470, 1330), (720, 1130, 690, 1340)):
        a.put(taper(sm([(q[0], q[1]), ((q[0] + q[2]) / 2 + 20, (q[1] + q[3]) / 2), (q[2], q[3])], False), 3, 3, 16), PAPER)
    rng = np.random.default_rng(4)
    for i in range(30):
        q = rng.uniform(-2.9, -.2); r = rng.uniform(150, 420); s = rng.uniform(7, 25)
        a.put(C(690 + r * math.cos(q) * 1.1, 1010 + r * math.sin(q) * .55, s), PAPER, 8)
    # the boat, airborne
    Z = lambda g: T(g, 40, -40, 1.12, -17, (750, 800))
    hull = S("M330 800 L1150 742 C1130 850 1060 940 940 960 L470 978 C390 975 350 900 330 800 Z")
    a.put(Z(R(292, 742, 74, 96, 14)), N, edge=9); a.put(Z(R(310, 830, 34, 150, 8)), N, edge=9)
    pr = U(*[T(C(0, 0, 15, 46), 298, 962, 1, r) for r in (20, 80, 140)]); a.put(Z(pr), Y, 7)
    a.put(Z(P((560, 795), (590, 640), (780, 628), (850, 775))), PAPER, 10); a.put(Z(P((606, 764), (622, 668), (700, 663), (704, 758))), E_, 8); a.put(Z(P((724, 757), (720, 662), (768, 659), (815, 751))), E_, 8)
    a.put(Z(P((640, 758), (672, 666), (690, 665), (660, 757))), PAPER)
    roof = S("M556 652 Q570 612 610 608 L790 596 Q836 596 850 632 Z"); a.put(Z(roof), R_, 10)
    a.put(Z(R(676, 540, 9, 66)), N); a.put(Z(P((685, 540), (760, 562), (685, 584))), Y, 7)
    a.put(Z(hull), R_, 12, edge=10)
    a.put(Z(P((322, 790), (1158, 732), (1150, 778), (332, 836))).intersection(Z(hull.buffer(4))), PAPER, 10)
    a.put(Z(P((372, 896), (1098, 858), (1062, 900), (392, 936))).intersection(Z(hull)), N)
    a.put(dots(Z(hull).intersection(Z(P((400, 936), (1080, 890), (900, 990), (400, 1000)))), 14, lambda x, y: .62), N)
    for x in (460, 560): a.put(Z(C(x, 868 - (x - 460) * .06, 20)), Y, 7)
    nm = T(fit(text("BOATY", "press", 60), 700, 1000, 812, 858), 0, 0, 1, -4, (850, 830)); a.put(Z(nm), PAPER)
    # cargo leaving
    def crate(x, y, s, r):
        z = lambda g: T(g, x, y, s, r); a.put(z(R(-50, -50, 100, 100, 5)), Y, 9, edge=7); a.put(z(U(R(-50, -26, 100, 7), R(-50, 20, 100, 7))), N); a.put(z(line([(-44, 44), (44, -44)], 9)), N)
    crate(318, 668, .95, 24); crate(210, 830, .7, -30)
    # soup
    def bowl(x, y, s, r):
        z = lambda g: T(g, x, y, s, r); a.put(z(S("M-80 -20 L80 -20 C76 40 40 64 0 64 C-40 64 -76 40 -80 -20 Z")), PAPER, 9, edge=6); a.put(z(R(-66, 6, 132, 14).intersection(S("M-80 -20 L80 -20 C76 40 40 64 0 64 C-40 64 -76 40 -80 -20 Z"))), R_)
        a.put(z(S("M-80 -20 C-60 -60 -20 -30 0 -84 C20 -40 60 -70 80 -20 Z")), R_, 9); a.put(z(U(C(-30, -110, 13), C(34, -118, 9))), R_, 7)
    bowl(455, 520, .95, -28)
    # buoy
    a.put(P((1190, 1280), (1230, 1080), (1290, 1080), (1330, 1280)), R_, 10, edge=8); a.put(P((1212, 1180), (1220, 1130), (1300, 1130), (1310, 1180)), PAPER, 8); a.put(C(1260, 1052, 30), Y, 9)
    a.put(taper([(1130, 1285), (1200, 1262), (1320, 1262), (1400, 1290)], 6, 6, 34), PAPER, 8)
    # words
    def px(s, x0, x1, y0, y1, c, d):
        t = fit(text(s, "press", 80), x0, x1, y0, y1).buffer(1.2, join_style="mitre"); q = (x1 - x0) / (len(s) * 8 - 1)
        a.put(t.buffer(q * .95, join_style="mitre").union(af.translate(t.buffer(q * .95, join_style="mitre"), 0, d)).buffer(9, join_style="mitre").buffer(-9, join_style="mitre"), N, edge=9); a.put(t, c)
        lo = box(0, y0 + (y1 - y0) * .57, 1500, y1).intersection(t); a.put(dots(lo, 11, lambda x, y: .5, 0), N if c == R_ else R_)
    px("BOATY", 330, 1170, 96, 268, R_, 26); px("McBOAT", 150, 1350, 1430, 1610, R_, 26); px("GAME", 560, 940, 1688, 1772, Y, 18)
    return a, dict(name="Boaty McBoat Game", front="a little red boat thrown clean off a wave with its crates and its soup going overboard, BOATY above and McBOAT GAME below in chunky pixel letters", shirt="white, natural, light yellow", bg="#f7f1e1", tags=["boat shirt", "funny boat shirt", "boating gift", "retro game shirt", "pixel art shirt"])


def scrubber():
    N, O, Y, E_ = "#1c2836", "#f0641e", "#fbc52d", "#2b8fae"
    a = Art(N, 11)
    # clean stripes, seventies style
    for i, c in enumerate((O, Y, E_)):
        r = 0 + i * 62
        p = sm([(1500, 0)], False) if 0 else [(60, 1060 + r), (250, 1060 + r)]
        cx, cy = 340, 700; q = np.linspace(math.radians(90), math.radians(270), 60)
        R1 = 360 + r - 0
    for i, c in enumerate((O, Y, E_, N)):
        r = 520 - i * 64; q = np.linspace(math.radians(90), math.radians(292), 90)
        arc = [(600 + r * math.cos(t), 700 + r * math.sin(t)) for t in q]
        a.put(LineString([(1420, 700 + r)] + arc).buffer(26, cap_style="flat"), c)
    # shine
    def star(x, y, s, c=Y): 
        g = S(f"M0 {-s} Q{s * .12} {-s * .12} {s} 0 Q{s * .12} {s * .12} 0 {s} Q{-s * .12} {s * .12} {-s} 0 Q{-s * .12} {-s * .12} 0 {-s} Z"); a.put(T(g, x, y), c, 8, edge=8)
    # machine, side on, going right
    Z = lambda g: T(g, 20, -52, 1.0, 0)
    a.put(Z(R(255, 1010, 900, 60, 18)), N, edge=10)
    body = S("M250 1000 L262 740 Q266 700 306 696 L610 690 Q650 690 662 726 L700 860 L890 860 L905 770 Q910 740 940 740 L1050 740 Q1110 744 1130 800 L1168 1000 Z")
    # back brush curtain
    a.put(Z(P((1030, 1000), (1230, 1000), (1262, 1092), (1010, 1092))), Y, 10, edge=9)
    for x in range(1034, 1256, 26): a.put(Z(line([(x, 1040), (x + (x - 1130) * .14, 1086)], 7)), N)
    a.put(Z(body), O, 13, edge=11)
    a.put(Z(P((262, 760), (690, 760), (700, 800), (258, 800))).intersection(Z(body)), PAPER, 8)
    a.put(dots(Z(body).intersection(Z(box(240, 880, 1200, 1010))), 16, lambda x, y: max(0, (y - 800) / 200)), N)
    a.put(Z(R(300, 832, 300, 118, 14)), N); a.put(Z(U(*[R(322, y, 256, 9) for y in (854, 878, 902, 926)])), O)
    a.put(Z(R(332, 636, 200, 62, 16)), N, edge=8)
    for x, r in ((420, 98), (985, 78)):
        a.put(Z(C(x, 1050, r)), N, edge=9); a.put(Z(C(x, 1050, r * .56)), Y, 8); a.put(Z(C(x, 1050, r * .2)), N)
    # squeegee
    a.put(Z(P((180, 1062), (262, 990), (276, 1012), (212, 1096), (150, 1118), (146, 1096))), N, edge=8)
    # beacon and pole
    a.put(Z(R(292, 470, 12, 200)), N); a.put(Z(U(R(270, 432, 56, 44, 14))), Y, 9); a.put(Z(rays(298, 448, 52, 92, 9, .3, 2.9)).intersection(Z(box(0, 0, 420, 440))), O)
    # steering
    a.put(Z(line([(930, 750), (850, 610)], 20)), N); a.put(Z(T(C(0, 0, 74, 17), 838, 602, 1, -58)), N); a.put(Z(T(C(0, 0, 54, 6), 838, 602, 1, -58)), PAPER)
    # driver
    a.put(Z(S("M430 640 L640 640 L800 700 L820 850 L745 858 L716 762 L560 760 L430 740 Z")), N, edge=8)
    a.put(Z(P((715, 838), (830, 838), (862, 868), (716, 872))), PAPER, 9)
    a.put(Z(S("M440 650 C430 540 470 460 556 452 C640 460 662 560 650 660 Z")), E_, 11, edge=9)
    a.put(Z(S("M560 500 C620 500 700 560 822 590 L814 640 C700 632 610 600 560 570 Z")), E_, 10); a.put(Z(C(828, 612, 27)), PAPER, 9)
    a.put(Z(C(566, 380, 82, 88)), PAPER, 11, edge=9)
    a.put(Z(C(608, 376, 8, 13)), N); a.put(Z(taper(sm([(592, 418), (616, 428), (636, 418)], False), 8, 8)), N); a.put(Z(C(536, 392, 17, 22)), PAPER, 8); a.put(Z(taper([(596, 350), (626, 346)], 9, 9)), N)
    a.put(Z(S("M482 366 C476 290 520 262 572 264 C626 268 650 300 650 340 L742 350 Q750 372 726 372 L560 366 Z")), O, 11); a.put(Z(taper([(520, 330), (640, 334)], 8, 8)), N)
    # what was on the shelf
    pin = S("M0 -86 C26 -86 28 -52 18 -26 C12 -4 40 20 38 58 C36 84 20 94 0 94 C-20 94 -36 84 -38 58 C-40 20 -12 -4 -18 -26 C-28 -52 -26 -86 0 -86 Z")
    for x, y, s, r in ((1300, 905, 1, 34), (1402, 760, .95, 74), (1275, 700, .88, -20)):
        z = lambda g: T(g, x, y, s, r); a.put(z(pin), PAPER, 10, edge=7); a.put(z(R(-40, -30, 80, 9).intersection(pin)), O); a.put(z(R(-40, -14, 80, 9).intersection(pin)), O)
    for x, y, s, r, c in ((1130, 560, 1, 20, Y), (1000, 470, .8, -24, E_), (1235, 455, .9, 50, O)):
        z = lambda g: T(g, x, y, s, r); a.put(z(R(-44, -58, 88, 116, 10)), c, 10, edge=7); a.put(z(R(-44, -24, 88, 46)), PAPER, 8); a.put(z(C(0, -1, 13)), N)
    for q in ((1210, 1010), (1290, 1030), (1180, 830)): a.put(taper([q, (q[0] + 70, q[1] - 20)], 10, 3), N)
    star(150, 420, 62); star(90, 960, 40); star(700, 1195, 44, PAPER); star(1010, 1240, 56); star(395, 1215, 34, PAPER)
    # words
    def w(s, x0, x1, y0, y1, c):
        t = fit(text(s, "anton", 200, track=.02), x0, x1, y0, y1); t = shear(t, .12)
        a.put(extrude(t, -20, 20).buffer(19, join_style="mitre", mitre_limit=2).buffer(-6), N, edge=11); a.put(t, c)
    w("FLOOR SCRUBBER", 90, 1390, 1310, 1560, Y)
    w("SIMULATOR", 340, 1390, 1628, 1750, O)
    for i, c in enumerate((O, Y, E_)): a.put(shear(R(60, 1636 + i * 42, 230 - i * 18, 26), .12), c)
    return a, dict(name="Floor Scrubber Simulator", front="a ride on floor scrubber tearing through the store with bowling pins and groceries in the air, leaving a trail of racing stripes, FLOOR SCRUBBER SIMULATOR underneath", shirt="white, natural, light blue", bg="#f4efe2", tags=["janitor shirt", "custodian gift", "floor scrubber", "cleaning crew shirt", "funny work shirt"])


def orehauler():
    C_, M, Y, W_ = "#22d3e0", "#f43fb5", "#ffc21f", "#ffffff"
    a = Art(W_, 7)
    rng = np.random.default_rng(12)
    def glow(p, c, w=9, closed=False):
        """A neon tube: solid core with a thin echo either side."""
        p = list(p) + ([p[0], p[1]] if closed else [])
        L_ = LineString(p)
        a.put(L_.buffer(w * 2.3), PAPER); a.put(L_.buffer(w * 1.75).difference(L_.buffer(w * 1.3)), c); a.put(L_.buffer(w / 2), c)
    # faceted rock, drawn like the game draws it
    def rock(cx, cy, r, n, c, seed, lit=.5):
        g = np.random.default_rng(seed); q = np.sort(np.linspace(0, 2 * math.pi, n, False) + g.uniform(-.13, .13, n))
        o = [(cx + r * g.uniform(.84, 1.08) * math.cos(t), cy + r * g.uniform(.84, 1.08) * math.sin(t)) for t in q]
        i_ = [(cx + r * .52 * g.uniform(.8, 1.15) * math.cos(t + .2), cy + r * .52 * g.uniform(.8, 1.15) * math.sin(t + .2)) for t in q[::2]]
        a.put(Polygon(o), PAPER); tri = []
        m = len(i_)
        for k in range(m):
            A, B, D = i_[k], i_[(k + 1) % m], (cx, cy); tri.append((A, B, D))
            o1, o2, o3 = o[2 * k], o[(2 * k + 1) % n], o[(2 * k + 2) % n]; tri += [(o1, o2, A), (o2, o3, B), (o2, A, B)]
        for t in tri:
            tx, ty = np.mean(t, 0); f = ((tx - cx) * -.6 + (ty - cy) * -.8) / r
            sh = Polygon(t).buffer(-4); u = (f + 1) / 2
            if sh.is_empty: continue
            if u > .74: a.put(sh, c)
            elif u > .3:
                gap = 9 + (1 - u) * 17; b_ = sh.bounds
                h = U(*[line([(x, b_[1] - 5), (x + (b_[3] - b_[1]) * .6, b_[3] + 5)], 5) for x in np.arange(b_[0] - 300, b_[2] + 20, gap)]); a.put(h.intersection(sh), c)
        a.put(Polygon(o).boundary.buffer(6), c)
        for x, y in o: a.put(C(x, y, 12), PAPER); a.put(C(x, y, 8), W_)
        return o
    rock(1090, 1015, 330, 16, M, 5)
    rock(250, 930, 165, 12, C_, 9)
    # stars
    for _ in range(120):
        x, y = rng.uniform(40, 1460), rng.uniform(40, 1330); r = rng.choice([3.4, 4.5, 7]); a.put(C(x, y, r).difference(U(*[g for c, g in a.ink.items()]).buffer(8)), W_)
    # ship
    Z = lambda p: [tuple(q) for q in np.array(T(LineString(p), 560, 480, 1.55, 33, (0, 0)).coords)]
    G = lambda g: T(g, 560, 480, 1.55, 33, (0, 0))
    a.put(G(U(S("M0 -215 C64 -140 80 -40 66 70 L128 150 L128 210 L58 160 L-58 160 L-128 210 L-128 150 L-66 70 C-80 -40 -64 -140 0 -215 Z"))).buffer(20), PAPER)
    a.put(G(S("M0 -205 C56 -140 72 -40 58 70 L56 148 L-56 148 L-58 70 C-72 -40 -56 -140 0 -205 Z")), C_)
    a.put(G(S("M0 -205 C56 -140 72 -40 58 70 L56 148 L4 148 L4 -200 Z")), PAPER); a.put(G(dots(S("M0 -205 C56 -140 72 -40 58 70 L56 148 L4 148 L4 -200 Z"), 11, lambda x, y: .78)), C_)
    glow(Z([(q[0], q[1]) for q in pts("M0 -205 C56 -140 72 -40 58 70 L56 148 L-56 148 L-58 70 C-72 -40 -56 -140 0 -205 Z")[0]]), W_, 7)
    for s in (1, -1):
        w_ = P((s * 62, 60), (s * 138, 150), (s * 138, 226), (s * 58, 150)); a.put(G(w_), M); a.put(G(w_).boundary.buffer(4.5), W_)
    a.put(G(C(0, -62, 36)), PAPER); a.put(G(C(0, -62, 27)), Y); a.put(G(C(0, -62, 36)).boundary.buffer(5), W_)
    a.put(G(P((-40, 104), (40, 104), (40, 116), (-40, 116))), PAPER)
    for x, h, c in ((0, 250, Y), (-34, 170, M), (34, 170, M)):
        a.put(G(P((x - 21, 166), (x, 166 + h), (x + 21, 166))), c)
    a.put(G(P((-9, 170), (0, 300), (9, 170))), PAPER)
    for i in range(26):
        k = rng.uniform(300, 640); x = rng.normal(0, 14 + (k - 280) * .16); s = rng.uniform(5, 13); a.put(G(T(R(-s, -s, 2 * s, 2 * s), x, k, .7, 45)), [Y, M, C_][i % 3])
    # rope and the ore on it
    gems = [(890, 420, 78, Y), (1105, 545, 94, C_), (1290, 760, 118, M)]
    rope = sm([(612, 590), (740, 560), (890, 420), (1105, 545), (1290, 760)], False)
    a.put(line(rope, 30), PAPER); a.put(line(rope, 9), W_)
    for x, y, r, c in gems:
        hx = P(*[(x + r * math.cos(math.radians(60 * i + 30)), y + r * math.sin(math.radians(60 * i + 30))) for i in range(6)])
        a.put(hx.buffer(20), PAPER); a.put(hx.boundary.buffer(5), c); a.put(hx.buffer(-13), c)
        d = P((x, y - r * .58), (x + r * .44, y), (x, y + r * .58), (x - r * .44, y)); a.put(d.buffer(7), PAPER); a.put(d, W_)
        a.put(P((x, y - r * .4), (x + r * .3, y), (x, y + r * .4)), c)
    # words
    def w(s, x0, x1, y0, y1):
        t = fit(text(s, "jetbrains", 200), x0, x1, y0, y1)
        for dx, c in ((-13, C_), (13, M)): a.put(af.translate(t, dx, dx * .55), c)
        a.put(t.buffer(4), PAPER); a.put(t, W_)
        a.put(U(*[R(0, y, 1500, 4) for y in np.arange(y0 + (y1 - y0) * .5, y1, 15)]).intersection(t), PAPER)
    w("ORE", 330, 1170, 1370, 1545); w("HAULER", 90, 1410, 1590, 1775)
    return a, dict(name="Ore Hauler", front="a neon mining ship burning hard with three chunks of ore swinging on its rope past a faceted asteroid, ORE HAULER in glitched arcade letters", shirt="black, navy, charcoal", bg="#101018", tags=["space shirt", "neon arcade shirt", "retro space game", "asteroid mining", "gamer gift"])
