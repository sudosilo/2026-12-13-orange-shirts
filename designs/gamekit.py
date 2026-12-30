"""ORANGE PHONE EDIT: game shirt kit.

Shared drawing tools for the video game shirt series. Every shirt is one front print,
4500 by 5400 at 300 DPI, built from a pixel art sprite, outlined type and one of six
layouts: badge, poster, cartridge, screen, sign and ticket. Three inks at most:
the dark ink plus the two accent colors of the sprite. Empty space is shirt color,
so the art is made for light shirts.
"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import cairosvg
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 4500, 5400
INK = "#1d2733"
FONT_DIR = "/usr/share/fonts/opentype/inter/"
_fonts = {}


def _font(name):
    if name not in _fonts:
        _fonts[name] = TTFont(FONT_DIR + name + ".otf")
    return _fonts[name]


def text_width(t, size, font="Inter-Black", track=0.0):
    f = _font(font)
    cmap, hmtx, upm = f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm
    adv = sum(hmtx[cmap[ord(c)]][0] for c in t if ord(c) in cmap)
    return adv * size / upm + track * size * max(len(t) - 1, 0)


def text(t, size, x, base, color=INK, font="Inter-Black", anchor="middle", track=0.0):
    """Outlined text as one filled path."""
    f = _font(font)
    gs, cmap, hmtx, upm = f.getGlyphSet(), f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm
    s = size / upm
    w = text_width(t, size, font, track)
    cx = x - (w / 2 if anchor == "middle" else w if anchor == "end" else 0)
    pen = SVGPathPen(gs)
    for c in t:
        g = cmap.get(ord(c))
        if g is None:
            continue
        gs[g].draw(TransformPen(pen, (s, 0, 0, -s, cx, base)))
        cx += hmtx[g][0] * s + track * size
    return f'<path d="{pen.getCommands()}" fill="{color}"/>'


def fit(t, max_w, max_size, font="Inter-Black", track=0.0):
    """Biggest size up to max_size that fits t in max_w."""
    w = text_width(t, max_size, font, track)
    return max_size if w <= max_w else max_size * max_w / w


def arc_text(t, cx, cy, r, size, color=INK, font="Inter-Black", top=True, track=0.06):
    """Text set on a circle. top=True reads clockwise over the top with its baseline on r.
    top=False reads left to right along the bottom with its baseline on r and the letters
    standing toward the center."""
    f = _font(font)
    gs, cmap, hmtx, upm = f.getGlyphSet(), f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm
    s = size / upm
    rr = r if top else r - size * 0.36
    advs = [hmtx[cmap[ord(c)]][0] * s if ord(c) in cmap else 0 for c in t]
    total = sum(advs) + track * size * (len(t) - 1)
    ang = -total / rr / 2
    pen = SVGPathPen(gs)
    for c, a in zip(t, advs):
        mid = ang + a / rr / 2
        g = cmap.get(ord(c))
        if g is not None:
            if top:
                rot = mid
                px, py = cx + r * math.sin(mid), cy - r * math.cos(mid)
            else:
                rot = -mid
                px, py = cx + r * math.sin(mid), cy + r * math.cos(mid)
            co, si = math.cos(rot), math.sin(rot)
            gw = hmtx[g][0]
            m = (s * co, s * si, s * si, -s * co,
                 px - s * co * gw / 2, py - s * si * gw / 2)
            gs[g].draw(TransformPen(pen, m))
        ang += (a + track * size) / rr
    return f'<path d="{pen.getCommands()}" fill="{color}"/>'


def parse_sprite(px):
    rows = [r.strip() for r in px.strip("\n").split("\n") if r.strip()]
    n = max(len(r) for r in rows)
    return [r.ljust(n, ".") for r in rows]


def sprite(spr, cx, cy, max_w, max_h, inks):
    """Draw a pixel sprite centered at cx, cy. inks maps a, b, c to colors.
    Runs of one color on a row are merged into one rectangle."""
    rows = parse_sprite(spr["px"])
    gw, gh = len(rows[0]), len(rows)
    p = math.floor(min(max_w / gw, max_h / gh))
    x0, y0 = cx - gw * p / 2, cy - gh * p / 2
    out = []
    for j, r in enumerate(rows):
        i = 0
        while i < gw:
            ch = r[i]
            if ch not in inks:
                i += 1
                continue
            k = i
            while k < gw and r[k] == ch:
                k += 1
            out.append(f'<rect x="{x0 + i * p:.0f}" y="{y0 + j * p:.0f}" width="{(k - i) * p:.0f}" height="{p:.0f}" fill="{inks[ch]}"/>')
            i = k
    return out, (x0, y0, gw * p, gh * p, p)


def wrap(t, max_chars):
    words, lines, cur = t.split(), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > max_chars:
            lines.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        lines.append(cur)
    return lines


def smart_lines(t, max_w, size, font="Inter-ExtraBold", track=0.02):
    """One line if it fits at size, else the two line split with the shortest longest line."""
    if text_width(t, size, font, track) <= max_w:
        return [t]
    words = t.split()
    best = None
    for k in range(1, len(words)):
        a, b = " ".join(words[:k]), " ".join(words[k:])
        m = max(text_width(a, size, font, track), text_width(b, size, font, track))
        if best is None or m < best[0]:
            best = (m, [a, b])
    return best[1] if best else [t]


def lines_block(lines, x, top, max_w, max_size, color, font="Inter-Black", gap=1.18, track=0.02):
    """Stack lines with one shared size that fits the longest. Returns parts and the y below."""
    size = min(fit(l, max_w, max_size, font, track) for l in lines)
    out, y = [], top
    for l in lines:
        y += size * 0.74
        out.append(text(l, size, x, y, color, font, track=track))
        y += size * (gap - 0.74)
    return out, y


def pixel_frame(x0, y0, x1, y1, t, color):
    """A stepped pixel corner frame of weight t."""
    s = t
    d = (f"M{x0 + 2 * s} {y0}H{x1 - 2 * s}V{y0 + s}H{x1 - s}V{y0 + 2 * s}H{x1}V{y1 - 2 * s}H{x1 - s}V{y1 - s}H{x1 - 2 * s}V{y1}"
         f"H{x0 + 2 * s}V{y1 - s}H{x0 + s}V{y1 - 2 * s}H{x0}V{y0 + 2 * s}H{x0 + s}V{y0 + s}H{x0 + 2 * s}Z"
         f"M{x0 + 2 * s} {y0 + s}V{y0 + 2 * s}H{x0 + s}V{y1 - 2 * s}H{x0 + 2 * s}V{y1 - s}H{x1 - 2 * s}V{y1 - 2 * s}H{x1 - s}V{y0 + 2 * s}H{x1 - 2 * s}V{y0 + s}Z")
    return f'<path d="{d}" fill="{color}" fill-rule="evenodd"/>'


def stars(points, size, color):
    out = []
    for x, y in points:
        q = size / 3
        out.append(f'<rect x="{x - q / 2:.0f}" y="{y - size / 2:.0f}" width="{q:.0f}" height="{size:.0f}" fill="{color}"/>')
        out.append(f'<rect x="{x - size / 2:.0f}" y="{y - q / 2:.0f}" width="{size:.0f}" height="{q:.0f}" fill="{color}"/>')
    return out


# Layouts. Each takes the spec and the sprite and returns svg parts.

def lay_badge(sp, spr, I):
    cx, cy, R = W / 2, 2350, 1650
    p = [f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{INK}" stroke-width="90"/>',
         f'<circle cx="{cx}" cy="{cy}" r="{R - 400}" fill="none" stroke="{I["b"]}" stroke-width="40"/>']
    title = sp["title"]
    size = min(300, 300 * 2.7 * (R - 330) / max(text_width(title, 300, track=0.06), 1)) if len(title) > 10 else 300
    p.append(arc_text(title, cx, cy, R - 330, size, INK, track=0.06))
    tag = sp.get("tag_arc") or sp["tagline"]
    tsize = min(190, 190 * 2.4 * (R - 210) / max(text_width(tag, 190, "Inter-ExtraBold", 0.05), 1))
    p.append(arc_text(tag, cx, cy, R - 150, tsize, I["b"], "Inter-ExtraBold", top=False, track=0.05))
    s, box = sprite(spr, cx, cy, 1900, 1800, I)
    p += s
    p += stars([(cx - R + 235, cy + 40), (cx + R - 235, cy + 40)], 120, I.get("c", I["b"]))
    if sp.get("sub"):
        lp, _ = lines_block([sp["sub"]], cx, cy + R + 160, 3200, 230, INK, "Inter-Bold")
        p += lp
    return p


def lay_poster(sp, spr, I):
    cx = W / 2
    p = []
    tl = sp.get("title_lines") or wrap(sp["title"], 12)
    tp_, y = lines_block(tl, cx, 600, 3600, 640, INK, gap=1.04, track=0.0)
    p += tp_
    p.append(f'<rect x="{cx - 1800}" y="{y + 40:.0f}" width="3600" height="50" fill="{I["b"]}"/>')
    top = y + 210
    s, box = sprite(spr, cx, top + 1050, 2700, 2050, I)
    p += s
    yb = box[1] + box[3] + 170
    p.append(f'<rect x="{cx - 1800}" y="{yb:.0f}" width="3600" height="50" fill="{I["b"]}"/>')
    lp, _ = lines_block(smart_lines(sp["tagline"], 3500, 270), cx, yb + 170, 3500, 300, I["b"] if sp.get("tag_color") == "b" else INK, "Inter-ExtraBold")
    p += lp
    return p


def lay_cartridge(sp, spr, I):
    x0, x1, y0, y1 = 900, 3600, 520, 4250
    notch = 260
    d = (f"M{x0 + 120} {y0}H{x1 - 120}Q{x1} {y0} {x1} {y0 + 120}V{y1}H{x1 - notch}V{y1 - 130}H{x0 + notch}V{y1}H{x0}V{y0 + 120}Q{x0} {y0} {x0 + 120} {y0}Z")
    p = [f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="80" stroke-linejoin="round"/>']
    for k in range(5):
        y = y0 + 170 + k * 70
        p.append(f'<rect x="{x0 + 330}" y="{y}" width="{x1 - x0 - 660}" height="28" fill="{INK}"/>')
    lx0, lx1, ly0, ly1 = x0 + 230, x1 - 230, y0 + 600, y1 - 420
    band = ly1 - 470
    p.append(f'<rect x="{lx0}" y="{ly0}" width="{lx1 - lx0}" height="{ly1 - ly0}" rx="70" fill="none" stroke="{INK}" stroke-width="50"/>')
    p.append(f'<path d="M{lx0} {band}H{lx1}V{ly1 - 70}Q{lx1} {ly1} {lx1 - 70} {ly1}H{lx0 + 70}Q{lx0} {ly1} {lx0} {ly1 - 70}Z" fill="{I["b"]}"/>')
    p.append(f'<rect x="{lx0}" y="{band - 25}" width="{lx1 - lx0}" height="50" fill="{INK}"/>')
    s, box = sprite(spr, (lx0 + lx1) / 2, (ly0 + band) / 2, lx1 - lx0 - 300, band - ly0 - 300, I)
    p += s
    tsz = fit(sp["title"], lx1 - lx0 - 200, 300)
    p.append(text(sp["title"], tsz, (lx0 + lx1) / 2, (band + ly1) / 2 + tsz * 0.36, INK, track=0.02))
    for k in range(3):
        p.append(f'<rect x="{x0 + 520 + k * 520}" y="{y1 - 300}" width="300" height="70" rx="20" fill="{INK}"/>')
    lp, _ = lines_block(smart_lines(sp["tagline"], 3500, 250), W / 2, y1 + 260, 3500, 280, INK, "Inter-ExtraBold")
    p += lp
    return p


def lay_screen(sp, spr, I):
    x0, x1, y0, y1 = 600, 3900, 700, 3700
    p = [pixel_frame(x0, y0, x1, y1, 80, INK),
         pixel_frame(x0 + 150, y0 + 150, x1 - 150, y1 - 150, 30, I["b"])]
    hud = sp.get("hud") or ["SCORE 000000", "HI 999999"]
    p.append(text(hud[0], 120, x0 + 260, y0 + 360, INK, "Inter-ExtraBold", anchor="start", track=0.08))
    p.append(text(hud[1], 120, x1 - 260, y0 + 360, INK, "Inter-ExtraBold", anchor="end", track=0.08))
    s, box = sprite(spr, W / 2, (y0 + y1) / 2 + 60, 2600, 2150, I)
    p += s
    tsz = fit(sp["title"], 3300, 520)
    p.append(text(sp["title"], tsz, W / 2, y1 + 200 + tsz * 0.72, INK, track=0.02))
    yy = y1 + 260 + tsz * 0.72
    lp, _ = lines_block(smart_lines("> " + sp["tagline"], 3400, 230, track=0.04), W / 2, yy, 3400, 250, I["b"], "Inter-ExtraBold", track=0.04)
    p += lp
    return p


def lay_sign(sp, spr, I):
    cx, cy, r = W / 2, 2700, 1650
    d = f"M{cx} {cy - r}L{cx + r} {cy}L{cx} {cy + r}L{cx - r} {cy}Z"
    rr = r - 190
    d2 = f"M{cx} {cy - rr}L{cx + rr} {cy}L{cx} {cy + rr}L{cx - rr} {cy}Z"
    p = [f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="110" stroke-linejoin="round"/>',
         f'<path d="{d2}" fill="none" stroke="{I["b"]}" stroke-width="60" stroke-linejoin="round"/>']
    s, box = sprite(spr, cx, cy, 1700, 1650, I)
    p += s
    tsz = fit(sp["title"], 3600, 420)
    p.append(text(sp["title"], tsz, cx, 520 + tsz * 0.72, INK, track=0.03))
    lp, _ = lines_block(smart_lines(sp["tagline"], 3500, 270), cx, cy + r + 230, 3500, 300, INK, "Inter-ExtraBold")
    p += lp
    return p


def lay_ticket(sp, spr, I):
    x0, x1, y0, y1 = 520, 3980, 1150, 3950
    tsz = fit(sp["title"], 3600, 420)
    p = [text(sp["title"], tsz, W / 2, 560 + tsz * 0.72, INK, track=0.03)]
    r = 200
    d = (f"M{x0} {y0}H{x1}V{(y0 + y1) / 2 - r}A{r} {r} 0 0 0 {x1} {(y0 + y1) / 2 + r}V{y1}H{x0}"
         f"V{(y0 + y1) / 2 + r}A{r} {r} 0 0 0 {x0} {(y0 + y1) / 2 - r}Z")
    p.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="80" stroke-linejoin="round"/>')
    sx = x0 + 2350
    for k in range(12):
        y = y0 + 150 + k * 215
        p.append(f'<rect x="{sx - 20}" y="{y}" width="40" height="120" fill="{INK}"/>')
    s_, box = sprite(spr, (x0 + sx) / 2, (y0 + y1) / 2, 1900, 2250, I)
    p += s_
    cx2, sw = (sx + x1) / 2 - 40, x1 - sx - 380
    label = sp.get("ticket_label", "ADMIT ONE")
    lp, yy = lines_block(smart_lines(label, sw, 150, "Inter-Black", 0.06), cx2, y0 + 250, sw, 150, I["b"], "Inter-Black", gap=1.15, track=0.06)
    p += lp
    p.append(f'<rect x="{cx2 - sw / 2:.0f}" y="{yy + 40:.0f}" width="{sw:.0f}" height="26" fill="{INK}"/>')
    info = sp.get("ticket_info") or ["PLAYER 1", "CONTINUES 3"]
    for k, t in enumerate(info[:2]):
        p.append(text(t, fit(t, sw, 140, "Inter-ExtraBold", 0.06), cx2, y1 - 1050 + k * 230, INK, "Inter-ExtraBold", track=0.06))
    for k in range(9):
        w = [40, 18, 18, 40, 18, 40, 40, 18, 40][k]
        p.append(f'<rect x="{cx2 - 420 + k * 100:.0f}" y="{y1 - 560}" width="{w}" height="330" fill="{INK}"/>')
    lp, _ = lines_block(smart_lines(sp["tagline"], 3500, 270), W / 2, y1 + 250, 3500, 300, INK, "Inter-ExtraBold")
    p += lp
    return p


LAYOUTS = {"badge": lay_badge, "poster": lay_poster, "cartridge": lay_cartridge,
           "screen": lay_screen, "sign": lay_sign, "ticket": lay_ticket}


def render(sp, spr, out_dir=None):
    inks = {"a": INK, "b": spr["b"], "c": spr.get("c", spr["b"])}
    parts = LAYOUTS[sp["layout"]](sp, spr, inks)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<title>{sp["name"]}, front</title>' + "".join(parts) + "</svg>")
    out_dir = out_dir or os.path.join(ROOT, sp["id"])
    os.makedirs(out_dir, exist_ok=True)
    open(os.path.join(out_dir, "front.svg"), "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(out_dir, "front.png"), output_width=W, output_height=H, dpi=300)
    return svg
