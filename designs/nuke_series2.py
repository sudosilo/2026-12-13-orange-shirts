#!/usr/bin/env python3
"""Nuke series, round two: the same mushroom cloud over more everyday triggers.
Key Nuke, Lighter Nuke, Answer Nuke, Play Nuke, Elevator Nuke, Not A Button Nuke, Doorbell Nuke. Three inks."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import textpath as tp
from nuke_series import cloud_parts, line, write, cx
from plug_nuke import INK, RED, ORANGE, LINE
from hand import hand

Y = 3300  # top of the trigger area


def ol(d, fill="none", w=LINE):
    return f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/>'


def rr(x0, y0, x1, y1, r):
    return (f"M{x0 + r} {y0} L{x1 - r} {y0} Q{x1} {y0} {x1} {y0 + r} L{x1} {y1 - r} Q{x1} {y1} {x1 - r} {y1} "
            f"L{x0 + r} {y1} Q{x0} {y1} {x0} {y1 - r} L{x0} {y0 + r} Q{x0} {y0} {x0 + r} {y0} Z")


def circ(x, y, r):
    return f"M{x - r} {y} A{r} {r} 0 1 0 {x + r} {y} A{r} {r} 0 1 0 {x - r} {y} Z"


def arrowhead(x, y, ang, s=80):
    """Solid triangle pointing along ang (radians) with its tip at x, y."""
    bx, by = x - s * math.cos(ang), y - s * math.sin(ang)
    nx, ny = -math.sin(ang) * s * 0.6, math.cos(ang) * s * 0.6
    return f'<path d="M{x:.0f} {y:.0f} L{bx + nx:.0f} {by + ny:.0f} L{bx - nx:.0f} {by - ny:.0f} Z" fill="{INK}"/>'


def arc_arrow(x, y, r, a0, a1, w=34):
    """Arc around x, y from angle a0 to a1 (degrees, screen angles, clockwise positive) with a head at a1."""
    t0, t1 = math.radians(a0), math.radians(a1)
    sx, sy = x + r * math.cos(t0), y + r * math.sin(t0)
    ex, ey = x + r * math.cos(t1), y + r * math.sin(t1)
    large = 1 if abs(a1 - a0) > 180 else 0
    sweep = 1 if a1 > a0 else 0
    tang = t1 + (math.pi / 2 if a1 > a0 else -math.pi / 2)
    back = 0.12 if a1 > a0 else -0.12
    ex2, ey2 = x + r * math.cos(t1 - back), y + r * math.sin(t1 - back)
    return [line(f"M{sx:.0f} {sy:.0f} A{r} {r} 0 {large} {sweep} {ex2:.0f} {ey2:.0f}", w), arrowhead(ex + 30 * math.cos(tang), ey + 30 * math.sin(tang), tang, 110)]


def press_lines(x, y, r, angles=(-150, -120, -90, -60, -30), ln=110, w=28):
    out = []
    for a in angles:
        t = math.radians(a)
        out.append(line(f"M{x + r * math.cos(t):.0f} {y + r * math.sin(t):.0f} L{x + (r + ln) * math.cos(t):.0f} {y + (r + ln) * math.sin(t):.0f}", w))
    return out


def key_parts():
    """Steering wheel on the left, ignition on the right with the key mid turn and an arrow showing the turn."""
    p = []
    # steering wheel
    wx, wy, R = cx - 520, Y + 800, 620
    p.append(f'<path d="{circ(wx, wy, R)} {circ(wx, wy, R - 130)}" fill="{ORANGE}" fill-rule="evenodd" stroke="{INK}" stroke-width="{LINE}" stroke-linejoin="round"/>')
    for a_ in (180, 0, 90):
        t = math.radians(a_)
        x2, y2 = wx + (R - 110) * math.cos(t), wy + (R - 110) * math.sin(t)
        p.append(line(f"M{wx} {wy} L{x2:.0f} {y2:.0f}", 150))
        p.append(line(f"M{wx} {wy} L{x2:.0f} {y2:.0f}", 70, ORANGE))
    p.append(ol(circ(wx, wy, 190), RED))
    # ignition: bezel with position ticks
    ix, iy = cx + 650, Y + 950
    p.append(ol(circ(ix, iy, 250)))
    p.append(ol(circ(ix, iy, 170), "none", 24))
    for a_ in (-150, -105, -60, -15):
        t = math.radians(a_)
        w = 34 if a_ == -15 else 24
        p.append(line(f"M{ix + 290 * math.cos(t):.0f} {iy + 290 * math.sin(t):.0f} L{ix + 360 * math.cos(t):.0f} {iy + 360 * math.sin(t):.0f}", w))
    # key head standing out of the cylinder, turned toward start
    p.append(f'<g transform="rotate(35 {ix} {iy})">')
    p.append(ol(rr(ix - 50, iy - 120, ix + 50, iy + 120, 20), ORANGE, 24))
    bow = rr(ix - 170, iy - 560, ix + 170, iy - 120, 150)
    p.append(f'<path d="{bow} {circ(ix, iy - 420, 55)}" fill="{RED}" fill-rule="evenodd" stroke="{INK}" stroke-width="{LINE}" stroke-linejoin="round"/>')
    p.append(line(f"M{ix - 90} {iy - 230} L{ix + 90} {iy - 230}", 22))
    p.append('</g>')
    p += arc_arrow(ix, iy, 660, -125, -25)
    return p


def lighter_parts():
    p = []
    x0, x1, top = cx - 230, cx + 230, Y + 450
    p.append(ol(rr(x0, top, x1, top + 1050, 110), RED))
    p.append(line(f"M{x0 + 120} {top + 160} L{x0 + 120} {top + 900}", 26))
    # metal hood and wheel
    p.append(ol(f"M{x0 + 10} {top} L{x0 + 10} {top - 330} L{x1 - 10} {top - 330} L{x1 - 10} {top} Z", ORANGE, 30))
    for k in range(4):
        p.append(f'<circle cx="{x0 + 110 + k * 80}" cy="{top - 230}" r="22" fill="{INK}"/>')
    p.append(ol(circ(x0 + 60, top - 420, 120), ORANGE, 30))
    for t in range(0, 360, 45):
        r = math.radians(t)
        p.append(line(f"M{x0 + 60 + 70 * math.cos(r):.0f} {top - 420 + 70 * math.sin(r):.0f} L{x0 + 60 + 115 * math.cos(r):.0f} {top - 420 + 115 * math.sin(r):.0f}", 18))
    p.append(ol(rr(x1 - 160, top - 460, x1 - 40, top - 330, 20), INK, 20))
    p.append(hand(x0 - 90, top - 420, 90, 0.7))
    # sparks
    for a in (-80, -55, -30):
        t = math.radians(a)
        sx, sy = x0 + 220, top - 520
        p.append(line(f"M{sx + 40 * math.cos(t):.0f} {sy + 40 * math.sin(t):.0f} L{sx + 130 * math.cos(t):.0f} {sy + 130 * math.sin(t):.0f}", 24))
    return p


def answer_parts():
    p = []
    x0, x1, y0, y1 = cx - 380, cx + 380, Y + 50, Y + 1500
    p.append(ol(rr(x0, y0, x1, y1, 110)))
    p.append(ol(rr(x0 + 50, y0 + 130, x1 - 50, y1 - 130, 30), "none", 24))
    p.append(line(f"M{cx - 70} {y0 + 70} L{cx + 70} {y0 + 70}", 24))
    # caller
    p.append(ol(circ(cx, y0 + 420, 150), ORANGE, 26))
    p.append(ol(f"M{cx - 75} {y0 + 500} C{cx - 75} {y0 + 400} {cx + 75} {y0 + 400} {cx + 75} {y0 + 500} Z", INK, 0))
    p.append(f'<circle cx="{cx}" cy="{y0 + 370}" r="55" fill="{INK}"/>')
    for r in (220, 280):
        p.append(line(f"M{cx - r * 0.7:.0f} {y0 + 420 - r * 0.7:.0f} A{r} {r} 0 0 0 {cx - r * 0.7:.0f} {y0 + 420 + r * 0.7:.0f}", 22))
        p.append(line(f"M{cx + r * 0.7:.0f} {y0 + 420 - r * 0.7:.0f} A{r} {r} 0 0 1 {cx + r * 0.7:.0f} {y0 + 420 + r * 0.7:.0f}", 22))
    # swipe track with knob and arrow
    ty = y1 - 380
    p.append(ol(rr(x0 + 110, ty - 95, x1 - 110, ty + 95, 95), "none", 26))
    kx = x0 + 330
    p.append(ol(circ(kx, ty, 80), RED, 26))
    p.append(line(f"M{kx - 35} {ty - 10} C{kx - 20} {ty + 30} {kx + 20} {ty + 30} {kx + 35} {ty - 10}", 18))
    p.append(line(f"M{kx + 120} {ty} L{x1 - 210} {ty}", 26))
    p.append(arrowhead(x1 - 160, ty, 0, 80))
    p.append(hand(kx, ty + 20, -10, 0.7))
    return p


def play_parts():
    p = []
    x0, x1, y0, y1 = cx - 900, cx + 900, Y + 200, Y + 1100
    p.append(ol(rr(x0, y0, x1, y1, 60)))
    p.append(ol(rr(x0 + 300, y0 + 90, x1 - 300, y0 + 330, 30), ORANGE, 26))
    for k in range(9):
        p.append(line(f"M{x0 + 380 + k * 120} {y0 + 160} L{x0 + 380 + k * 120} {y0 + 260}", 20))
    for kx in (x0 + 150, x1 - 150):
        p.append(ol(circ(kx, y0 + 210, 95), "none", 26))
        p.append(line(f"M{kx} {y0 + 210} L{kx} {y0 + 135}", 20))
    # transport buttons: rewind, stop, play, pause, forward
    bw, by = 230, y0 + 520
    xs = [cx - 2 * (bw + 40), cx - (bw + 40), cx, cx + (bw + 40), cx + 2 * (bw + 40)]
    for i, bx in enumerate(xs):
        fill = RED if i == 2 else "none"
        p.append(ol(rr(bx - bw / 2, by, bx + bw / 2, by + 220, 30), fill, 26))
        c = by + 110
        if i == 0:
            p.append(f'<path d="M{bx + 10} {c - 50} L{bx - 50} {c} L{bx + 10} {c + 50} Z M{bx + 70} {c - 50} L{bx + 10} {c} L{bx + 70} {c + 50} Z" fill="{INK}"/>')
        elif i == 1:
            p.append(f'<rect x="{bx - 45}" y="{c - 45}" width="90" height="90" fill="{INK}"/>')
        elif i == 2:
            p.append(f'<path d="M{bx - 40} {c - 60} L{bx + 60} {c} L{bx - 40} {c + 60} Z" fill="{INK}"/>')
        elif i == 3:
            p.append(f'<rect x="{bx - 45}" y="{c - 50}" width="30" height="100" fill="{INK}"/><rect x="{bx + 15}" y="{c - 50}" width="30" height="100" fill="{INK}"/>')
        else:
            p.append(f'<path d="M{bx - 10} {c - 50} L{bx + 50} {c} L{bx - 10} {c + 50} Z M{bx - 70} {c - 50} L{bx - 10} {c} L{bx - 70} {c + 50} Z" fill="{INK}"/>')
    p.append(hand(cx + 70, by + 200, -15, 0.75))
    return p


def elevator_parts():
    p = []
    x0, x1, y0, y1 = cx - 330, cx + 330, Y + 100, Y + 1450
    p.append(ol(rr(x0, y0, x1, y1, 50)))
    for sy in (y0 + 90, y1 - 90):
        p.append(f'<circle cx="{cx}" cy="{sy}" r="26" fill="{INK}"/>')
    up, dn = y0 + 470, y1 - 470
    p.append(ol(circ(cx, up, 170), ORANGE, 30))
    p.append(f'<path d="M{cx} {up - 80} L{cx + 85} {up + 60} L{cx - 85} {up + 60} Z" fill="{INK}"/>')
    p.append(ol(circ(cx, dn, 170), "none", 30))
    p.append(f'<path d="M{cx} {dn + 80} L{cx + 85} {dn - 60} L{cx - 85} {dn - 60} Z" fill="{INK}"/>')
    p += press_lines(cx, up, 230, (-160, -130, -50, -20), 110)
    p.append(hand(cx + 40, up + 40, -35, 0.7))
    return p


def notabutton_parts():
    p = []
    # box with a big dome button on top, label plate on the front
    bx0, bx1, by0, by1 = cx - 700, cx + 700, Y + 650, Y + 1450
    p.append(ol(f"M{bx0} {by0} L{bx1} {by0} L{bx1} {by1} L{bx0} {by1} Z"))
    p.append(ol(f"M{bx0} {by0} L{bx0 + 150} {by0 - 120} L{bx1 - 150} {by0 - 120} L{bx1} {by0} Z", "none", 30))
    p.append(ol(f"M{cx - 330} {by0 - 60} C{cx - 330} {by0 - 140} {cx + 330} {by0 - 140} {cx + 330} {by0 - 60} Z", INK, 0))
    p.append(ol(f"M{cx - 280} {by0 - 120} C{cx - 280} {by0 - 520} {cx + 280} {by0 - 520} {cx + 280} {by0 - 120} Z", RED))
    p.append(line(f"M{cx - 170} {by0 - 300} C{cx - 140} {by0 - 380} {cx - 80} {by0 - 410} {cx - 20} {by0 - 420}", 26))
    p += press_lines(cx, by0 - 230, 360, (-160, -125, -90), 120)
    p.append(hand(cx + 120, by0 - 400, 200, 0.6))
    # label plate
    lx0, lx1, ly0, ly1 = bx0 + 110, bx1 - 110, by0 + 140, by1 - 140
    p.append(ol(rr(lx0, ly0, lx1, ly1, 30), ORANGE, 26))
    a, b = "DEFINITELY NOT", "AN EXPLOSION"
    size = 150
    wmax = lx1 - lx0 - 120
    for t in (a, b):
        size = min(size, size * wmax / tp.width(t, size, "Inter-Black"))
    mid = (ly0 + ly1) / 2
    p.append(f'<path d="{tp.path(a, size, cx, mid - 30, "Inter-Black", "middle")}" fill="{INK}"/>')
    p.append(f'<path d="{tp.path(b, size, cx, mid - 30 + size * 1.15, "Inter-Black", "middle")}" fill="{INK}"/>')
    return p


def doorbell_parts():
    p = []
    x0, x1, y0, y1 = cx - 230, cx + 230, Y + 300, Y + 1300
    p.append(ol(rr(x0, y0, x1, y1, 200)))
    by = (y0 + y1) / 2 + 60
    p.append(ol(circ(cx, by, 150), "none", 28))
    p.append(ol(circ(cx, by, 95), RED, 28))
    p.append(ol(rr(cx - 110, y0 + 120, cx + 110, y0 + 230, 20), ORANGE, 22))
    p += press_lines(cx, by, 300, (-170, -140, 150, 180), 120)
    p.append(hand(cx + 40, by, -75, 0.7))
    return p


SHIRTS = [
    ("key-nuke", "Key Nuke", key_parts),
    ("lighter-nuke", "Lighter Nuke", lighter_parts),
    ("answer-nuke", "Answer Nuke", answer_parts),
    ("play-nuke", "Play Nuke", play_parts),
    ("elevator-nuke", "Elevator Nuke", elevator_parts),
    ("not-a-nuke", "Definitely Not A Nuke", notabutton_parts),
    ("doorbell-nuke", "Doorbell Nuke", doorbell_parts),
]

if __name__ == "__main__":
    only = sys.argv[1:]
    for fid, name, fn in SHIRTS:
        if not only or fid in only:
            write(fid, name, cloud_parts() + fn())
