#!/usr/bin/env python3
"""Nuke series, round four: microwave, toaster, garage remote, TV remote, car horn, vending machine, crosswalk, toilet flush.
Same mushroom cloud, a hand doing the action, three inks."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nuke_series import cloud_parts, line, write, cx
from nuke_series2 import ol, rr, circ, press_lines, arrowhead, Y
from plug_nuke import INK, RED, ORANGE, LINE
from hand import hand


def microwave_parts():
    p = []
    x0, x1, y0, y1 = cx - 900, cx + 900, Y + 250, Y + 1250
    p.append(ol(rr(x0, y0, x1, y1, 70)))
    p.append(ol(rr(x0 + 90, y0 + 90, x1 - 520, y1 - 90, 40), "none", 30))
    p.append(ol(rr(x0 + 190, y0 + 190, x1 - 620, y1 - 190, 30), ORANGE, 26))
    p.append(line(f"M{x1 - 640} {y0 + 330} L{x1 - 640} {y1 - 330}", 34))
    kx = x1 - 260
    p.append(ol(rr(kx - 170, y0 + 100, kx + 170, y0 + 240, 20), ORANGE, 24))
    for r in range(3):
        for c in range(3):
            p.append(ol(rr(kx - 160 + c * 115, y0 + 300 + r * 115, kx - 70 + c * 115, y0 + 380 + r * 115, 14), "none", 18))
    sy = y1 - 200
    p.append(ol(rr(kx - 170, sy - 70, kx + 170, sy + 70, 30), RED, 26))
    p.append(hand(kx + 30, sy + 60, -20, 0.65))
    return p


def toaster_parts():
    p = []
    x0, x1, y0, y1 = cx - 650, cx + 550, Y + 500, Y + 1350
    p.append(ol(rr(x0, y0, x1, y1, 180), ORANGE))
    for k in range(3):
        p.append(line(f"M{x0 + 160} {y0 + 250 + k * 110} L{x1 - 300} {y0 + 250 + k * 110}", 20))
    p.append(ol(f"M{x0 + 80} {y1} L{x0 + 80} {y1 + 90} L{x0 + 220} {y1 + 90} L{x0 + 220} {y1} Z", INK, 0))
    p.append(ol(f"M{x1 - 220} {y1} L{x1 - 220} {y1 + 90} L{x1 - 80} {y1 + 90} L{x1 - 80} {y1} Z", INK, 0))
    # bread poking out the top slots
    for bx in (cx - 360, cx + 40):
        p.append(ol(f"M{bx} {y0} L{bx} {y0 - 180} C{bx} {y0 - 300} {bx + 280} {y0 - 300} {bx + 280} {y0 - 180} L{bx + 280} {y0} Z", "none", 30))
    # lever slot and lever on the side
    lx = x1 - 140
    p.append(line(f"M{lx} {y0 + 170} L{lx} {y1 - 200}", 40))
    ly = y0 + 260
    p.append(ol(rr(lx - 30, ly - 50, lx + 220, ly + 50, 30), RED, 26))
    p.append(hand(lx + 140, ly - 50, 180, 0.6))
    p.append(line(f"M{lx + 330} {ly - 60} L{lx + 330} {ly + 220}", 30))
    p.append(arrowhead(lx + 330, ly + 300, math.pi / 2, 100))
    return p


def garage_parts():
    p = []
    # garage door outline behind, remote in front
    gx0, gx1, gy0, gy1 = cx - 950, cx + 250, Y + 150, Y + 1350
    p.append(ol(f"M{gx0 - 80} {gy1} L{gx0 - 80} {gy0 - 40} L{gx0 + 600} {gy0 - 330} L{gx1 + 80} {gy0 - 40} L{gx1 + 80} {gy1}", "none", 34))
    p.append(ol(f"M{gx0} {gy0 + 60} L{gx1} {gy0 + 60} L{gx1} {gy1} L{gx0} {gy1} Z", "none", 30))
    for k in range(1, 5):
        y = gy0 + 60 + k * (gy1 - gy0 - 60) / 5
        p.append(line(f"M{gx0} {y:.0f} L{gx1} {y:.0f}", 22))
    rx0, rx1, ry0, ry1 = cx + 350, cx + 850, Y + 350, Y + 1250
    p.append(ol(rr(rx0, ry0, rx1, ry1, 90), ORANGE))
    p.append(ol(rr(rx0 + 90, ry0 + 110, rx1 - 90, ry0 + 420, 40), RED, 26))
    p.append(ol(rr(rx0 + 90, ry0 + 480, rx1 - 90, ry0 + 640, 30), "none", 22))
    p.append(f'<circle cx="{(rx0 + rx1) / 2}" cy="{ry1 - 110}" r="30" fill="{INK}"/>')
    p.append(hand(rx1 - 140, ry0 + 280, -60, 0.65))
    return p


def tvremote_parts():
    p = []
    x0, x1, y0, y1 = cx - 200, cx + 200, Y + 150, Y + 1600
    p.append(ol(rr(x0, y0, x1, y1, 120)))
    p.append(ol(circ(cx, y0 + 180, 85), RED, 26))
    p.append(line(f"M{cx} {y0 + 130} L{cx} {y0 + 180}", 22))
    p.append(line(f"M{cx - 40} {y0 + 150} A50 50 0 1 0 {cx + 40} {y0 + 150}", 22))
    p.append(ol(circ(cx, y0 + 560, 150), ORANGE, 26))
    p.append(ol(circ(cx, y0 + 560, 60), "none", 22))
    for r in range(3):
        for c in range(3):
            p.append(ol(rr(cx - 150 + c * 110, y0 + 800 + r * 120, cx - 70 + c * 110, y0 + 880 + r * 120, 14), "none", 18))
    p.append(hand(cx + 60, y0 + 200, -70, 0.7))
    return p


def horn_parts():
    p = []
    wx, wy, R = cx, Y + 850, 720
    p.append(f'<path d="{circ(wx, wy, R)} {circ(wx, wy, R - 140)}" fill="{ORANGE}" fill-rule="evenodd" stroke="{INK}" stroke-width="{LINE}" stroke-linejoin="round"/>')
    for a_ in (180, 0, 90):
        t = math.radians(a_)
        x2, y2 = wx + (R - 120) * math.cos(t), wy + (R - 120) * math.sin(t)
        p.append(line(f"M{wx} {wy} L{x2:.0f} {y2:.0f}", 170))
        p.append(line(f"M{wx} {wy} L{x2:.0f} {y2:.0f}", 80, ORANGE))
    p.append(ol(circ(wx, wy, 260), RED))
    p.append(f'<path d="M{wx - 90} {wy - 40} L{wx - 30} {wy - 40} L{wx + 60} {wy - 110} L{wx + 60} {wy + 110} L{wx - 30} {wy + 40} L{wx - 90} {wy + 40} Z" fill="{INK}"/>')
    p += press_lines(wx, wy, 330, (-150, -120, -60, -30), 120)
    p.append(hand(wx + 70, wy + 120, -30, 0.7))
    return p


def vending_parts():
    p = []
    x0, x1, y0, y1 = cx - 750, cx + 650, Y + 50, Y + 1700
    p.append(ol(rr(x0, y0, x1, y1, 50)))
    gx1 = x1 - 400
    p.append(ol(rr(x0 + 80, y0 + 80, gx1, y1 - 380, 30), "none", 30))
    for r in range(4):
        y = y0 + 150 + r * 290
        p.append(line(f"M{x0 + 80} {y + 230} L{gx1} {y + 230}", 22))
        for c in range(3):
            ix = x0 + 160 + c * 250
            fill = (ORANGE, RED, ORANGE)[(r + c) % 3]
            p.append(ol(rr(ix, y + 40, ix + 160, y + 220, 20), fill, 20))
    p.append(ol(rr(x0 + 80, y1 - 300, gx1, y1 - 90, 30), "none", 30))
    kx = x1 - 200
    p.append(ol(rr(kx - 130, y0 + 100, kx + 130, y0 + 260, 20), ORANGE, 22))
    bs = []
    for r in range(4):
        for c in range(2):
            bx, by = kx - 70 + c * 140, y0 + 380 + r * 150
            fill = RED if (r, c) == (2, 1) else "none"
            p.append(ol(circ(bx, by, 50), fill, 20))
            if fill == RED:
                bs = (bx, by)
    p.append(ol(rr(kx - 100, y0 + 1050, kx + 100, y0 + 1200, 20), "none", 22))
    p.append(hand(bs[0] + 20, bs[1] + 40, -25, 0.6))
    return p


def crosswalk_parts():
    p = []
    px = cx - 250
    p.append(ol(f"M{px - 60} {Y + 50} L{px + 60} {Y + 50} L{px + 60} {Y + 1700} L{px - 60} {Y + 1700} Z", ORANGE, 30))
    bx0, bx1, by0, by1 = px + 60, px + 560, Y + 450, Y + 1250
    p.append(ol(rr(bx0, by0, bx1, by1, 50)))
    bc = (bx0 + bx1) / 2
    p.append(ol(rr(bx0 + 80, by0 + 80, bx1 - 80, by0 + 300, 20), ORANGE, 22))
    p.append(line(f"M{bx0 + 140} {by0 + 190} L{bx1 - 170} {by0 + 190}", 30))
    p.append(arrowhead(bx1 - 120, by0 + 190, 0, 70))
    p.append(ol(circ(bc, by0 + 560, 150), "none", 28))
    p.append(ol(circ(bc, by0 + 560, 95), RED, 28))
    p.append(hand(bc + 60, by0 + 590, -55, 0.7))
    return p


def toilet_parts():
    p = []
    b = Y + 1650
    # tank, bowl and base in side view, facing left
    tx0, tx1, ty0, ty1 = cx + 150, cx + 650, Y + 300, Y + 1000
    p.append(ol(rr(tx0, ty0, tx1, ty1, 40)))
    p.append(ol(rr(tx0 - 30, ty0 - 70, tx1 + 30, ty0 + 10, 20), "none", 26))
    bowl = (f"M{tx0} {ty1} L{cx - 750} {ty1} C{cx - 780} {ty1 + 300} {cx - 500} {ty1 + 420} {cx - 250} {ty1 + 440} "
            f"L{cx - 150} {b} L{cx + 450} {b} L{cx + 400} {ty1 + 300} C{tx1} {ty1 + 200} {tx1} {ty1 + 60} {tx1} {ty1} Z")
    p.append(ol(bowl, ORANGE))
    p.append(ol(rr(cx - 790, ty1 - 60, tx0 - 20, ty1 + 20, 30), "none", 26))
    # flush handle on the front of the tank, hand pushing it down
    hx, hy = tx0 - 20, ty0 + 170
    p.append(ol(rr(hx - 260, hy - 35, hx + 30, hy + 35, 30), RED, 24))
    p.append(hand(hx - 200, hy - 40, 175, 0.55))
    p.append(line(f"M{hx - 420} {hy - 100} L{hx - 420} {hy + 160}", 30))
    p.append(arrowhead(hx - 420, hy + 240, math.pi / 2, 100))
    return p


SHIRTS = [
    ("microwave-nuke", "Microwave Nuke", microwave_parts, "a hand pressing start on a microwave", "microwave"),
    ("toaster-nuke", "Toaster Nuke", toaster_parts, "a hand pushing down the lever on a toaster", "toaster"),
    ("garage-nuke", "Garage Door Nuke", garage_parts, "a thumb pressing a garage door remote in front of a garage door", "garage door"),
    ("tvremote-nuke", "TV Remote Nuke", tvremote_parts, "a thumb pressing the power button on a TV remote", "tv remote"),
    ("horn-nuke", "Car Horn Nuke", horn_parts, "a hand honking the horn in the middle of a steering wheel", "car horn"),
    ("vending-nuke", "Vending Machine Nuke", vending_parts, "a hand pressing a vending machine button", "vending machine"),
    ("crosswalk-nuke", "Crosswalk Nuke", crosswalk_parts, "a hand pressing a crosswalk button on a pole", "crosswalk"),
    ("toilet-nuke", "Toilet Flush Nuke", toilet_parts, "a hand pushing down a toilet flush handle", "toilet flush"),
]

if __name__ == "__main__":
    only = sys.argv[1:]
    for fid, name, fn, _, _ in SHIRTS:
        if not only or fid in only:
            write(fid, name, cloud_parts() + fn())
