#!/usr/bin/env python3
"""ORANGE PHONE EDIT: Waffle With Anchovies. A round waffle with four anchovies laid across it,
WAFFLE WITH ANCHOVIES underneath and BREAKFAST OF CHAMPIONS below that. Front only, four inks.

Built with only numpy, Pillow, reportlab and pypdfium2: the art is one list of vector shapes,
written out as SVG and as PDF, and the PNG is rendered from that PDF. Text is outlined from
DejaVu Sans Bold by a small TrueType reader below, so no print file carries a live font.
"""
import io, json, math, os, struct, sys, tempfile, types, zipfile
import pypdfium2 as pdfium
from reportlab.pdfgen import canvas as rl_canvas
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ID = "waffle-anchovies"
OUT = os.path.join(ROOT, ID)
W, H = 4500, 5400
INK = "#1d2733"      # outlines and title
GOLD = "#e8a93c"     # waffle
TOAST = "#b5671f"    # waffle pockets and the tag line
SILVER = "#9fb4c8"   # anchovies
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


# ---------- a small TrueType outline reader ----------
class TTF:
    def __init__(self, path):
        d = self.d = open(path, "rb").read()
        n = struct.unpack(">H", d[4:6])[0]
        self.t = {d[12 + 16 * i:16 + 16 * i].decode("latin1"): struct.unpack(">II", d[20 + 16 * i:28 + 16 * i]) for i in range(n)}
        h = self.t["head"][0]
        self.upm = struct.unpack(">H", d[h + 18:h + 20])[0]
        locfmt = struct.unpack(">h", d[h + 50:h + 52])[0]
        ng = struct.unpack(">H", d[self.t["maxp"][0] + 4:self.t["maxp"][0] + 6])[0]
        lo = self.t["loca"][0]
        if locfmt == 0:
            self.loca = [struct.unpack(">H", d[lo + 2 * i:lo + 2 * i + 2])[0] * 2 for i in range(ng + 1)]
        else:
            self.loca = [struct.unpack(">I", d[lo + 4 * i:lo + 4 * i + 4])[0] for i in range(ng + 1)]
        nh = struct.unpack(">H", d[self.t["hhea"][0] + 34:self.t["hhea"][0] + 36])[0]
        hm = self.t["hmtx"][0]
        adv = [struct.unpack(">H", d[hm + 4 * i:hm + 4 * i + 2])[0] for i in range(nh)]
        self.adv = adv + [adv[-1]] * (ng - nh)
        self.cmap = self._cmap()

    def _cmap(self):
        d, c = self.d, self.t["cmap"][0]
        for i in range(struct.unpack(">H", d[c + 2:c + 4])[0]):
            pid, eid, off = struct.unpack(">HHI", d[c + 4 + 8 * i:c + 12 + 8 * i])
            s = c + off
            if pid == 3 and eid == 1 and struct.unpack(">H", d[s:s + 2])[0] == 4:
                seg = struct.unpack(">H", d[s + 6:s + 8])[0] // 2
                r = lambda k, j: struct.unpack(">H", d[s + 14 + k * 2 * seg + (2 if k else 0) + 2 * j:s + 16 + k * 2 * seg + (2 if k else 0) + 2 * j])[0]
                m = {}
                for j in range(seg):
                    end, start, delta, ro = r(0, j), r(1, j), r(2, j), r(3, j)
                    for ch in range(start, min(end, 0xFFFE) + 1):
                        if ro == 0:
                            g = (ch + delta) & 0xFFFF
                        else:
                            a = s + 14 + 3 * 2 * seg + 2 + 2 * j + ro + 2 * (ch - start)
                            g = struct.unpack(">H", d[a:a + 2])[0]
                            g = (g + delta) & 0xFFFF if g else 0
                        m[ch] = g
                return m
        raise ValueError("no unicode cmap")

    def contours(self, g):
        d = self.d
        a, b = self.loca[g], self.loca[g + 1]
        if a == b:
            return []
        p = self.t["glyf"][0] + a
        nc = struct.unpack(">h", d[p:p + 2])[0]
        p += 10
        if nc < 0:  # composite glyph, offsets only
            out = []
            while True:
                fl, gi = struct.unpack(">HH", d[p:p + 4]); p += 4
                if fl & 1:
                    dx, dy = struct.unpack(">hh", d[p:p + 4]); p += 4
                else:
                    dx, dy = struct.unpack(">bb", d[p:p + 2]); p += 2
                p += 2 if fl & 8 else 4 if fl & 0x40 else 8 if fl & 0x80 else 0
                out += [[(x + dx, y + dy, on) for x, y, on in c] for c in self.contours(gi)]
                if not fl & 0x20:
                    return out
        ends = struct.unpack(">%dH" % nc, d[p:p + 2 * nc]); p += 2 * nc
        il = struct.unpack(">H", d[p:p + 2])[0]; p += 2 + il
        n = ends[-1] + 1
        flags = []
        while len(flags) < n:
            f = d[p]; p += 1
            flags.append(f)
            if f & 8:
                flags += [f] * d[p]; p += 1
        def coords(short, same):
            v, out = 0, []
            nonlocal p
            for f in flags:
                if f & short:
                    dv = d[p]; p += 1
                    v += dv if f & same else -dv
                elif not f & same:
                    v += struct.unpack(">h", d[p:p + 2])[0]; p += 2
                out.append(v)
            return out
        xs, ys = coords(2, 16), coords(4, 32)
        out, s = [], 0
        for e in ends:
            out.append([(xs[i], ys[i], flags[i] & 1) for i in range(s, e + 1)])
            s = e + 1
        return out


def glyph_segments(font, ch, size, x0, base):
    """Quadratic outline of one character as path segments in page pixels (y down)."""
    k = size / font.upm
    P = lambda x, y: (x0 + x * k, base - y * k)
    segs = []
    for c in font.contours(font.cmap.get(ord(ch), 0)):
        pts = [(x, y, on) for x, y, on in c]
        if not pts:
            continue
        if not pts[0][2]:  # start on an on-curve point
            i = next((j for j, q in enumerate(pts) if q[2]), None)
            if i is None:
                a, b = pts[0], pts[1]
                pts.insert(0, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 1))
            else:
                pts = pts[i:] + pts[:i]
        segs.append(("M", P(*pts[0][:2])))
        ctrl = None
        for q in pts[1:] + [pts[0]]:
            if q[2]:
                segs.append(("Q", P(*ctrl), P(q[0], q[1])) if ctrl else ("L", P(q[0], q[1])))
                ctrl = None
            else:
                if ctrl:
                    mid = ((ctrl[0] + q[0]) / 2, (ctrl[1] + q[1]) / 2)
                    segs.append(("Q", P(*ctrl), P(*mid)))
                ctrl = (q[0], q[1])
        segs.append(("Z",))
    return segs


def text_width(font, t, size, track):
    return sum(font.adv[font.cmap.get(ord(c), 0)] for c in t) * size / font.upm + track * size * (len(t) - 1)


def text_shape(font, t, size, cx, base, fill, track=0.0, fatten=0.0):
    x = cx - text_width(font, t, size, track) / 2
    segs = []
    for c in t:
        segs += glyph_segments(font, c, size, x, base)
        x += font.adv[font.cmap.get(ord(c), 0)] * size / font.upm + track * size
    sh = {"segs": segs, "fill": fill, "evenodd": False}
    if fatten:
        sh.update(stroke=fill, width=fatten)
    return sh


# ---------- shape helpers, page pixels, y down ----------
def poly(pts, close=True):
    s = [("M", pts[0])] + [("L", p) for p in pts[1:]]
    return s + [("Z",)] if close else s


def ellipse(cx, cy, rx, ry, rot=0.0):
    k = 0.5523
    c, s = math.cos(rot), math.sin(rot)
    T = lambda x, y: (cx + x * c - y * s, cy + x * s + y * c)
    return [("M", T(rx, 0)),
            ("C", T(rx, k * ry), T(k * rx, ry), T(0, ry)),
            ("C", T(-k * rx, ry), T(-rx, k * ry), T(-rx, 0)),
            ("C", T(-rx, -k * ry), T(-k * rx, -ry), T(0, -ry)),
            ("C", T(k * rx, -ry), T(rx, -k * ry), T(rx, 0)), ("Z",)]


def rrect(x, y, w, h, r):
    k = 0.5523 * r
    return [("M", (x + r, y)), ("L", (x + w - r, y)), ("C", (x + w - r + k, y), (x + w, y + r - k), (x + w, y + r)),
            ("L", (x + w, y + h - r)), ("C", (x + w, y + h - r + k), (x + w - r + k, y + h), (x + w - r, y + h)),
            ("L", (x + r, y + h)), ("C", (x + r - k, y + h), (x, y + h - r + k), (x, y + h - r)),
            ("L", (x, y + r)), ("C", (x, y + r - k), (x + r - k, y), (x + r, y)), ("Z",)]


def move(segs, f):
    return [(s[0],) + tuple(f(*p) for p in s[1:]) for s in segs]


def waffle(cx, cy, r):
    out = [{"segs": ellipse(cx, cy, r, r), "fill": GOLD, "stroke": INK, "width": 56}]
    # a ring just inside the rim
    out.append({"segs": ellipse(cx, cy, r - 120, r - 120), "stroke": TOAST, "width": 30})
    step, pocket = 236, 176
    n = int(r / step) + 2
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            x, y = cx + i * step - pocket / 2, cy + j * step - pocket / 2
            far = max(math.hypot(x - cx + dx, y - cy + dy) for dx in (0, pocket) for dy in (0, pocket))
            if far < r - 150:
                out.append({"segs": rrect(x, y, pocket, pocket, 34), "fill": TOAST})
                # light catching the top edge of each pocket wall
                out.append({"segs": poly([(x + 30, y + pocket - 22), (x + pocket - 22, y + pocket - 22), (x + pocket - 22, y + 30)], False),
                            "stroke": GOLD, "width": 16})
    return out


def anchovy(cx, cy, ang, L=1560):
    """An anchovy pointing head first along ang (radians), centered at cx, cy."""
    c, s = math.cos(ang), math.sin(ang)
    T = lambda x, y: (cx + x * c - y * s, cy + x * s + y * c)
    half = L / 2
    xs = [-half + i * (L * 0.86) / 40 for i in range(41)]

    def wdt(x):
        t = (x + half) / (L * 0.86)          # 0 at the nose, 1 at the tail stalk
        if t < 0.18:
            return 104 * math.sin(t / 0.18 * math.pi / 2) ** 0.7 + 4
        return 108 - 84 * ((t - 0.18) / 0.82) ** 1.3

    stalk = xs[-1]
    top = [(x, -wdt(x)) for x in xs]
    bot = [(x, wdt(x) * 0.86) for x in reversed(xs)]
    tail = [(stalk + 70, -60), (stalk + 190, -150), (stalk + 150, -40), (stalk + 120, 0),
            (stalk + 150, 40), (stalk + 190, 150), (stalk + 70, 60)]
    body = top + tail + bot
    out = [{"segs": poly([T(*p) for p in body]), "fill": SILVER, "stroke": INK, "width": 34}]
    # silver stripe down the side
    out.append({"segs": poly([T(x, 8) for x in xs[5:36]], False), "stroke": INK, "width": 14})
    # back line
    out.append({"segs": poly([T(x, -wdt(x) * 0.55) for x in xs[8:34]], False), "stroke": INK, "width": 10})
    # gill
    gx = -half + 200
    out.append({"segs": [("M", T(gx, -78)), ("Q", T(gx + 60, 0), T(gx, 72))], "stroke": INK, "width": 22})
    # eye and mouth
    out.append({"segs": ellipse(*T(-half + 96, -22), 28, 28), "fill": INK})
    out.append({"segs": poly([T(-half + 8, 18), T(-half + 120, 30)], False), "stroke": INK, "width": 16})
    # little fins
    out.append({"segs": poly([T(-60, -wdt(-60) + 6), T(40, -wdt(40) - 70), T(150, -wdt(150) + 4)]), "fill": SILVER, "stroke": INK, "width": 20})
    out.append({"segs": poly([T(160, wdt(160) * 0.86 - 6), T(250, wdt(250) * 0.86 + 60), T(330, wdt(330) * 0.86 - 4)]), "fill": SILVER, "stroke": INK, "width": 20})
    return out


def art():
    font = TTF(FONT)
    shapes = []
    cx, cy, r = 2250, 1780, 1330
    shapes += waffle(cx, cy, r)
    ang = math.radians(-28)
    nx, ny = -math.sin(ang), math.cos(ang)  # across the fish
    for k, off in enumerate((-660, -220, 220, 660)):
        along = (-60, 70, -40, 50)[k]
        shapes += anchovy(cx + nx * off + math.cos(ang) * along, cy + ny * off + math.sin(ang) * along, ang + math.radians((-3, 2, -2, 3)[k]))
    # title, fitted to width
    track = -0.01
    for t, base, wide in (("WAFFLE WITH", 3700, 3700), ("ANCHOVIES", 4390, 4000)):
        size = 100 * wide / text_width(font, t, 100, track)
        shapes.append(text_shape(font, t, size, 2250, base, INK, track, fatten=size * 0.035))
    t = "BREAKFAST OF CHAMPIONS"
    size = 100 * 3400 / text_width(font, t, 100, 0.04)
    shapes.append(text_shape(font, t, size, 2250, 4860, TOAST, 0.04))
    return shapes


# ---------- writers ----------
def svg_d(segs):
    f = lambda p: f"{p[0]:.1f} {p[1]:.1f}"
    out = []
    for s in segs:
        out.append(s[0] + (" ".join(f(p) for p in s[1:]) if len(s) > 1 else ""))
    return "".join(out)


def to_svg(shapes):
    body = []
    for sh in shapes:
        a = [f'd="{svg_d(sh["segs"])}"', f'fill="{sh.get("fill", "none")}"']
        if sh.get("stroke"):
            a += [f'stroke="{sh["stroke"]}"', f'stroke-width="{sh["width"]:.1f}"', 'stroke-linecap="round"', 'stroke-linejoin="round"']
        body.append(f'<path {" ".join(a)}/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<title>Waffle With Anchovies, front</title>' + "\n".join(body) + "</svg>")


def to_pdf(shapes):
    """15 by 18 inch page, the same shapes, y flipped for PDF."""
    buf = io.BytesIO()
    pw, ph = 15 * 72, 18 * 72
    c = rl_canvas.Canvas(buf, pagesize=(pw, ph))
    c.setTitle("Waffle With Anchovies, front")
    c.translate(0, ph)
    c.scale(pw / W, -ph / H)
    c.setLineCap(1)
    c.setLineJoin(1)
    for sh in shapes:
        p = c.beginPath()
        cur = (0, 0)
        for s in sh["segs"]:
            if s[0] == "M":
                p.moveTo(*s[1]); cur = s[1]
            elif s[0] == "L":
                p.lineTo(*s[1]); cur = s[1]
            elif s[0] == "Q":
                (qx, qy), (ex, ey) = s[1], s[2]
                p.curveTo(cur[0] + 2 / 3 * (qx - cur[0]), cur[1] + 2 / 3 * (qy - cur[1]),
                          ex + 2 / 3 * (qx - ex), ey + 2 / 3 * (qy - ey), ex, ey); cur = s[2]
            elif s[0] == "C":
                p.curveTo(*s[1], *s[2], *s[3]); cur = s[3]
            else:
                p.close()
        fill = sh.get("fill")
        if fill:
            c.setFillColor(fill)
        if sh.get("stroke"):
            c.setStrokeColor(sh["stroke"])
            c.setLineWidth(sh["width"])
        c.drawPath(p, fill=1 if fill else 0, stroke=1 if sh.get("stroke") else 0, fillMode=0)
    c.showPage()
    c.save()
    return buf.getvalue()


def pdf_to_png(pdf_bytes, out):
    doc = pdfium.PdfDocument(pdf_bytes)
    img = doc[0].render(scale=300 / 72, fill_color=(255, 255, 255, 0)).to_pil()
    img = img.convert("RGBA").resize((W, H), Image.LANCZOS) if img.size != (W, H) else img.convert("RGBA")
    img.save(out, dpi=(300, 300), optimize=True)


def build():
    os.makedirs(OUT, exist_ok=True)
    shapes = art()
    open(os.path.join(OUT, "front.svg"), "w").write(to_svg(shapes))
    pdf = to_pdf(shapes)
    open(os.path.join(OUT, "front.pdf"), "wb").write(pdf)
    pdf_to_png(pdf, os.path.join(OUT, "front.png"))


def pack():
    """Design pack without cairosvg: PNG, SVG, PDF, STL relief and the print guide."""
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    sys.modules.setdefault("cairosvg", types.ModuleType("cairosvg"))  # make_pack only needs it for its own PDF step
    import make_pack, make_stl
    listing = json.load(open(os.path.join(OUT, "listing.json")))
    out = os.path.join(ROOT, "packs", ID + "-design-pack.zip")
    base = ID + "-design-files/"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(os.path.join(OUT, "front.png"), base + "front.png")
        z.write(os.path.join(OUT, "front.svg"), base + "front.svg")
        z.write(os.path.join(OUT, "front.pdf"), base + "front.pdf")
        with tempfile.NamedTemporaryFile(suffix=".stl") as t:
            make_stl.main(os.path.join(OUT, "front.png"), t.name)
            z.write(t.name, base + "3d/front-relief.stl")
        z.writestr(base + "print-guide.pdf", make_pack.guide_pdf(listing["design_name"], listing, ["front"], None))
    print(out, os.path.getsize(out))


if __name__ == "__main__":
    pack() if sys.argv[1:] == ["pack"] else build()
