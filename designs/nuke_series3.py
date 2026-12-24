#!/usr/bin/env python3
"""Nuke series, round three: hand dryer, drinking fountain, canteen button, 87 at the pump, pager, key fob, red phone.
Same mushroom cloud, three inks."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import textpath as tp
from nuke_series import cloud_parts, line, write, cx
from nuke_series2 import ol, rr, circ, press_lines, arrowhead, Y
from plug_nuke import INK, RED, ORANGE, LINE


def buzz(x, y, w, h, n=3, gap=70):
    """Shake marks on both sides of a box."""
    out = []
    for s in (-1, 1):
        for k in range(n):
            ox = x + s * (w / 2 + 70 + k * gap)
            out.append(line(f"M{ox} {y - h / 4 + k * 20} L{ox} {y + h / 4 - k * 20}", 26))
    return out


def dryer_parts():
    p = []
    x0, x1, y0, y1 = cx - 520, cx + 520, Y + 200, Y + 950
    p.append(ol(rr(x0, y0, x1, y1, 90)))
    p.append(ol(f"M{cx - 260} {y1} L{cx + 260} {y1} L{cx + 180} {y1 + 180} L{cx - 180} {y1 + 180} Z", ORANGE, 30))
    for k in range(5):
        p.append(line(f"M{cx - 140 + k * 70} {y1 + 60} L{cx - 140 + k * 70} {y1 + 130}", 18))
    for k in range(4):
        p.append(line(f"M{x0 + 140} {y0 + 160 + k * 80} L{x0 + 380} {y0 + 160 + k * 80}", 20))
    p.append(ol(circ(cx + 230, (y0 + y1) / 2, 150), "none", 28))
    p.append(ol(circ(cx + 230, (y0 + y1) / 2, 95), RED, 28))
    p += press_lines(cx + 230, (y0 + y1) / 2, 230, (-130, -90, -50), 100)
    for k in range(3):
        p.append(line(f"M{cx - 120 + k * 120} {y1 + 260} C{cx - 160 + k * 120} {y1 + 340} {cx - 80 + k * 120} {y1 + 400} {cx - 120 + k * 120} {y1 + 480}", 24))
    return p


def fountain_parts():
    p = []
    # wall mounted fountain, side view: basin, spout, push button on the front
    top, wx = Y + 450, cx + 520
    p.append(f'<rect x="{wx}" y="{Y + 50}" width="60" height="1500" fill="{INK}"/>')
    basin = f"M{wx} {top} L{cx - 520} {top} C{cx - 560} {top + 300} {cx - 200} {top + 620} {wx} {top + 640} Z"
    p.append(ol(basin, ORANGE))
    p.append(ol(f"M{wx} {top - 20} L{cx - 520} {top - 20} L{cx - 520} {top + 40} L{wx} {top + 40} Z", "none", 26))
    p.append(ol(rr(cx - 40, top - 200, cx + 80, top - 20, 30), "none", 26))
    p.append(line(f"M{cx - 40} {top - 160} C{cx - 160} {top - 300} {cx - 330} {top - 260} {cx - 380} {top - 120}", 26))
    # push button on the front lip
    bx, by = cx - 560, top + 260
    p.append(ol(rr(bx - 150, by - 90, bx + 30, by + 90, 40), RED, 28))
    p += press_lines(bx - 60, by, 180, (150, 180, 210), 110)
    p.append(line(f"M{wx} {top + 640} L{cx + 120} {top + 1000}", 30))
    return p


def canteen_parts():
    p = []
    x0, x1, y0, y1 = cx - 300, cx + 300, Y + 450, Y + 1550
    p.append(ol(rr(x0, y0, x1, y1, 140), ORANGE))
    for k in range(3):
        p.append(line(f"M{x0 + 60} {y0 + 380 + k * 150} L{x1 - 60} {y0 + 380 + k * 150}", 22))
    # lid with flip spout and push button
    p.append(ol(rr(x0 + 20, y0 - 260, x1 - 20, y0 + 10, 60), "none", 30))
    p.append(ol(f"M{x0 + 60} {y0 - 260} C{x0 + 60} {y0 - 420} {cx - 40} {y0 - 420} {cx - 40} {y0 - 260} Z", "none", 26))
    p.append(ol(rr(cx + 40, y0 - 360, cx + 230, y0 - 260, 30), RED, 26))
    p.append(line(f"M{cx + 135} {y0 - 640} L{cx + 135} {y0 - 450}", 30))
    p.append(arrowhead(cx + 135, y0 - 390, math.pi / 2, 100))
    p += press_lines(cx + 135, y0 - 310, 200, (-170, -150, -30, -10), 100)
    return p


def fuel_parts():
    p = []
    x0, x1, y0, y1 = cx - 800, cx + 800, Y + 200, Y + 1300
    p.append(ol(rr(x0, y0, x1, y1, 60)))
    p.append(ol(rr(x0 + 150, y0 + 110, x1 - 150, y0 + 380, 30), ORANGE, 26))
    for k in range(6):
        p.append(ol(rr(x0 + 240 + k * 190, y0 + 170, x0 + 360 + k * 190, y0 + 320, 14), "none", 18))
    by, bw = y0 + 600, 380
    for i, g in enumerate(("87", "89", "93")):
        bx = cx + (i - 1) * (bw + 70)
        fill = RED if i == 0 else "none"
        p.append(ol(rr(bx - bw / 2, by, bx + bw / 2, by + 420, 40), fill, 30))
        size = 230
        p.append(f'<path d="{tp.path(g, size, bx, by + 290, "Inter-Black", "middle")}" fill="{INK}"/>')
    p += press_lines(cx - (bw + 70), by + 210, 290, (180, 210, 240, 270), 110)
    return p


def pager_parts():
    p = []
    x0, x1, y0, y1 = cx - 520, cx + 520, Y + 450, Y + 1150
    p.append(ol(rr(x0, y0, x1, y1, 120)))
    p.append(ol(rr(x0 + 90, y0 + 90, x1 - 260, y1 - 220, 30), ORANGE, 26))
    for k, ln in enumerate((420, 300)):
        p.append(line(f"M{x0 + 170} {y0 + 190 + k * 120} L{x0 + 170 + ln} {y0 + 190 + k * 120}", 40))
    for k in range(3):
        p.append(ol(rr(x0 + 120 + k * 230, y1 - 160, x0 + 300 + k * 230, y1 - 80, 30), "none", 22))
    p.append(ol(rr(x1 - 200, y0 + 100, x1 - 80, y0 + 380, 40), RED, 24))
    p.append(ol(f"M{x1 - 300} {y0} L{x1 - 300} {y0 - 120} L{x1 - 100} {y0 - 120} L{x1 - 100} {y0} Z", "none", 24))
    p += buzz(cx, (y0 + y1) / 2, x1 - x0, y1 - y0)
    return p


def fob_parts():
    p = []
    x0, x1, y0, y1 = cx - 260, cx + 260, Y + 450, Y + 1450
    p.append(ol(f"M{cx - 120} {y0 - 120} L{cx + 120} {y0 - 120} L{cx + 120} {y0 + 20} L{cx - 120} {y0 + 20} Z", "none", 26))
    p.append(ol(circ(cx, y0 - 270, 150), "none", 30))
    p.append(ol(rr(x0, y0, x1, y1, 220), ORANGE))
    ys = (y0 + 230, y0 + 500, y0 + 770)
    for i, by in enumerate(ys):
        fill = RED if i == 0 else "none"
        p.append(ol(rr(cx - 150, by - 100, cx + 150, by + 100, 60), fill, 26))
    p.append(ol(rr(cx - 45, ys[0] - 20, cx + 45, ys[0] + 60, 10), INK, 0))
    p.append(line(f"M{cx - 30} {ys[0] - 20} L{cx - 30} {ys[0] - 50} A30 30 0 0 1 {cx + 30} {ys[0] - 50} L{cx + 30} {ys[0] - 20}", 18))
    p.append(ol(rr(cx - 45, ys[1] - 20, cx + 45, ys[1] + 60, 10), INK, 0))
    p.append(line(f"M{cx - 30} {ys[1] - 20} L{cx - 30} {ys[1] - 50} A30 30 0 0 1 {cx + 30} {ys[1] - 60}", 18))
    p.append(f'<path d="M{cx - 60} {ys[2] + 40} L{cx + 60} {ys[2] + 40} L{cx + 40} {ys[2] - 10} L{cx - 40} {ys[2] - 10} Z" fill="{INK}"/>')
    p += press_lines(cx, ys[0], 230, (180, 210, -30, 0), 110)
    return p


def redphone_parts():
    p = []
    b = Y + 1300
    body = (f"M{cx - 620} {b} L{cx - 480} {b - 620} L{cx + 480} {b - 620} L{cx + 620} {b} Z")
    p.append(ol(body, RED))
    p.append(ol(circ(cx, b - 300, 200), "none", 28))
    for k in range(10):
        t = math.radians(-60 + k * 30)
        p.append(f'<circle cx="{cx + 140 * math.cos(t):.0f}" cy="{b - 300 + 140 * math.sin(t):.0f}" r="28" fill="none" stroke="{INK}" stroke-width="14"/>')
    p.append(f'<circle cx="{cx}" cy="{b - 300}" r="50" fill="{INK}"/>')
    # handset resting on top, lifted a little by the ringing
    hs = (f"M{cx - 720} {b - 760} C{cx - 740} {b - 920} {cx - 560} {b - 960} {cx - 480} {b - 880} "
          f"C{cx - 300} {b - 920} {cx + 300} {b - 920} {cx + 480} {b - 880} C{cx + 560} {b - 960} {cx + 740} {b - 920} {cx + 720} {b - 760} "
          f"C{cx + 700} {b - 680} {cx + 520} {b - 660} {cx + 440} {b - 720} C{cx + 200} {b - 760} {cx - 200} {b - 760} {cx - 440} {b - 720} "
          f"C{cx - 520} {b - 660} {cx - 700} {b - 680} {cx - 720} {b - 760} Z")
    p.append(ol(hs, RED))
    p.append(line(f"M{cx + 620} {b - 150} C{cx + 820} {b - 100} {cx + 820} {b + 150} {cx + 950} {b + 150}", 30))
    # ring marks
    for s in (-1, 1):
        for k, r in enumerate((880, 980)):
            a0, a1 = (-160, -125) if s < 0 else (-55, -20)
            t0, t1 = math.radians(a0), math.radians(a1)
            yc = b - 450
            p.append(line(f"M{cx + r * math.cos(t0):.0f} {yc + r * math.sin(t0):.0f} A{r} {r} 0 0 1 {cx + r * math.cos(t1):.0f} {yc + r * math.sin(t1):.0f}", 30))
    return p


SHIRTS = [
    ("dryer-nuke", "Hand Dryer Nuke", dryer_parts),
    ("fountain-nuke", "Drinking Fountain Nuke", fountain_parts),
    ("canteen-nuke", "Canteen Nuke", canteen_parts),
    ("fuel-nuke", "87 Nuke", fuel_parts),
    ("pager-nuke", "Pager Nuke", pager_parts),
    ("fob-nuke", "Key Fob Nuke", fob_parts),
    ("redphone-nuke", "Red Phone Nuke", redphone_parts),
]

if __name__ == "__main__":
    only = sys.argv[1:]
    for fid, name, fn in SHIRTS:
        if not only or fid in only:
            write(fid, name, cloud_parts() + fn())
