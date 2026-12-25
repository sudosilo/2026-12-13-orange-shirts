#!/usr/bin/env python3
"""Stealth fighter motorcycle. A crotch rocket crossed with a combat jet, wings out, flying over traffic. No words.
Front only, five inks. A rider in a helmet and bright riding coat, face hidden, could be anybody. The bike, rider and cars are modeled as faceted solids, projected, then traced into flat ink shapes."""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import cairosvg
import cv2
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "stealth-fighter-motorcycle")
W, H = 4500, 5400
INKS = {1: "#1d2733", 2: "#64778c", 3: "#2f7de1", 4: "#f0782a", 5: "#ffd023"}
INK, STEEL, BLUE, FIRE, SUN, OPEN = 1, 2, 3, 4, 5, 0
BIKE = (21, 50, 11, 0)  # bank, camera angle around, camera height angle, picture roll
V = lambda *a: np.array(a, float)


class Scene:
    def __init__(self):
        self.faces = []  # points, material, part
        self.part = 0

    def add(self, pts, mat):
        self.faces.append(([V(*p) for p in pts], mat, self.part))

    def new(self):
        self.part += 1

    def loft(self, rings, mat, caps=True):
        """Rings of equal length joined by quads. mat is a value or a function of ring index and side index."""
        self.new()
        n = len(rings[0])
        for i in range(len(rings) - 1):
            for j in range(n):
                k = (j + 1) % n
                m = mat(i, j) if callable(mat) else mat
                self.add([rings[i][j], rings[i][k], rings[i + 1][k], rings[i + 1][j]], m)
        if caps:
            m = mat(0, 0) if callable(mat) else mat
            self.add(rings[0], m); self.add(rings[-1][::-1], m)

    def beam(self, a, b, r, mat, n=6, r2=None):
        a, b = V(*a), V(*b)
        d = (b - a) / np.linalg.norm(b - a)
        u = np.cross(d, V(0, 1, 0) if abs(d[1]) < .9 else V(1, 0, 0)); u /= np.linalg.norm(u)
        v = np.cross(d, u)
        ring = lambda c, q: [c + q * (math.cos(t) * u + math.sin(t) * v) for t in np.arange(n) * 2 * math.pi / n]
        self.loft([ring(a, r), ring(b, r if r2 is None else r2)], mat)

    def slab(self, outline, dz, mat, edge=None):
        """Thin plate from a 3D outline, bevelled to a sharp rim."""
        self.new()
        o = [V(*p) for p in outline]
        nrm = np.cross(o[1] - o[0], o[-1] - o[0]); nrm /= np.linalg.norm(nrm)
        c = sum(o) / len(o)
        for s in (1, -1):
            inner = [p + (c - p) * .16 + nrm * dz * s for p in o]
            self.add(inner, mat)
            for i in range(len(o)):
                k = (i + 1) % len(o)
                self.add([o[i], o[k], inner[k], inner[i]], edge if edge is not None else mat)


SLASH = [(.98, .56, .58), (.72, .42, .72), (.40, .34, .74), (.10, .40, .60)]  # distance along, top, bottom


def section(x, zt, wt, zc, wc, zb, wb):
    return [(x, wt, zt), (x, wc, zc), (x, wb, zb), (x, -wb, zb), (x, -wc, zc), (x, -wt, zt)]


def wheel(s, x, z, R, w, disc):
    N = 44
    ring = lambda r, y: [(x + r * math.cos(t), y, z + r * math.sin(t)) for t in np.arange(N) * 2 * math.pi / N]
    s.loft([ring(R * .70, -w * .5), ring(R * .9, -w * .5), ring(R, -w * .2), ring(R, w * .2), ring(R * .9, w * .5), ring(R * .70, w * .5)], "tire", False)
    s.loft([ring(R * .70, -w * .5), ring(R * .61, -w * .42), ring(R * .61, w * .42), ring(R * .70, w * .5)], "rim", False)
    s.beam((x, -w * .5, z), (x, w * .5, z), R * .17, "steel", 10)
    for i in range(5):
        a = i * 2 * math.pi / 5 + .3
        s.beam((x + R * .12 * math.cos(a), 0, z + R * .12 * math.sin(a)),
               (x + R * .66 * math.cos(a), 0, z + R * .66 * math.sin(a)), R * .10, "rim", 4)


def bike():
    s = Scene()
    wheel(s, .80, 0, .315, .15, True)
    wheel(s, -.74, 0, .325, .22, True)
    # main fairing: sharp faceted nose, chine, belly
    main = [section(1.27, .50, .012, .485, .02, .47, .012),
            section(1.02, .68, .07, .52, .19, .41, .06),
            section(.72, .80, .12, .53, .28, .36, .11),
            section(.40, .85, .13, .50, .31, -.02, .13),
            section(.02, .84, .14, .44, .28, -.24, .13),
            section(-.30, .70, .11, .42, .21, -.22, .10),
            section(-.40, .66, .09, .42, .17, .10, .08)]
    s.loft(main, lambda i, j: "blue" if j in (1, 3) and i in (2,) else "body")
    def flank(x, v, y):
        """Point on the upper side panel, v runs from the tank edge down to the chine."""
        for a, b in zip(main, main[1:]):
            if b[0][0] <= x <= a[0][0]:
                t = (a[0][0] - x) / (a[0][0] - b[0][0])
                p = (V(*a[0]) * (1 - t) + V(*b[0]) * t) * (1 - v) + (V(*a[1]) * (1 - t) + V(*b[1]) * t) * v
                return V(p[0], y * (p[1] + .016), p[2] + .010)
    for y in (-1, 1):
        # blue slash, split where the panels fold
        s.new()
        for (x0, a0, b0), (x1, a1, b1) in zip(SLASH, SLASH[1:]):
            s.add([flank(x0, a0, y), flank(x1, a1, y), flank(x1, b1, y), flank(x0, b0, y)], "blue")
    # tail: seat, then a stinger kicked up
    s.loft([section(-.18, .71, .11, .60, .16, .40, .08), section(-.42, .69, .10, .62, .17, .44, .08),
            section(-.62, .82, .09, .68, .17, .50, .08), section(-.95, .93, .07, .80, .14, .66, .06),
            section(-1.28, .99, .01, .95, .03, .91, .01)], lambda i, j: "seat" if i == 0 and j == 5 else "body")
    # canopy style windscreen
    s.loft([section(1.03, .685, .03, .67, .06, .66, .05), section(.78, .93, .06, .82, .13, .76, .12),
            section(.50, 1.02, .07, .88, .15, .82, .13), section(.42, .95, .05, .88, .13, .82, .12)], "glass")
    # headlight slits
    for y in (-1, 1):
        s.new(); s.add([(1.20, .062 * y, .515), (1.03, .165 * y, .535), (1.03, .125 * y, .595), (1.17, .04 * y, .555)], "lamp")
        # side intake
        s.new(); s.add([(.30, .30 * y, .40), (.02, .272 * y, .36), (.06, .215 * y, .10), (.26, .235 * y, .14)], "dark")
        # fork, swingarm, clip on bars
        s.beam((.80, .115 * y, 0), (.60, .115 * y, .52), .036, "steel", 6)
        s.beam((-.74, .15 * y, 0), (-.20, .13 * y, .06), .055, "steel", 4, .08)
        s.beam((.50, .10 * y, .84), (.42, .36 * y, .80), .022, "dark", 6)
        # wing, swept with a sawtooth trailing edge
        s.slab([(.34, .25 * y, .47), (-.62, 1.78 * y, .60), (-.86, 1.78 * y, .60), (-.66, 1.05 * y, .55),
                (-.86, .72 * y, .52), (-.56, .18 * y, .47)], .022, "wing", "wingedge")
        # wing panels
        up = lambda px, py: (px, py * y, .505 + (py - .25) * .095 + .034)
        s.new(); s.add([up(-.02, .50), up(-.12, .50), up(-.37, 1.0), up(-.29, 1.0)], "open")
        # canted tail fins
        s.slab([(-.62, .13 * y, .78), (-1.02, .46 * y, 1.36), (-1.24, .46 * y, 1.36), (-1.08, .09 * y, .88)], .014, "fin", "wingedge")
        # jet nozzle and burner flame
        s.beam((-.55, .105 * y, .50), (-1.02, .115 * y, .56), .085, "steel", 8, .10)
        s.beam((-1.02, .115 * y, .56), (-1.14, .117 * y, .575), .10, "dark", 8, .075)
        s.beam((-1.14, .117 * y, .575), (-1.45, .12 * y, .61), .062, "flame", 8, .085)
        s.beam((-1.45, .12 * y, .61), (-2.55, .13 * y, .74), .085, "flame", 8, .004)
    rider(s)
    return s


def rider(s):
    """Tucked in behind the windscreen, full face helmet, sporty coat, gloves and boots."""
    def tube(a, b, r1, r2, mats, n=12):
        """Limb split along its length, one material per piece."""
        a, b = V(*a), V(*b)
        cuts = np.linspace(0, 1, len(mats) + 1)
        d = (b - a) / np.linalg.norm(b - a)
        u = np.cross(d, V(0, 0, 1)); u /= np.linalg.norm(u); v = np.cross(d, u)
        rings = [[a + (b - a) * t + (r1 + (r2 - r1) * t) * (math.cos(q) * u + math.sin(q) * v)
                  for q in np.arange(n) * 2 * math.pi / n] for t in cuts]
        s.loft(rings, lambda i, j: mats[min(i, len(mats) - 1)])
        join()
    limb = [None, 0]
    def join():
        """Give everything added since the last call the current limb number."""
        if limb[0] is not None:
            s.faces[limb[1]:] = [(p, m, limb[0]) for p, m, _ in s.faces[limb[1]:]]
        limb[1] = len(s.faces)
    def ball(c, rx, ry, rz, mat, pitch=0, n=28, m=18):
        s.new()
        cp, sp = math.cos(pitch), math.sin(pitch)
        def pt(i, j):
            t, q = math.pi * i / m - math.pi / 2, 2 * math.pi * j / n
            x, y, z = rx * math.cos(t) * math.cos(q), ry * math.cos(t) * math.sin(q), rz * math.sin(t)
            return (c[0] + x * cp + z * sp, c[1] + y, c[2] - x * sp + z * cp)
        for i in range(m):
            for j in range(n):
                q = (j + .5) * 360 / n; q = q - 360 if q > 180 else q
                e = (i + .5) * 180 / m - 90
                s.add([pt(i, j), pt(i, j + 1), pt(i + 1, j + 1), pt(i + 1, j)], mat(abs(q), e) if callable(mat) else mat)
        join()
    # torso
    N = 16
    ring = lambda x, z, w, h: [(x + .35 * h * math.sin(t), w * math.cos(t), z + h * math.sin(t)) for t in np.arange(N) * 2 * math.pi / N]
    st = [(-.50, .80, .11, .08), (-.42, .84, .15, .11), (-.26, .93, .165, .125), (-.16, .98, .175, .13), (-.09, 1.015, .18, .13),
          (.06, 1.08, .19, .125), (.18, 1.12, .17, .11), (.28, 1.15, .08, .07)]
    s.loft([ring(*q) for q in st], lambda i, j: ("pants", "coat", "coat", "stripe", "coat", "coat", "coat")[min(i, 6)])
    for y in (-1, 1):
        s.new(); limb[:] = [1000 + y, len(s.faces)]
        ball((.13, .17 * y, 1.09), .10, .09, .095, "sun")
        tube((.13, .19 * y, 1.08), (.24, .37 * y, .93), .078, .066, ("coat", "stripe", "coat"))
        ball((.24, .37 * y, .93), .068, .068, .068, "sun", n=16, m=10)
        tube((.24, .37 * y, .93), (.43, .33 * y, .825), .064, .048, ("coat", "coat", "band"))
        ball((.455, .325 * y, .82), .066, .052, .052, "stripe", n=14, m=8)
        limb[0] = 1010 + y
        tube((-.34, .10 * y, .80), (.06, .285 * y, .755), .105, .080, ("pants", "pants", "stripe", "pants"))
        ball((.06, .285 * y, .755), .082, .082, .082, "sun", n=16, m=10)
        tube((.06, .285 * y, .755), (-.34, .315 * y, .60), .074, .056, ("pants", "stripe", "band"))
        ball((-.31, .325 * y, .565), .125, .052, .055, "fire", n=16, m=8)
    limb[0] = 1020
    # helmet, visor across the front, stripe over the crown
    def shell(q, e):
        if q < 78 and -14 < e < 30: return "dark"
        if q < 86 and -22 < e < 38: return "band"
        if e > 38 and (q < 28 or q > 152): return "stripe"
        if q >= 152 and e > -10: return "stripe"
        return "sun" if e > -24 else "fire"
    ball((.40, 0, 1.285), .185, .140, .155, shell, math.radians(8), 40, 30)


def car(s, x, y, mat, van=False):
    """One vehicle in traffic, headed the same way as the bike."""
    def prism(prof, w, m, wt=None):
        s.new()
        wt = w if wt is None else wt
        hi = max(h for _, h in prof)
        a = [(x + p, y - (wt if h == hi else w), h) for p, h in prof]; b = [(x + p, y + (wt if h == hi else w), h) for p, h in prof]
        s.add(a, m); s.add(b, m)
        for i in range(len(prof)):
            k = (i + 1) % len(prof)
            s.add([a[i], a[k], b[k], b[i]], mat if prof[i][1] == prof[k][1] == hi else m)
    if van:
        prism([(-2.6, .35), (-2.6, 2.3), (1.0, 2.3), (1.0, .35)], 1.0, mat)
        prism([(1.0, .35), (1.0, 1.15), (2.6, 1.0), (2.7, .35)], .95, mat)
        prism([(1.0, 1.15), (1.0, 1.95), (1.4, 1.95), (1.95, 1.1)], .92, "dark", .82)
    else:
        prism([(-2.2, .3), (-2.2, .95), (2.2, .85), (2.3, .3)], .95, mat)
        prism([(-1.7, .95), (-1.0, 1.5), (.35, 1.5), (1.15, .9)], .86, "dark", .68)
    for wx in (-1.45, 1.5):
        s.beam((x + wx, y - .99, .33), (x + wx, y - .6, .33), .36, "tire", 18)


def rot(ax, deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a)
    return np.array({"x": [[1, 0, 0], [0, c, -s], [0, s, c]], "y": [[c, 0, s], [0, 1, 0], [-s, 0, c]],
                     "z": [[c, -s, 0], [s, c, 0], [0, 0, 1]]}[ax], float)


def tone(mat, l):
    """Pick a flat ink from the facet brightness, zero to one."""
    if mat == "coat": return SUN if l > .66 else FIRE
    if mat == "stripe": return BLUE
    if mat == "sun": return SUN
    if mat == "fire": return FIRE
    if mat == "band": return OPEN
    if mat == "pants": return STEEL if l > .72 else INK
    if mat == "body": return OPEN if l > .93 else STEEL if l > .62 else INK
    if mat in ("wing", "fin"): return STEEL if l > .45 else INK
    if mat == "wingedge": return BLUE
    if mat == "blue": return BLUE
    if mat == "glass": return BLUE if l < .8 else OPEN
    if mat in ("lamp", "open"): return OPEN
    if mat == "road": return STEEL
    if mat in ("dark", "seat", "tire"): return INK
    if mat in ("steel",): return OPEN if l > .7 else STEEL
    if mat == "rim": return BLUE
    if mat == "flame": return FIRE
    if mat == "carA": return OPEN if l > .5 else STEEL
    if mat == "carB": return STEEL if l > .5 else INK
    if mat == "carC": return BLUE
    return INK


def render(s, M, eye, target, focal, center, light, thin, thick, roll=0, k=1):
    w, h = W // k, H // k
    f = V(*target) - V(*eye); f /= np.linalg.norm(f)
    r = np.cross(f, V(0, 0, 1)); r /= np.linalg.norm(r); u = np.cross(r, f)
    a = math.radians(roll); r, u = r * math.cos(a) - u * math.sin(a), r * math.sin(a) + u * math.cos(a)
    light = V(*light) / np.linalg.norm(light)
    zb = np.zeros((h, w), np.float32); fid = np.zeros((h, w), np.int32); pid = np.zeros((h, w), np.int32)
    col = np.zeros((h, w), np.uint8)
    for n, (pts, mat, part) in enumerate(s.faces, 1):
        P = np.array([M @ p for p in pts]); d = P - V(*eye)
        z = d @ f
        if z.min() < .05: continue
        X = (center[0] + focal * (d @ r) / z) / k; Y = (center[1] - focal * (d @ u) / z) / k
        nr = sum(np.cross(P[i] - P[0], P[i + 1] - P[0]) for i in range(1, len(P) - 1)); ln = np.linalg.norm(nr)
        if ln < 1e-12: continue
        nr /= ln
        if nr @ d[0] > 0: nr = -nr
        c = tone(mat, .5 + .5 * float(nr @ light))
        for i in range(1, len(P) - 1):
            t = [0, i, i + 1]; x, y, iz = X[t], Y[t], 1 / z[t]
            x0, x1 = max(int(x.min()), 0), min(int(x.max()) + 2, w); y0, y1 = max(int(y.min()), 0), min(int(y.max()) + 2, h)
            if x0 >= x1 or y0 >= y1: continue
            D = (y[1] - y[2]) * (x[0] - x[2]) + (x[2] - x[1]) * (y[0] - y[2])
            if abs(D) < 1e-9: continue
            gx, gy = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5)
            A = ((y[1] - y[2]) * (gx - x[2]) + (x[2] - x[1]) * (gy - y[2])) / D
            B = ((y[2] - y[0]) * (gx - x[2]) + (x[0] - x[2]) * (gy - y[2])) / D
            C = 1 - A - B
            q = A * iz[0] + B * iz[1] + C * iz[2]
            sl = np.s_[y0:y1, x0:x1]
            m = (A >= -1e-6) & (B >= -1e-6) & (C >= -1e-6) & (q > zb[sl] * 1.0002)
            zb[sl][m] = q[m]; fid[sl][m] = n; pid[sl][m] = part; col[sl][m] = c
    def edges(b, width):
        e = np.zeros((h, w), np.uint8)
        e[:, 1:] |= b[:, 1:] != b[:, :-1]; e[1:] |= b[1:] != b[:-1]
        q = max(int(width / k) | 1, 1)
        return cv2.dilate(e, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (q, q))) > 0
    return col, fid > 0, edges(col.astype(np.int32) + 10 * (fid > 0), thin), edges(pid, thin * 1.3), edges((fid > 0).astype(np.int32), thick)


def layer(canvas, res):
    col, mask, e1, e2, e3 = res
    canvas[mask] = col[mask]
    canvas[(e1 | e2) & mask | e3] = INK


def trace(canvas, k):
    out = []
    kern = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (max(9 // k, 1) | 1,) * 2)
    for ink in (STEEL, BLUE, FIRE, SUN, INK):  # dark ink last, colors tuck under it so no gaps show
        hexc = INKS[ink]
        m = cv2.morphologyEx((canvas == ink).astype(np.uint8), cv2.MORPH_OPEN, kern)
        if ink != INK:
            m = cv2.dilate(m, kern) & ((canvas == ink) | (canvas == INK)).astype(np.uint8)
        cs, hier = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
        d = []
        for c in cs:
            if cv2.contourArea(c) * k * k < 500: continue
            p = cv2.approxPolyDP(c, 1.6 / k, True)[:, 0] * k
            if len(p) > 2: d.append("M" + "L".join(f"{a} {b}" for a, b in p) + "Z")
        if d: out.append(f'<path d="{"".join(d)}" fill="{hexc}" fill-rule="evenodd"/>')
    return out


def compose(k=1):
    canvas = np.zeros((H // k, W // k), np.uint8)
    # traffic far below
    t = Scene()
    t.new(); t.add([(-17, -5.6, 0), (17, -5.6, 0), (17, 5.6, 0), (-17, 5.6, 0)], "road")
    for y in (-1.85, 1.85):
        for x in range(-16, 16, 4):
            t.new(); t.add([(x, y - .24, .02), (x + 2, y - .24, .02), (x + 2, y + .24, .02), (x, y + .24, .02)], "open")
    for y, row in ((3.7, ((-13.2, "carA", 0), (-7.2, "carC", 1), (-1, "carA", 0), (5, "carB", 0), (11.8, "carC", 0))),
                   (0, ((-12, "carC", 0), (-5.8, "carA", 0), (.8, "carC", 0), (7.2, "carA", 1), (13.6, "carB", 0))),
                   (-3.7, ((-13.6, "carB", 1), (-7, "carA", 0), (-.8, "carB", 0), (5.4, "carC", 0), (11.8, "carA", 0)))):
        for x, m, v in row: car(t, x, y, m, v)
    layer(canvas, render(t, np.eye(3), (22, -52, 31), (0, 0, 0), 6500, (2250, 3880), (.35, -.45, .82), 12, 26, 0, k))
    # the bike
    a, e, D = math.radians(BIKE[1]), math.radians(BIKE[2]), 5
    eye = (D * math.cos(a) * math.cos(e), -D * math.sin(a) * math.cos(e), .5 + D * math.sin(e))
    layer(canvas, render(bike(), rot("y", -10) @ rot("x", BIKE[0]), eye, (-.3, 0, .5), 6350, (2530, 1850), (.45, -.35, .85), 13, 40, BIKE[3], k))
    return canvas


def build():
    os.makedirs(OUT, exist_ok=True)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<title>Stealth Fighter Motorcycle, front</title>' + "\n".join(trace(compose(1), 1)) + "</svg>")
    open(os.path.join(OUT, "front.svg"), "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(OUT, "front.png"), output_width=W, output_height=H, dpi=300)


def preview(path, k=3):
    c = compose(k); img = np.full(c.shape + (3,), 255, np.uint8)
    for i, hx in INKS.items(): img[c == i] = [int(hx[j:j + 2], 16) for j in (5, 3, 1)]
    cv2.imwrite(path, img)


if __name__ == "__main__":
    preview(sys.argv[1]) if len(sys.argv) > 1 else build()
