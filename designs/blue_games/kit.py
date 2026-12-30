"""BLUE PHONE EDIT: drawing kit for the game shirts. Everything is laid down as flat ink, one shape per color, nothing overlapping.
Drawings use a 1500 by 1800 sheet. PAPER cuts through to the shirt."""
import math, os
import cairosvg, numpy as np, svgelements as se
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont
from shapely import affinity as af
from shapely.geometry import LineString, MultiPolygon, Point, Polygon, box
from shapely.ops import unary_union
from shapely.validation import make_valid

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
W, H, K = 1500, 1800, 3
PAPER = None
EMPTY = Polygon()


def polys(g):
    if g.is_empty: return []
    if g.geom_type == "Polygon": return [g]
    return [p for x in getattr(g, "geoms", []) for p in polys(x)]


def rings(rs):
    out = EMPTY
    for r in rs:
        if len(r) > 2:
            p = Polygon(r).buffer(0)
            out = out.symmetric_difference(p)
    return out


def pts(d, step=5):
    """SVG path text to lists of points."""
    subs, cur = [], []
    for s in se.Path(d):
        n = type(s).__name__
        if n == "Move":
            if len(cur) > 1: subs.append(cur)
            cur = [(s.end.x, s.end.y)]
        elif n in ("Line", "Close"):
            if s.end is not None: cur.append((s.end.x, s.end.y))
        else:
            L = max(4, int(s.length(error=1e-2) / step))
            cur += [(q.x, q.y) for q in (s.point(i / L) for i in range(1, L + 1))]
    if len(cur) > 1: subs.append(cur)
    return subs


def S(d): return rings(pts(d))
def P(*p): return Polygon(p).buffer(0)
def C(x, y, r, ry=None): return af.scale(Point(x, y).buffer(r, 48), 1, (ry or r) / r)
def R(x, y, w, h, r=0): return box(x + r, y + r, x + w - r, y + h - r).buffer(r, 12) if r else box(x, y, x + w, y + h)
def U(*g): return unary_union([x for x in g])


def sm(p, closed=True, n=14, t=.5):
    """Smooth curve through points."""
    p = [np.array(q, float) for q in p]; m = len(p); out = []
    for i in range(m if closed else m - 1):
        a, b, c, d = (p[(i + k) % m] if closed else p[min(max(i + k, 0), m - 1)] for k in (-1, 0, 1, 2))
        for j in range(n):
            u = j / n
            out.append(tuple(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3)))
    if not closed: out.append(tuple(p[-1]))
    return Polygon(out).buffer(0) if closed else out


def line(p, w, cap="round", join="round"):
    if isinstance(p, str): return unary_union([line(q, w, cap, join) for q in pts(p)])
    return LineString(p).buffer(w / 2, 16, cap_style=cap, join_style=join)


def taper(p, w0, w1, belly=0):
    """A stroke that changes width along its length."""
    p = np.array(p, float); d = np.gradient(p, axis=0); d /= np.maximum(np.hypot(d[:, 0], d[:, 1]), 1e-6)[:, None]
    u = np.linspace(0, 1, len(p)); w = (w0 + (w1 - w0) * u + belly * np.sin(math.pi * u)) / 2
    n = np.stack([-d[:, 1], d[:, 0]], 1) * w[:, None]
    return unary_union([Polygon([p[i] + n[i], p[i + 1] + n[i + 1], p[i + 1] - n[i + 1], p[i] - n[i]]).buffer(.3) for i in range(len(p) - 1)])


def T(g, x=0, y=0, s=1, r=0, o=(0, 0), flip=False, sy=None):
    if flip: g = af.scale(g, -1, 1, origin=o)
    return af.translate(af.rotate(af.scale(g, s, sy or s, origin=o), r, origin=o), x, y)


_f = {}
def text(s, font, size, x=0, y=0, anchor="middle", track=0):
    if font not in _f:
        fn = [f for f in os.listdir(HERE + "/fonts") if f.startswith(font)][0]
        _f[font] = TTFont(f"{HERE}/fonts/{fn}")
    f = _f[font]; gs, cm, k = f.getGlyphSet(), f.getBestCmap(), size / f["head"].unitsPerEm
    cx, out = 0, []
    for ch in s:
        g = cm[ord(ch)]; pen = DecomposingRecordingPen(gs); gs[g].draw(pen); d = []
        for op, a in pen.value:
            q = " ".join(f"{px * k + cx:.2f} {-py * k:.2f}" for px, py in a if (px, py)) if a and a[-1] is not None else ""
            if op == "qCurveTo":
                a = list(a)
                for i in range(len(a) - 1):
                    e = a[i + 1] if i == len(a) - 2 else ((a[i][0] + a[i + 1][0]) / 2, (a[i][1] + a[i + 1][1]) / 2)
                    d.append(f"Q{a[i][0] * k + cx:.2f} {-a[i][1] * k:.2f} {e[0] * k + cx:.2f} {-e[1] * k:.2f}")
            elif op == "closePath": d.append("Z")
            else: d.append({"moveTo": "M", "lineTo": "L", "curveTo": "C"}[op] + " ".join(f"{px * k + cx:.2f} {-py * k:.2f}" for px, py in a))
        if d:
            rs = [Polygon(r).buffer(0) for r in pts(" ".join(d), 4) if len(r) > 2]
            area = lambda r: sum(r[i][0] * r[i - 1][1] - r[i - 1][0] * r[i][1] for i in range(len(r)))
            raw = [r for r in pts(" ".join(d), 4) if len(r) > 2]
            big = max(raw, key=lambda r: abs(area(r))); sg = area(big) > 0
            g_ = unary_union([Polygon(r).buffer(0) for r in raw if (area(r) > 0) == sg])
            holes = [Polygon(r).buffer(0) for r in raw if (area(r) > 0) != sg]
            out.append(g_.difference(unary_union(holes)) if holes else g_)
        cx += f["hmtx"][g][0] * k + track * size
    cx -= track * size
    return af.translate(unary_union(out), x - {"start": 0, "middle": cx / 2, "end": cx}[anchor], y)


def fit(g, x0, x1, y0=None, y1=None):
    """Scale lettering to fill a box."""
    a, b, c, d = g.bounds; sx = (x1 - x0) / (c - a); sy = sx if y0 is None or y1 is None else (y1 - y0) / (d - b)
    g = af.scale(g, sx, sy, origin=(a, b))
    return af.translate(g, x0 - a, (y0 if y0 is not None else b) - b)


def warp(g, fn, step=14):
    g = g.segmentize(step)
    m = lambda c: [fn(x, y) for x, y in c]
    return unary_union([Polygon(m(p.exterior.coords), [m(i.coords) for i in p.interiors]).buffer(0) for p in polys(g)])


def arch(g, rise, mid=750, half=650, grow=0):
    """Bow lettering upward in the middle. grow makes the sides taller from the top."""
    top, bot = g.bounds[1], g.bounds[3]
    def f(x, y):
        u = (x - mid) / half; v = (bot - y) / (bot - top)
        return x, y - rise * (1 - u * u) + 0 - grow * u * u * v
    return warp(g, f)


def shear(g, k): 
    b = g.bounds[3]; return warp(g, lambda x, y: (x + (b - y) * k, y), 1e9)


def extrude(g, dx, dy, n=None):
    n = n or max(2, int(max(abs(dx), abs(dy)) / 1.3))
    return unary_union([af.translate(g, dx * i / n, dy * i / n) for i in range(n + 1)])


def dots(area, gap, rad, ang=45):
    """Halftone. rad(x, y) gives how full each dot is, nought to one."""
    a, b, c, d = area.bounds; q = math.radians(ang); mx, my = (a + c) / 2, (b + d) / 2; n = int(math.hypot(c - a, d - b) / gap / 2) + 2
    o = []
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            x = mx + (i * math.cos(q) - j * math.sin(q)) * gap; y = my + (i * math.sin(q) + j * math.cos(q)) * gap
            if a - gap < x < c + gap and b - gap < y < d + gap:
                r = min(1.3, rad(x, y)) * gap * .62
                if r > 2.6: o.append(Point(x, y).buffer(r, 6))
    return unary_union(o).intersection(area)


def rays(x, y, r0, r1, n, fill=.5, a0=0):
    o = []
    for i in range(n):
        a = a0 + 2 * math.pi * i / n; h = math.pi / n * fill
        o.append(P(*[(x + r * math.cos(b), y + r * math.sin(b)) for r, b in ((r0, a - h * .6), (r1, a - h), (r1, a + h), (r0, a + h * .6))]))
    return unary_union(o)


def grime(area, scale=60, level=0, seed=1, octaves=4, res=4):
    """Blotchy worn texture inside an area."""
    from skimage import measure
    from scipy.ndimage import zoom
    a, b, c, d = area.bounds; w, h = int((c - a) / res) + 3, int((d - b) / res) + 3
    rng = np.random.default_rng(seed); z = np.zeros((h, w)); s, amp = scale / res, 1
    for _ in range(octaves):
        g = rng.standard_normal((int(h / s) + 4, int(w / s) + 4)); z += amp * zoom(g, s + .01, order=3)[:h, :w] if s >= 1 else 0; s /= 2; amp *= .6
    z = np.pad(z, 1, constant_values=-99)
    rs = [[(a + (x - 1) * res, b + (y - 1) * res) for y, x in q] for q in measure.find_contours(z, level) if len(q) > 6]
    return rings_fast(rs).intersection(area)


def rings_fast(rs):
    ps = sorted((Polygon(r).buffer(0) for r in rs), key=lambda p: -p.area); out, ins = [], []
    from shapely.strtree import STRtree
    t = STRtree(ps); depth = []
    for i, p in enumerate(ps):
        q = p.representative_point(); depth.append(sum(1 for j in t.query(q) if j < i and ps[j].contains(q)))
    return unary_union([p for p, k in zip(ps, depth) if k % 2 == 0]).difference(unary_union([p for p, k in zip(ps, depth) if k % 2])) if max(depth, default=0) < 2 else rings_slow(ps, depth)


def rings_slow(ps, depth):
    out = EMPTY
    for k in range(max(depth) + 1):
        u = unary_union([p for p, q in zip(ps, depth) if q == k]); out = out.union(u) if k % 2 == 0 else out.difference(u)
    return out


class Art:
    def __init__(self, line_ink, w=9): self.ink, self.k, self.w = {}, line_ink, w; self.clip = None

    def put(self, g, ink, w=None, edge=0):
        """Lay a shape. w draws an outline in the line ink, edge cuts a gap round it down to the shirt."""
        if self.clip is not None: g = g.intersection(self.clip)
        if edge: self.put(g.buffer(edge, join_style="mitre", mitre_limit=2), PAPER)
        for c in self.ink:
            if c != ink: self.ink[c] = self.ink[c].difference(g)
        if ink: self.ink[ink] = self.ink.get(ink, EMPTY).union(g)
        if w: self.out(g, w)
        return g

    def out(self, g, w=None):
        w = w or self.w; self.put(unary_union([p.boundary for p in polys(g)]).buffer(w / 2, 8) if not g.is_empty else g, self.k)

    def ln(self, p, w=None, ink=0): self.put(line(p, w or self.w), self.k if ink == 0 else ink)

    def wear(self, seed=3, level=1.75, scale=26):
        """Light worn in print, small specks cut out."""
        g = grime(box(0, 0, W, H), scale, level, seed, 3, 4)
        for c in self.ink: self.ink[c] = self.ink[c].difference(g)

    def settle(self, m=36):
        """Scale and center the whole drawing on the sheet, sitting high like a chest print."""
        a, b, c, d = self.bounds(); s = min((W - 2 * m) / (c - a), (H - 2 * m) / (d - b))
        for k in self.ink: self.ink[k] = af.translate(af.scale(self.ink[k], s, s, origin=(a, b)), (W - (c - a) * s) / 2 - a, m - b)

    def svg(self, title, bg=None):
        self.settle(); o = []
        for c, g in self.ink.items():
            d = []; g = unary_union(polys(make_valid(g)))
            for p in polys(g.buffer(-.35).buffer(.35).simplify(.18)):
                if p.area < 14: continue
                for r in [p.exterior, *[i for i in p.interiors if Polygon(i).area > 10]]:
                    d.append("M" + "L".join(f"{x * K:.0f} {y * K:.0f}" for x, y in r.coords[:-1]) + "Z")
            if d: o.append(f'<path d="{"".join(d)}" fill="{c}" fill-rule="evenodd"/>')
        b = f'<rect width="{W * K}" height="{H * K}" fill="{bg}"/>' if bg else ""
        return (f'<svg xmlns="http://www.w3.org/2000/svg" data-separated="yes" width="{W * K}" height="{H * K}" viewBox="0 0 {W * K} {H * K}">'
                f"<title>{title.replace("&", "&amp;")}</title>{b}{''.join(o)}</svg>")

    def bounds(self):
        b = np.array([g.bounds for g in self.ink.values() if not g.is_empty]); return b[:, 0].min(), b[:, 1].min(), b[:, 2].max(), b[:, 3].max()
