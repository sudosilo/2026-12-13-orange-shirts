#!/usr/bin/env python3
"""Bird Walk. A boardwalk seen from behind, ocean past the rail, a crowd of seagulls on the handrail
and a few flying. BIRD WALK underneath. Front only, three inks."""
import os, sys, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import cairosvg
import skia
import textpath as tp
import svgelements as se
from screenprint import svg_d, union, to_skia

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "bird-walk")
W, H = 4500, 5400
INK, SEA, WOOD = "#1d2733", "#2f7fb5", "#c98a3e"
LINE = 30
X0, X1 = 330, 4170
HORIZON, SEA_BOTTOM = 2560, 3060
RAIL_TOP, RAIL_BOT = 2330, 2410
MID_TOP, MID_BOT = 2630, 2690
DECK_TOP, DECK_FRONT, BEAM_BOT = 2960, 3220, 3300


def rrect(x0, y0, x1, y1, r):
    p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect(x0, y0, x1, y1), r, r)); return p


def wood(x0, y0, x1, y1):
    return f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="{WOOD}" stroke="{INK}" stroke-width="{LINE}" stroke-linejoin="round"/>'


def gull(x, y, face=1, s=1.0, sitting=False):
    """Seagull with feet at (x, y). face 1 looks right, -1 looks left."""
    lift = 0 if sitting else 60
    t = f'translate({x} {y}) scale({face * s} {s}) translate(0 {-lift})'
    body = BODY
    wing = "M-40 -112 C20 -128 75 -110 85 -88 C35 -55 -70 -50 -150 -68 C-120 -90 -85 -105 -40 -112 Z"
    tip = "M-108 -64 L-205 -78 L-150 -45 Z"
    beak = "M200 -178 L262 -166 L198 -152 Z"
    out = [f'<g transform="{t}">']
    if not sitting:
        out.append(f'<path d="M-5 -10 L-15 {lift} M45 -12 L50 {lift}" stroke="{WOOD}" stroke-width="18" stroke-linecap="round" fill="none"/>')
        out.append(f'<path d="M-45 {lift} L20 {lift} M20 {lift} L85 {lift}" stroke="{WOOD}" stroke-width="16" stroke-linecap="round" fill="none"/>')
    out.append(f'<path d="{tip}" fill="{INK}"/>')
    out.append(f'<path d="{body}" fill="none" stroke="{INK}" stroke-width="{LINE}" stroke-linejoin="round"/>')
    out.append(f'<path d="{wing}" fill="none" stroke="{INK}" stroke-width="22" stroke-linejoin="round"/>')
    out.append(f'<path d="{beak}" fill="{WOOD}" stroke="{INK}" stroke-width="16" stroke-linejoin="round"/>')
    out.append('<circle cx="168" cy="-180" r="13" fill="%s"/>' % INK)
    out.append('</g>')
    return "".join(out)


BODY = ("M-160 -70 C-110 -125 10 -145 85 -120 C105 -150 115 -175 125 -190 "
        "C135 -215 205 -215 210 -175 C212 -150 190 -128 165 -118 "
        "C175 -70 120 -10 30 -5 C-50 0 -120 -30 -160 -70 Z")


def silhouette(x, y, face, s, sitting):
    """Gull outline plus a margin, for knocking the sea out behind it."""
    lift = 0 if sitting else 60
    shape = union([to_skia(se.Path(BODY)), to_skia(se.Path("M200 -178 L262 -166 L198 -152 Z")),
                   to_skia(se.Path("M-108 -64 L-205 -78 L-150 -45 Z"))])
    paint = skia.Paint(Style=skia.Paint.kStroke_Style, StrokeWidth=LINE + 50, StrokeJoin=skia.Paint.kRound_Join)
    grown = skia.Path(); paint.getFillPath(shape, grown)
    shape = union([shape, grown])
    if not sitting:
        legs = skia.Path(); legs.addRect(skia.Rect(-70, -20, 110, lift + 20))
        shape = union([shape, legs])
    m = skia.Matrix(); m.setTranslate(x, y); m.preScale(face * s, s); m.preTranslate(0, -lift)
    shape.transform(m)
    return shape


def place(start, end, specs, gap=18):
    """Pack gulls left to right without touching. specs are (face, scale, sitting)."""
    out, x = [], start
    for face, sc, sit in specs:
        left, right = (205 * sc, 262 * sc) if face == 1 else (262 * sc, 205 * sc)
        cx = x + left
        if cx + right > end:
            break
        out.append((cx, face, sc, sit))
        x = cx + right + gap
    return out


def flyer(x, y, s=1.0):
    d = (f"M{x - 230 * s} {y + 40 * s} C{x - 170 * s} {y - 70 * s} {x - 60 * s} {y - 60 * s} {x} {y + 30 * s} "
         f"C{x + 60 * s} {y - 60 * s} {x + 170 * s} {y - 70 * s} {x + 230 * s} {y + 40 * s}")
    return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{34 * s:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'


def build():
    os.makedirs(OUT, exist_ok=True)
    parts = []

    # flying gulls
    parts += [flyer(1050, 1450, 1.0), flyer(1650, 1720, 0.7), flyer(3350, 1550, 0.85)]

    # ocean with wave cuts showing the shirt
    sea = rrect(X0, HORIZON, X1, SEA_BOTTOM, 0)
    rnd = random.Random(7)
    waves = []
    for i, y in enumerate(range(HORIZON + 70, SEA_BOTTOM - 40, 85)):
        x = X0 + 80 + (i % 2) * 180
        while x < X1 - 150:
            ln = rnd.randint(140, 300)
            waves.append(rrect(x, y, min(x + ln, X1 - 60), y + 18, 9))
            x += ln + rnd.randint(160, 340)
    sea = skia.Op(sea, union(waves), skia.PathOp.kDifference_PathOp)
    posts = [X0 + 20 + i * (X1 - X0 - 120) / 8 for i in range(9)]
    rnd2 = random.Random(3)
    top_specs = [(1 if i % 3 != 1 else -1, rnd2.choice((0.66, 0.7, 0.74)), i % 4 == 2) for i in range(40)]
    top = place(X0 + 10, X1 - 10, top_specs, 14)
    low = []
    for i, bay in enumerate((0, 2, 3, 5, 7)):
        cx = (posts[bay] + 80 + posts[bay + 1]) / 2 + (-30 if i % 2 else 30)
        low.append((cx, -1 if i % 2 else 1, 0.66, False))
    for cx, f, sc, sit in low:
        sea = skia.Op(sea, silhouette(cx, MID_TOP, f, sc, sit), skia.PathOp.kDifference_PathOp)
    parts.append(f'<path d="{svg_d(sea)}" fill="{SEA}" fill-rule="evenodd"/>')

    # pilings under the deck
    for x in range(X0 + 140, X1 - 100, 640):
        parts.append(wood(x, BEAM_BOT - 20, x + 110, 3640))

    # rail: posts, mid rail, top rail
    for px in posts:
        parts.append(wood(px, RAIL_TOP, px + 80, DECK_TOP + 10))
    parts.append(wood(X0, MID_TOP, X1, MID_BOT))
    parts.append(wood(X0 - 20, RAIL_TOP, X1 + 20, RAIL_BOT))

    # deck surface with planks running toward the viewer, then the front beam
    cx = W / 2
    spread = 1.06
    deck = f"M{X0} {DECK_TOP} L{X1} {DECK_TOP} L{cx + (X1 - cx) * spread} {DECK_FRONT} L{cx + (X0 - cx) * spread} {DECK_FRONT} Z"
    parts.append(f'<path d="{deck}" fill="{WOOD}" stroke="{INK}" stroke-width="{LINE}" stroke-linejoin="round"/>')
    seams = " ".join(f"M{x} {DECK_TOP} L{cx + (x - cx) * spread:.1f} {DECK_FRONT}" for x in range(X0 + 150, X1 - 60, 150))
    parts.append(f'<path d="{seams}" stroke="{INK}" stroke-width="16" fill="none"/>')
    parts.append(wood(cx + (X0 - cx) * spread - 10, DECK_FRONT, cx + (X1 - cx) * spread + 10, BEAM_BOT))

    for cx, f, sc, sit in top:
        parts.append(gull(cx, RAIL_TOP, f, sc, sit))
    for cx, f, sc, sit in low:
        parts.append(gull(cx, MID_TOP, f, sc, sit))

    # type
    size = 760
    a, b = "BIRD ", "WALK"
    wa, wb = tp.width(a, size, "Inter-Black", -0.02), tp.width(b, size, "Inter-Black", -0.02)
    if wa + wb > 3800:
        size *= 3800 / (wa + wb)
        wa, wb = tp.width(a, size, "Inter-Black", -0.02), tp.width(b, size, "Inter-Black", -0.02)
    sx, base = W / 2 - (wa + wb) / 2, 4420
    parts.append(f'<path d="{tp.path(a, size, sx, base, "Inter-Black", "start", -0.02)}" fill="{SEA}"/>')
    parts.append(f'<path d="{tp.path(b, size, sx + wa, base, "Inter-Black", "start", -0.02)}" fill="{INK}"/>')

    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<title>Bird Walk, front</title><g transform="translate(0 -150)">' + "\n".join(parts) + "</g></svg>")
    open(os.path.join(OUT, "front.svg"), "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(OUT, "front.png"), output_width=W, output_height=H, dpi=300)


if __name__ == "__main__":
    build()
