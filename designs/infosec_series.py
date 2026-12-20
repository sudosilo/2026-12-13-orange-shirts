#!/usr/bin/env python3
"""Infosec series. Front only, two inks. Shows people the obvious holes they leave open.

Usage: python3 designs/infosec_series.py [id ...]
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
    "forced-browsing": dict(
        title="Forced Browsing", accent="#c8323a",
        url=("example.com/user/", "1041", "1042"),
        fact=["FORCED BROWSING (CWE-425):", "THE WEB APPLICATION DOES NOT", "ADEQUATELY ENFORCE APPROPRIATE", "AUTHORIZATION ON ALL RESTRICTED", "URLS, SCRIPTS, OR FILES."],
        ask=None, acro="IDOR", acro_words="INSECURE DIRECT OBJECT REFERENCE"),
}


def block(rows, y, maxw, color, cap, gap=1.2, font=F):
    size = min(cap, min(maxw / tp.width(r, 1000, font, -0.01) * 1000 for r in rows))
    out = []
    for i, r in enumerate(rows):
        base = y + size * 0.727 + i * size * gap
        out.append(f'<path d="{tp.path(r, size, W / 2, base, font, "middle", -0.01)}" fill="{color}"/>')
    return out, y + size * 0.727 + (len(rows) - 1) * size * gap, size


def rrect(x, y, w, h, r):
    return (f"M {x + r} {y} H {x + w - r} A {r} {r} 0 0 1 {x + w} {y + r} V {y + h - r} "
            f"A {r} {r} 0 0 1 {x + w - r} {y + h} H {x + r} A {r} {r} 0 0 1 {x} {y + h - r} "
            f"V {y + r} A {r} {r} 0 0 1 {x + r} {y} Z")


def url_bar(y, base, old, new, accent):
    """Address bar ring with base path, old id struck out, new id in accent."""
    bx, bw, bh, line = 300, 3900, 520, 44
    p = [f'<path d="{rrect(bx, y, bw, bh, bh / 2)} {rrect(bx + line, y + line, bw - 2 * line, bh - 2 * line, bh / 2 - line)}" '
         f'fill="{INK}" fill-rule="evenodd"/>']
    fb, fn = "Inter-Bold", "Inter-Black"
    gap = 0.35
    size = 1000
    total = lambda s: tp.width(base, s, fb) + tp.width(old, s, fn) + tp.width(new, s, fn) + gap * s
    size = min(250, (bw - 360) / total(1000) * 1000)
    x = W / 2 - total(size) / 2
    baseline = y + bh / 2 + size * 0.36
    p.append(f'<path d="{tp.path(base, size, x, baseline, fb, "start")}" fill="{INK}"/>')
    x += tp.width(base, size, fb)
    ow = tp.width(old, size, fn)
    p.append(f'<path d="{tp.path(old, size, x, baseline, fn, "start")}" fill="{INK}"/>')
    sy = baseline - size * 0.36
    p.append(f'<rect x="{x - 25}" y="{sy - 22}" width="{ow + 50}" height="44" rx="22" fill="{accent}"/>')
    x += ow + gap * size
    p.append(f'<path d="{tp.path(new, size, x, baseline, fn, "start")}" fill="{accent}"/>')
    return p, y + bh


def build(sid):
    s = SHIRTS[sid]
    parts, y = url_bar(500, *s["url"], s["accent"])
    y += 380
    fp, y, _ = block(s["fact"], y, MAXW, INK, 300)
    parts += fp
    if s.get("ask"):
        y += 260
        parts.append(f'<rect x="{W / 2 - 300}" y="{y}" width="600" height="60" rx="30" fill="{s["accent"]}"/>')
        y += 300
        qp, y, _ = block(s["ask"], y, MAXW, s["accent"], 620, gap=1.12)
        parts += qp
    if s.get("acro"):
        y += 420
        ap, y, _ = block([s["acro"]], y, MAXW, s["accent"], 900)
        parts += ap
        y += 180
        wp, y, _ = block([s["acro_words"]], y, MAXW, INK, 240)
        parts += wp
    shift = (H - (y - 500)) / 2 - 500
    parts = [f'<g transform="translate(0 {shift:.0f})">'] + parts + ["</g>"]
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
