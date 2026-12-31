#!/usr/bin/env python3
"""ORANGE PHONE EDIT: two pickle shirts. Front only, four inks each.

Cucumber With Life Experience: a tired pickle with bags under its eyes holding a mug of coffee,
JUST A CUCUMBER over WITH LIFE EXPERIENCE.
Pickle Jet: an airliner whose fuselage is a pickle, with silver wings, its stem nub as the nose
cone and engines whose intakes are pickle slices. No words anywhere.

Reuses the TrueType outline reader and shape helpers from waffle_anchovies.py, so the art is one
list of vector shapes written out as SVG and PDF, and the PNG is rendered from that PDF.
Run: python3 -I designs/pickle_shirts.py, then python3 -I designs/pickle_shirts.py pack
"""
import io, json, math, os, random, sys, tempfile, types, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import waffle_anchovies as wa
from reportlab.pdfgen import canvas as rl_canvas

ROOT = os.path.dirname(HERE)
W, H = wa.W, wa.H
INK = "#1f2a1c"      # outlines, pupils, title
GREEN = "#5f8f34"    # pickle skin
LIGHT = "#b8d47a"    # bumps, shine, portholes, mug
SILVER = "#a9b7c2"   # wings, tail and engines on the jet
ellipse, poly, rrect = wa.ellipse, wa.poly, wa.rrect


# ---------- a pickle body ----------
def pickle(cx, cy, ang, L, R, seed, bend=60, bumps=34, avoid=None, ridges=True):
    """A pickle lying along ang (radians, nose toward +x before turning), centered at cx, cy.
    Returns (shapes, T, width) where T maps local x along, y across to the page."""
    c, s = math.cos(ang), math.sin(ang)
    T = lambda x, y: (cx + x * c - y * s, cy + x * s + y * c)
    half = L / 2
    rnd = random.Random(seed)
    wob = [(rnd.uniform(8, 18), rnd.uniform(0, 6.28), rnd.randint(5, 9)) for _ in range(2)]

    def mid(x):  # a gentle banana curve
        t = x / half
        return -bend * (1 - t * t)

    def wdt(x):
        t = abs(x / half)
        base = R * max(0.0, 1 - t ** 2.4) ** (1 / 2.4)
        return base + sum(a * math.sin(k * x / half * math.pi + p) for a, p, k in wob) * (base / R)

    n = 90
    xs = [-half + L * i / n for i in range(n + 1)]
    top = [(x, mid(x) - wdt(x)) for x in xs]
    bot = [(x, mid(x) + wdt(x) * 0.95) for x in reversed(xs)]
    out = [{"segs": poly([T(*p) for p in top + bot]), "fill": GREEN, "stroke": INK, "width": 44}]
    # shine along the top
    out.append({"segs": poly([T(x, mid(x) - wdt(x) * 0.6) for x in xs[14:77]], False), "stroke": LIGHT, "width": R * 0.09})
    # bumps
    for _ in range(bumps * 4):
        if len([o for o in out if o.get("bump")]) >= bumps:
            break
        x = rnd.uniform(-half * 0.82, half * 0.82)
        v = rnd.uniform(-0.8, 0.8)
        y = mid(x) + v * wdt(x)
        if avoid and avoid(x, y):
            continue
        r = rnd.uniform(R * 0.035, R * 0.06)
        out.append({"segs": ellipse(*T(x, y), r * 1.3, r, ang), "fill": LIGHT, "stroke": INK, "width": 10, "bump": True})
    # long faint ridges
    for v in ((-0.25, 0.3) if ridges else ()):
        out.append({"segs": poly([T(x, mid(x) + v * wdt(x)) for x in xs[20:71]], False), "stroke": INK, "width": 9})
    for o in out:
        o.pop("bump", None)
    return out, T, mid, wdt


# ---------- shirt one: cucumber with life experience ----------
def tired_eye(x, y, r):
    out = [{"segs": ellipse(x, y, r, r * 1.08), "fill": LIGHT, "stroke": INK, "width": 26}]
    out.append({"segs": ellipse(x + r * 0.08, y + r * 0.42, r * 0.36, r * 0.36), "fill": INK})
    # the heavy lid covers the top half
    lid = [(x - r * 1.06, y + r * 0.08)]
    lid += [(x + r * 1.06 * math.cos(a), y - r * 1.1 * math.sin(a)) for a in [math.pi - i * math.pi / 24 for i in range(25)]]
    lid += [(x + r * 1.06, y + r * 0.02)]
    out.append({"segs": poly(lid), "fill": GREEN, "stroke": INK, "width": 26})
    # bags, two of them
    for k, d in enumerate((1.32, 1.62)):
        w = r * (0.9 - 0.18 * k)
        out.append({"segs": [("M", (x - w, y + r * (d - 0.16))), ("Q", (x, y + r * (d + 0.2)), (x + w, y + r * (d - 0.16)))],
                    "stroke": INK, "width": 22 - 6 * k})
    return out


def cucumber_art():
    font = wa.TTF(wa.FONT)
    shapes = []
    pcx, pcy = 2250, 1880
    body, T, mid, wdt = pickle(pcx, pcy, math.radians(-84), 2900, 600, seed=7, bend=-50, bumps=30,
                               avoid=lambda x, y: (420 < x < 1150 and abs(y) < 470) or (-950 < x < -60 and abs(y) < 360),
                               ridges=False)
    shapes += body
    # face, near the top end (the nose end points up)
    fx, fy = T(760, 0)
    for dx in (-250, 250):
        shapes += tired_eye(fx + dx, fy - 40, 150)
    # flat, slightly let down mouth
    shapes.append({"segs": [("M", (fx - 160, fy + 330)), ("Q", (fx, fy + 300), (fx + 160, fy + 350))], "stroke": INK, "width": 30})
    # arms and a mug of coffee held in front
    mx, my = pcx - 30, pcy + 420
    for side in (-1, 1):
        sx, sy = pcx + side * 560, pcy + 160
        shapes.append({"segs": [("M", (sx, sy)), ("Q", (sx + side * 170, sy + 340), (mx + side * 200, my + 130))], "stroke": INK, "width": 46})
    mug = rrect(mx - 250, my - 120, 500, 560, 70)
    shapes.append({"segs": ellipse(mx + 300, my + 160, 120, 150), "stroke": INK, "width": 60})
    shapes.append({"segs": ellipse(mx + 300, my + 160, 120, 150), "stroke": LIGHT, "width": 22})
    shapes.append({"segs": mug, "fill": LIGHT, "stroke": INK, "width": 40})
    shapes.append({"segs": ellipse(mx, my - 112, 236, 54), "fill": INK})
    for k, dx in enumerate((-110, 20, 140)):
        x0 = mx + dx
        shapes.append({"segs": [("M", (x0, my - 200)), ("C", (x0 - 60, my - 300), (x0 + 60, my - 380), (x0, my - 480 - 40 * k))],
                       "stroke": INK, "width": 20})
    # hands over the mug
    for side in (-1, 1):
        shapes.append({"segs": ellipse(mx + side * 225, my + 150, 80, 100), "fill": GREEN, "stroke": INK, "width": 30})
    # words, fitted to width
    for t, base, wide, fill, tr in (("JUST A CUCUMBER", 4130, 3800, INK, -0.01), ("WITH LIFE EXPERIENCE", 4720, 3800, GREEN, 0.02)):
        size = 100 * wide / wa.text_width(font, t, 100, tr)
        shapes.append(wa.text_shape(font, t, size, 2250, base, fill, tr, fatten=size * 0.03))
    return shapes


# ---------- shirt two: pickle jet ----------
def pickle_slice(x, y, r, squash):
    out = [{"segs": ellipse(x, y, r * squash, r), "fill": GREEN, "stroke": INK, "width": 30}]
    out.append({"segs": ellipse(x, y, r * squash * 0.8, r * 0.8), "fill": LIGHT, "stroke": INK, "width": 12})
    for i in range(8):
        a = i * math.pi / 4 + 0.2
        sx, sy = x + r * 0.43 * squash * math.cos(a), y + r * 0.43 * math.sin(a)
        out.append({"segs": ellipse(sx, sy, r * 0.07 * squash, r * 0.12, a), "fill": INK})
    return out


def jet_art():
    shapes = []
    cx, cy, ang = 2250, 2560, math.radians(-11)
    L, R = 3500, 430
    c, s = math.cos(ang), math.sin(ang)
    T = lambda x, y: (cx + x * c - y * s, cy + x * s + y * c)
    P = lambda pts: poly([T(*p) for p in pts])
    half = L / 2
    # speed lines behind the tail
    for k, (y, ln) in enumerate(((-260, 520), (40, 700), (330, 440))):
        shapes.append({"segs": poly([T(-half - 180, y), T(-half - 180 - ln, y)], False), "stroke": INK, "width": 34})
    # far wing and far stabilizer, behind the body
    shapes.append({"segs": P([(260, -150), (-260, -150), (-620, -930), (-430, -930)]), "fill": SILVER, "stroke": INK, "width": 36})
    shapes.append({"segs": P([(-1300, -140), (-1560, -140), (-1760, -470), (-1640, -470)]), "fill": SILVER, "stroke": INK, "width": 30})
    # tail fin
    shapes.append({"segs": P([(-1050, -300), (-1620, -300), (-1840, -1180), (-1620, -1180)]), "fill": SILVER, "stroke": INK, "width": 36})
    shapes.append({"segs": P([(-1700, -1060), (-1570, -560)]), "stroke": LIGHT, "width": 26})
    # the pickle
    body, _, mid, wdt = pickle(cx, cy, ang, L, R, seed=11, bend=50, bumps=26,
                               avoid=lambda x, y: (-1150 < x < 1350 and -175 < y < 25) or x > 1250)
    shapes += body
    # stem nub as the nose cone
    shapes.append({"segs": P([(half - 30, mid(half) - 70), (half + 90, mid(half) - 46), (half + 110, mid(half) + 30), (half - 30, mid(half) + 60)]),
                   "fill": INK})
    # cockpit windows
    shapes.append({"segs": P([(1390, -190), (1540, -228), (1600, -150), (1430, -118)]), "fill": INK, "stroke": INK, "width": 16})
    shapes.append({"segs": P([(1250, -182), (1360, -196), (1395, -122), (1270, -116)]), "fill": INK, "stroke": INK, "width": 16})
    shapes.append({"segs": P([(1440, -180), (1520, -200)]), "stroke": LIGHT, "width": 14})
    # portholes
    x = -1100
    while x < 1180:
        y = -75
        shapes.append({"segs": ellipse(*T(x, y), 40, 50, ang), "fill": LIGHT, "stroke": INK, "width": 14})
        x += 170
    # near wing, over the body
    shapes.append({"segs": P([(300, 120), (-420, 120), (-1020, 1420), (-760, 1420)]), "fill": SILVER, "stroke": INK, "width": 40})
    shapes.append({"segs": P([(150, 210), (-700, 1260)]), "stroke": LIGHT, "width": 28})
    # engine under the near wing: a silver pod whose intake is a pickle slice
    ex, ey = -330, 880
    shapes.append({"segs": P([(ex - 90, ey - 250), (ex - 310, ey - 250), (ex - 330, ey - 140), (ex - 70, ey - 140)]), "fill": SILVER, "stroke": INK, "width": 26})
    shapes.append({"segs": P([(ex - 560, ey - 140), (ex + 20, ey - 175), (ex + 20, ey + 175), (ex - 560, ey + 140), (ex - 640, ey)]),
                   "fill": SILVER, "stroke": INK, "width": 34})
    shapes.append({"segs": P([(ex - 520, ey - 60), (ex - 40, ey - 80)]), "stroke": LIGHT, "width": 22})
    shapes += pickle_slice(*T(ex + 20, ey), 200, 0.56)
    # near stabilizer
    shapes.append({"segs": P([(-1260, 130), (-1560, 130), (-1840, 560), (-1680, 560)]), "fill": SILVER, "stroke": INK, "width": 32})
    return fit(shapes, 3900, 2250, 2600)


def fit(shapes, wide, cx, cy):
    """Scale and move the whole drawing so it is wide pixels across, centered at cx, cy."""
    pts = [p for sh in shapes for sg in sh["segs"] for p in sg[1:]]
    x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts)
    y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts)
    k = wide / (x1 - x0)
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    f = lambda x, y: (cx + (x - mx) * k, cy + (y - my) * k)
    out = []
    for sh in shapes:
        sh = dict(sh, segs=wa.move(sh["segs"], f))
        if "width" in sh:
            sh["width"] *= k
        out.append(sh)
    return out


# ---------- writers ----------
def to_svg(shapes, title):
    return wa.to_svg(shapes).replace("<title>Waffle With Anchovies, front</title>", f"<title>{title}, front</title>")


SHIRTS = {
    "cucumber-life-experience": ("Cucumber With Life Experience", cucumber_art),
    "pickle-jet": ("Pickle Jet", jet_art),
}


def build(only=None):
    for sid, (name, fn) in SHIRTS.items():
        if only and sid not in only:
            continue
        out = os.path.join(ROOT, sid)
        os.makedirs(out, exist_ok=True)
        shapes = fn()
        open(os.path.join(out, "front.svg"), "w").write(to_svg(shapes, name))
        pdf = pdf_titled(shapes, name)
        open(os.path.join(out, "front.pdf"), "wb").write(pdf)
        wa.pdf_to_png(pdf, os.path.join(out, "front.png"))
        print(sid, "built")


def pdf_titled(shapes, title):
    """The waffle writer, with this shirt's title in the PDF."""
    real = rl_canvas.Canvas.setTitle
    rl_canvas.Canvas.setTitle = lambda self, t: real(self, f"{title}, front")
    try:
        return wa.to_pdf(shapes)
    finally:
        rl_canvas.Canvas.setTitle = real


def pack():
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    sys.modules.setdefault("cairosvg", types.ModuleType("cairosvg"))
    import make_pack, make_stl
    for sid in SHIRTS:
        out_dir = os.path.join(ROOT, sid)
        listing = json.load(open(os.path.join(out_dir, "listing.json")))
        out = os.path.join(ROOT, "packs", sid + "-design-pack.zip")
        base = sid + "-design-files/"
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
            for f in ("front.png", "front.svg", "front.pdf"):
                z.write(os.path.join(out_dir, f), base + f)
            with tempfile.NamedTemporaryFile(suffix=".stl") as t:
                make_stl.main(os.path.join(out_dir, "front.png"), t.name)
                z.write(t.name, base + "3d/front-relief.stl")
            z.writestr(base + "print-guide.pdf", make_pack.guide_pdf(listing["design_name"], listing, ["front"], None))
        print(out, os.path.getsize(out))


if __name__ == "__main__":
    pack() if sys.argv[1:] == ["pack"] else build(sys.argv[1:] or None)
