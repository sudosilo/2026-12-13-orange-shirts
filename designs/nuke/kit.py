"""Drawing kit for the Nuke series. Everything is a flat path in one of three inks.
"W" is bare shirt: it erases whatever is behind it, so white objects cover things properly."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools"))
import skia
import svgelements as se
from screenprint import svg_d, to_skia
import textpath as tp

W, H = 4500, 5400
INK, RED, ORG = "#1d2733", "#c8202a", "#f08c1a"
K = 0.5523
UN, DI, IN = skia.PathOp.kUnion_PathOp, skia.PathOp.kDifference_PathOp, skia.PathOp.kIntersect_PathOp


def P(d): return to_skia(se.Path(d))
def op(a, b, k):
    r = skia.Op(a, b, k)
    return a if r is None else r
def join(ps):
    o = skia.Path()
    for p in ps: o = op(o, p, UN)
    return o
def E(x, y, rx, ry):
    p = skia.Path(); p.moveTo(x + rx, y)
    p.cubicTo(x + rx, y + ry * K, x + rx * K, y + ry, x, y + ry)
    p.cubicTo(x - rx * K, y + ry, x - rx, y + ry * K, x - rx, y)
    p.cubicTo(x - rx, y - ry * K, x - rx * K, y - ry, x, y - ry)
    p.cubicTo(x + rx * K, y - ry, x + rx, y - ry * K, x + rx, y)
    p.close(); return p
def C(x, y, r): return E(x, y, r, r)
def R(x0, y0, x1, y1, r=0):
    r = min(r, (x1 - x0) / 2, (y1 - y0) / 2); k = r * (1 - K)
    p = skia.Path(); p.moveTo(x0 + r, y0); p.lineTo(x1 - r, y0)
    p.cubicTo(x1 - k, y0, x1, y0 + k, x1, y0 + r); p.lineTo(x1, y1 - r)
    p.cubicTo(x1, y1 - k, x1 - k, y1, x1 - r, y1); p.lineTo(x0 + r, y1)
    p.cubicTo(x0 + k, y1, x0, y1 - k, x0, y1 - r); p.lineTo(x0, y0 + r)
    p.cubicTo(x0, y0 + k, x0 + k, y0, x0 + r, y0); p.close(); return p
def limb(x1, y1, r1, x2, y2, r2):
    """Tapered capsule between two circles."""
    d = math.hypot(x2 - x1, y2 - y1); a = math.atan2(y2 - y1, x2 - x1); f = math.acos((r1 - r2) / d)
    q = skia.Path()
    for i, (x, y, r, s) in enumerate(((x1, y1, r1, 1), (x2, y2, r2, 1), (x2, y2, r2, -1), (x1, y1, r1, -1))):
        pt = (x + r * math.cos(a + s * f), y + r * math.sin(a + s * f))
        q.moveTo(*pt) if i == 0 else q.lineTo(*pt)
    q.close()
    return join([C(x1, y1, r1), C(x2, y2, r2), q])
def stroke(p, w):
    o = skia.Path()
    skia.Paint(Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeJoin=skia.Paint.kRound_Join,
               StrokeCap=skia.Paint.kRound_Cap).getFillPath(p, o)
    s = skia.Simplify(o)
    return o if s is None else s
def moved(p, dx, dy):
    q = skia.Path(p); q.offset(dx, dy); return q


class Art:
    def __init__(s): s.L = []
    def f(s, p, c):
        s.L.append((p, c)); return s
    def l(s, d, w=30, c=INK):
        return s.f(stroke(P(d) if isinstance(d, str) else d, w), c)
    def o(s, p, c="W", w=36, sh=None, hi=None):
        """Filled, outlined shape. sh=(dx,dy,color) leaves a shadow edge, hi the same for a highlight."""
        if isinstance(p, str): p = P(p)
        s.f(p, c)
        for e in (sh, hi):
            if e: s.f(op(p, moved(p, e[0], e[1]), DI), e[2])
        if w: s.f(stroke(p, w), INK)
        return s
    def clip(s, inside, d, w, c=INK):
        return s.f(op(stroke(P(d), w), inside, IN), c)
    def add(s, a, x=0, y=0, rot=0, sx=1, sy=None, skew=0):
        m = skia.Matrix(); m.setTranslate(x, y); m.preRotate(rot)
        if skew: m.preSkew(0, skew)
        m.preScale(sx, abs(sx) if sy is None else sy)
        for p, c in a.L:
            q = skia.Path(p); q.transform(m); s.L.append((q, c))
        return s
    def bounds(s):
        r = None
        for p, c in s.L:
            b = p.computeTightBounds()
            if b.isEmpty(): continue
            r = [b.left(), b.top(), b.right(), b.bottom()] if r is None else [min(r[0], b.left()), min(r[1], b.top()), max(r[2], b.right()), max(r[3], b.bottom())]
        return r
    def resolve(s):
        """Paint order with bare shirt cut out of everything under it."""
        bare, out = skia.Path(), []
        for p, c in reversed(s.L):
            if c == "W": bare = op(bare, p, UN); continue
            vis = op(p, bare, DI)
            if not vis.isEmpty(): out.append((vis, c))
        return out[::-1]
    def text(s, t, size, x, y, c=INK, anchor="middle"):
        return s.f(P(tp.path(t, size, x, y, "Inter-Black", anchor)), c)
    def arrow(s, d, tip, ang, w=54, size=190, c=RED):
        """Fat outlined arrow: shaft path d, head at tip pointing along ang degrees."""
        t = math.radians(ang); ux, uy = math.cos(t), math.sin(t)
        bx, by = tip[0] - ux * size, tip[1] - uy * size; n = size * .72
        head = P(f"M{tip[0]} {tip[1]} L{bx - uy * n} {by + ux * n} L{bx + uy * n} {by - ux * n} Z")
        sh = stroke(P(d), w); a = join([sh, head])
        s.f(stroke(a, 56), INK); s.f(a, c); return s
    def ticks(s, x, y, r, angles, ln=130, w=36):
        for a in angles:
            t = math.radians(a); c, q = math.cos(t), math.sin(t)
            s.l(f"M{x + r * c} {y + r * q} L{x + (r + ln) * c} {y + (r + ln) * q}", w)
        return s


SK = 34   # hand line weight


def sleeve(a, x, y, w, ln):
    """Cuff and sleeve hanging down from x, y."""
    a.o(f"M{x - w * .62} {y + 90} L{x + w * .62} {y + 90} L{x + w * .78} {y + ln} L{x - w * .78} {y + ln} Z", RED, SK)
    a.l(f"M{x + w * .3} {y + 210} C{x + w * .36} {y + 290} {x + w * .4} {y + 330} {x + w * .4} {y + ln - 40}", 22)
    a.o(R(x - w * .72, y, x + w * .72, y + 150, 70), "W", SK, (-46, -34, ORG))


def point():
    """Gloved hand pointing up, fingertip at 0,0."""
    a = Art()
    sleeve(a, 60, 830, 400, 560)
    palm = P("M-120 470 C-190 600 -190 760 -110 860 L250 860 C360 760 400 640 385 500 L300 400 L-60 420 Z")
    a.o(join([palm, limb(0, 84, 84, 0, 560, 100)]), "W", SK, (-44, -8, ORG))
    a.o(limb(-60, 720, 125, -285, 470, 78), "W", SK, (-10, -46, ORG))
    hollow = op(join([palm, limb(0, 84, 84, 0, 560, 100)]), stroke(join([palm, limb(0, 84, 84, 0, 560, 100)]), SK), DI)
    a.f(op(hollow, join([C(20, 690, 150), R(-20, 520, 160, 700)]), IN), "W")
    a.f(op(limb(-60, 720, 125 - SK / 2, -285, 470, 78 - SK / 2), R(-150, 560, 200, 900), IN), "W")
    a.l("M-20 790 C25 750 40 700 35 650", 24)
    for x, y, r, ln in ((345, 470, 72, 150), (250, 425, 82, 190), (140, 405, 88, 210)):
        a.o(limb(x, y, r, x - 14, y + ln, r * .94), "W", SK, (-34, -14, ORG))
    a.l("M-34 300 C-10 316 26 316 50 300", 20)
    return a


def fist(thumb="over"):
    """Gloved fist round a vertical rod at x=0, fingers centred on y=0, arm to the right."""
    a = Art()
    s = Art(); sleeve(s, 0, 0, 400, 620)
    a.add(s, 430, 10, -90)
    a.o(R(-60, -330, 470, 340, 170), "W", SK, (-10, -60, ORG))
    if thumb == "up":
        a.o(limb(190, -250, 120, 20, -480, 86), "W", SK, (-10, -40, ORG))
    for y, x in ((-235, -150), (-78, -180), (79, -172), (232, -130)):
        a.o(limb(x, y, 84, 150, y, 80), "W", SK, (-6, -34, ORG))
    if thumb == "over":
        a.o(limb(300, -190, 120, 20, -330, 80), "W", SK, (-6, -40, ORG))
    return a


def mass(a, ps, curls=(), glow=(), shift=.34):
    """Billowing smoke: one silhouette, scalloped shadow, brush curls (x, y, r, dx, dy) and bare highlights."""
    body = join([C(*q) for q in ps])
    a.f(stroke(body, 84), INK); a.f(body, RED)
    a.f(op(join([C(x - r * .1, y - r * shift, r * .97) for x, y, r in ps]), body, IN), ORG)
    for x, y, r, dx, dy in glow: a.f(op(op(C(x, y, r), C(x + dx, y + dy, r), DI), body, IN), "W")
    for x, y, r, dx, dy in curls: a.f(op(op(C(x, y, r), C(x + dx, y + dy, r), DI), body, IN), INK)


def cloud():
    """The explosion, 3300 wide, x centred on 0, y 0 to 2480."""
    a = Art()
    stem = P("M-560 1000 C-380 1300 -330 1620 -400 1900 C-460 2130 -640 2290 -900 2420 L900 2420 C640 2290 460 2130 400 1900 C330 1620 380 1300 560 1000 Z")
    a.f(stroke(stem, 84), INK); a.f(stem, RED)
    # fire climbing the stem, tapered tongues
    for d, c in (("M-700 2420 C-420 2200 -330 1900 -320 1640 C-300 1480 -330 1330 -420 1150 L-150 1150 C-190 1400 -130 1500 -150 1740 C-170 2000 -260 2200 -330 2420 Z", ORG),
                 ("M-130 2420 C-40 2150 -20 1900 -40 1650 C-55 1480 -40 1330 -70 1150 L150 1150 C110 1350 150 1500 130 1700 C115 1950 170 2200 200 2420 Z", ORG),
                 ("M420 2420 C300 2150 240 1950 250 1700 C255 1500 270 1330 320 1150 L400 1150 C320 1400 300 1600 325 1800 C345 2050 440 2230 560 2420 Z", ORG),
                 ("M-262 1950 C-215 1750 -232 1550 -270 1330 C-180 1540 -175 1760 -262 1950 Z", "W"),
                 ("M40 2180 C15 1950 65 1750 35 1480 C105 1720 85 1980 40 2180 Z", "W"),
                 ("M-215 2330 C-110 2050 -80 1800 -110 1450 C-50 1800 -90 2100 -215 2330 Z", INK),
                 ("M230 2330 C160 2050 170 1800 200 1450 C200 1800 210 2100 230 2330 Z", INK)):
        a.f(op(P(d), stem, IN), c)
    # collar of smoke round the stem
    mass(a, [(-560, 1590, 105), (-420, 1650, 140), (-210, 1690, 150), (30, 1700, 165), (270, 1680, 145), (450, 1640, 130), (580, 1580, 95)],
         [(-300, 1690, 130, 26, 30), (60, 1720, 140, 26, 32), (360, 1680, 115, 22, 28)])
    # dark underside of the cap
    a.o(E(0, 1130, 1150, 230), INK, 60)
    a.f(op(E(0, 1190, 1000, 190), E(0, 1130, 1060, 190), DI), RED)
    # cap
    mass(a, [(-40, 420, 420), (-470, 440, 330), (420, 470, 350), (-840, 590, 290), (800, 620, 300), (-1180, 760, 250), (1150, 800, 260), (-1430, 930, 190),
             (1420, 960, 200), (-1230, 1010, 200), (-950, 1050, 220), (-640, 1080, 240), (-300, 1090, 260), (70, 1110, 250), (420, 1090, 260), (760, 1060, 230),
             (1040, 1040, 210), (1260, 1040, 180), (0, 800, 520), (-700, 800, 330), (700, 830, 330)],
         [(-470, 560, 330, 44, 58), (330, 600, 330, 44, 58), (-880, 800, 250, 38, 50), (-90, 830, 280, 40, 54), (740, 850, 250, 38, 48), (-1190, 950, 190, 30, 38),
          (1130, 990, 180, 28, 36), (-520, 1010, 200, 32, 40), (330, 1020, 200, 32, 40)],
         [(-60, 430, 350, 40, 52), (-840, 610, 225, 28, 36), (-1420, 940, 135, 22, 26), (780, 640, 230, 26, 34)], .3)
    # dust rolling out along the ground
    mass(a, [(-620, 2230, 190), (610, 2230, 190), (-1580, 2400, 130), (1580, 2400, 130), (-1370, 2350, 180), (1370, 2350, 180), (-1080, 2280, 230), (1080, 2280, 230),
             (-780, 2360, 220), (790, 2360, 220), (-450, 2370, 190), (470, 2370, 190), (-160, 2390, 170), (150, 2390, 170)],
         [(-1040, 2380, 200, 32, 40), (900, 2390, 200, 32, 40), (-600, 2380, 160, 28, 34), (1350, 2430, 150, 26, 32), (-1390, 2430, 140, 24, 30), (430, 2400, 150, 26, 32), (-60, 2430, 140, 24, 30)],
         [(-1090, 2270, 180, 24, 30), (600, 2230, 145, 20, 26), (1120, 2270, 175, 24, 30)])
    a.f(R(-2200, 2440, 2200, 3000), "W")
    a.l("M-1780 2440 L1780 2440", 56)
    # debris
    for x, y, r in ((-1760, 2180, 34), (-1640, 2060, 22), (1740, 2150, 32), (1650, 2020, 20), (-1000, 1700, 26), (980, 1740, 24), (-860, 1500, 16), (1120, 1560, 18)): a.f(C(x, y, r), INK)
    return a


def compose(obj, box=(3700, 2230)):
    page = Art().add(cloud(), W / 2, 210)
    x0, y0, x1, y1 = obj.bounds()
    k = min(box[0] / (x1 - x0), box[1] / (y1 - y0), 1.25)
    top = 2810 + (box[1] - (y1 - y0) * k) / 2
    page.add(obj, W / 2 - (x0 + x1) / 2 * k, top - y0 * k, 0, k)
    return page


def svg(page, title):
    body = "\n".join(f'<path d="{svg_d(p)}" fill="{c}" fill-rule="{"evenodd" if p.getFillType() == skia.PathFillType.kEvenOdd else "nonzero"}"/>' for p, c in page.resolve())
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><title>{title}, front</title>\n{body}</svg>'
