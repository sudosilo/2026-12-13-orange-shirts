"""Turns a painted Art page into clean, non overlapping ink layers with shapely. Used for crowded art that skia path ops cannot separate."""
import math
import skia
from shapely import make_valid, union_all
from shapely.geometry import Polygon


def rings(path, step=9.0):
    out, cur = [], []
    it = skia.Path.Iter(path, False)
    while True:
        v, p = it.next()
        if v == skia.Path.kDone_Verb: break
        if v == skia.Path.kMove_Verb:
            if len(cur) > 2: out.append(cur)
            cur = [(p[0].x(), p[0].y())]; continue
        if v == skia.Path.kClose_Verb: continue
        q = [(a.x(), a.y()) for a in p]
        if v == skia.Path.kLine_Verb: cur.append(q[1]); continue
        L = sum(math.dist(a, b) for a, b in zip(q, q[1:])); n = max(3, min(60, int(L / step) + 2)); w = it.conicWeight() if v == skia.Path.kConic_Verb else 1
        for i in range(1, n + 1):
            t = i / n; u = 1 - t
            if len(q) == 4: c = (u**3, 3*u*u*t, 3*u*t*t, t**3)
            else: c = (u*u, 2*u*t*w, t*t)
            s = sum(c); cur.append((sum(k*a[0] for k, a in zip(c, q)) / s, sum(k*a[1] for k, a in zip(c, q)) / s))
    if len(cur) > 2: out.append(cur)
    return out

def shape(path):
    g = Polygon()
    for r in rings(path):
        g = g.symmetric_difference(make_valid(Polygon(r)))
    return polys(g.buffer(0))
def polys(g):
    if g.geom_type in ("Polygon", "MultiPolygon"): return g
    return union_all([x for x in getattr(g, "geoms", []) if x.geom_type in ("Polygon", "MultiPolygon")])

def layers(art, order):
    """Top down: each shape keeps only what nothing above it covers."""
    seen, ink = Polygon(), {c: [] for c in order}
    for p, c in reversed(art.L):
        s = shape(p)
        if s.is_empty: continue
        if c != "W":
            v = polys(s.difference(seen))
            if not v.is_empty: ink[c].append(v)
        seen = polys(seen.union(s))
    out = {}
    for c, v in ink.items():
        g = union_all(v).buffer(.05).buffer(-.05)
        out[c] = [q for q in (g.geoms if g.geom_type == "MultiPolygon" else [g]) if q.buffer(-1.6).area > 0]
    return out

def d(ps):
    f = lambda r: "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in list(r.coords)[:-1]) + "Z"
    return "".join(f(p.exterior) + "".join(f(h) for h in p.interiors if Polygon(h).area > 6) for p in ps)

def svg(art, order, title, w, h):
    b = "\n".join(f'<path d="{d(p)}" fill="{c}" fill-rule="evenodd"/>' for c, p in layers(art, order).items())
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" data-separated="yes"><title>{title}, front</title>\n{b}</svg>'
