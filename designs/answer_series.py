#!/usr/bin/env python3
"""Answer series. Front only, two inks. A fact on top, then the question it leaves you with.

Usage: python3 designs/answer_series.py [id ...]
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import cairosvg
import textpath as tp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 4500, 5400
INK = "#1d2733"
MAXW = 3900
F = "Inter-Black"

SHIRTS = {
    "just-name-them": dict(
        title="Didyouknowthatyoucouldjustnamethem Lake", accent="#2f7fb5",
        fact=["CANADA HAS MORE THAN", "100,000 LAKES."],
        ask=["WHAT ARE ALL", "THEIR NAMES?"], art="lake"),
    "high-school-beer": dict(
        title="Some High Schools Sell Beer", accent="#d99a1e",
        fact=["SOME HIGH SCHOOLS", "SELL BEER AT", "FOOTBALL GAMES."],
        ask=["WHERE WAS THIS", "WHEN I WAS", "IN HIGH SCHOOL?"]),
    "tiny-galaxy": dict(
        title="Galaxy Or Neighborhood", accent="#7a4fb0",
        fact=["ONE OF THE SMALLEST", "KNOWN GALAXIES HAS", "A FEW DOZEN STARS."],
        ask=["IS THAT A GALAXY", "OR A NEIGHBORHOOD?"], art="stars"),
    "backyard-country": dict(
        title="You Can Just Do That", accent="#c4542b",
        fact=["A GUY IN NEVADA", "STARTED A COUNTRY", "IN HIS BACKYARD."],
        ask=["WAIT,", "YOU CAN JUST", "DO THAT?"]),
    "nobody-claimed-fourteen": dict(
        title="Nobody Claimed Fourteen", accent="#2e8b57",
        fact=["THERE IS A FAMOUS BRAND", "NAMED FOR EVERY NUMBER", "FROM ONE TO THIRTEEN."],
        ask=["NOBODY", "CLAIMED", "FOURTEEN?"]),
    "buffalo-buffalo": dict(
        title="Buffalo Buffalo", accent="#8a5a2b",
        fact=["BUFFALO BUFFALO BUFFALO BUFFALO", "BUFFALO BUFFALO BUFFALO BUFFALO", "IS A REAL ENGLISH SENTENCE."],
        ask=["WHAT DID THE", "BUFFALO DO?"]),
    "are-we-there-yet": dict(
        title="Are We There Yet", accent="#c8323a",
        fact=["THE NEAREST STAR IS", "4.24 LIGHT YEARS AWAY."],
        ask=["ARE WE", "THERE YET?"], art="star"),
}


def block(rows, y, maxw, color, cap, gap=1.2, font=F):
    """Center lines, all one size: largest size that fits maxw, capped. Returns parts, bottom y, size."""
    size = min(cap, min(maxw / tp.width(r, 1000, font, -0.01) * 1000 for r in rows))
    out = []
    for i, r in enumerate(rows):
        base = y + size * 0.727 + i * size * gap
        out.append(f'<path d="{tp.path(r, size, W / 2, base, font, "middle", -0.01)}" fill="{color}"/>')
    return out, y + size * 0.727 + (len(rows) - 1) * size * gap, size


def star(cx, cy, r, color):
    import math
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.42
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{color}"/>'


def art(kind, y, accent):
    p = []
    if kind == "lake":
        d = ("M 400 {a} C 450 {b} 1500 {c} 2300 {d} C 3100 {e} 4150 {f} 4100 {g} "
             "C 4050 {h} 3000 {i} 2200 {j} C 1300 {k} 330 {l} 400 {a} Z").format(
            a=y + 700, b=y + 120, c=y + 20, d=y + 160, e=y + 300, f=y + 200, g=y + 760,
            h=y + 1300, i=y + 1420, j=y + 1350, k=y + 1290, l=y + 1220)
        rows = ["DIDYOUKNOWTHAT", "YOUCOULDJUSTNAMETHEM", "LAKE"]
        sz = 2900 / tp.width(rows[1], 1000, F, 0.0) * 1000
        top = y + 720 - sz * 1.15 * 1.5 + sz * 0.5
        knock = " ".join(tp.path(r, sz, W / 2, top + i * sz * 1.15 + sz * 0.727, F, "middle", 0.0) for i, r in enumerate(rows))
        p.append(f'<path d="{d} {knock}" fill="{accent}" fill-rule="evenodd"/>')
        return p, y + 1450
    if kind == "stars":
        import random
        rnd = random.Random(7)
        for _ in range(36):
            p.append(star(W / 2 + rnd.gauss(0, 650), y + 380 + rnd.gauss(0, 160), rnd.choice([60, 80, 105]), accent))
        return p, y + 800
    if kind == "star":
        p.append(star(W / 2, y + 260, 230, accent))
        return p, y + 560
    return p, y


def build(sid):
    s = SHIRTS[sid]
    parts = []
    y = 500
    fp, y, fs = block(s["fact"], y, MAXW, INK, 300)
    y += 260
    if s.get("art") == "lake":
        parts.append(f'<rect x="{W / 2 - 300}" y="{y}" width="600" height="60" rx="30" fill="{s["accent"]}"/>')
        y += 300
        qp, y, qs = block(s["ask"], y, MAXW, s["accent"], 520, gap=1.12)
        ap, y = art("lake", y + 300, s["accent"])
        parts = fp + parts + qp + ap
        return save(sid, s, parts, y)
    if s.get("art"):
        ap, y = art(s["art"], y, s["accent"])
        parts += ap
        y += 140
    else:
        parts.append(f'<rect x="{W / 2 - 300}" y="{y}" width="600" height="60" rx="30" fill="{s["accent"]}"/>')
        y += 300
    qp, y, qs = block(s["ask"], y, MAXW, s["accent"], 720, gap=1.12)
    parts = fp + parts + qp
    return save(sid, s, parts, y)


def save(sid, s, parts, y):
    out = os.path.join(ROOT, sid)
    os.makedirs(out, exist_ok=True)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<title>{s["title"]}, front</title>' + "\n".join(parts) + "</svg>")
    open(os.path.join(out, "front.svg"), "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(out, "front.png"), output_width=W, output_height=H, dpi=300)
    return y


if __name__ == "__main__":
    for sid in (sys.argv[1:] or SHIRTS):
        print(sid, round(build(sid)))
