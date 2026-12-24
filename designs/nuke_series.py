#!/usr/bin/env python3
"""More of the Plug Nuke series: the same mushroom cloud over an everyday move that sets it off.
Switch Nuke: a finger flipping a light switch. Bulb Nuke: a bulb being screwed into a socket. No words, three inks."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cairosvg
import skia
import svgelements as se
from screenprint import svg_d, union, to_skia
from plug_nuke import circle, rrect, puffs, W, H, INK, RED, ORANGE, LINE

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cx = W / 2


def cloud_parts():
    diff = skia.PathOp.kDifference_PathOp
    p = []
    cap = union(puffs(cx, 1050, 820, 360, 14, 300, 0.15) + [circle(cx, 1050, 700)])
    ring = to_skia(se.Path(f"M{cx - 560} 1850 C{cx - 560} 1730 {cx + 560} 1730 {cx + 560} 1850 C{cx + 560} 1970 {cx - 560} 1970 {cx - 560} 1850 Z"))
    stem = to_skia(se.Path(f"M{cx - 330} 1350 C{cx - 260} 1800 {cx - 300} 2300 {cx - 420} 2700 "
                           f"L{cx + 420} 2700 C{cx + 300} 2300 {cx + 260} 1800 {cx + 330} 1350 Z"))
    base = union(puffs(cx, 2780, 900, 170, 14, 230, 0.15) + [circle(cx, 2850, 500)])
    base = skia.Op(base, to_skia(se.Path(f"M0 2980 L{W} 2980 L{W} 4000 L0 4000 Z")), diff)
    cloud = union([cap, ring, stem, base])
    p.append(f'<path d="{svg_d(cloud)}" fill="{ORANGE}"/>')
    capshade = skia.Op(cap, to_skia(se.Path(f"M0 0 L{W} 0 L{W} 1180 C3200 1100 1300 1100 0 1180 Z")), diff)
    core = to_skia(se.Path(f"M{cx - 140} 1400 C{cx - 110} 1900 {cx - 130} 2350 {cx - 200} 2700 L{cx + 200} 2700 "
                           f"C{cx + 130} 2350 {cx + 110} 1900 {cx + 140} 1400 Z"))
    baseshade = skia.Op(base, to_skia(se.Path(f"M0 0 L{W} 0 L{W} 2850 C3000 2800 1500 2800 0 2850 Z")), diff)
    p.append(f'<path d="{svg_d(union([capshade, core, baseshade]))}" fill="{RED}"/>')
    p.append(f'<path d="{svg_d(ring)}" fill="{ORANGE}" stroke="{INK}" stroke-width="{LINE * 0.8:.0f}" stroke-linejoin="round"/>')
    p.append(f'<path d="{svg_d(cloud)}" fill="none" stroke="{INK}" stroke-width="{LINE}" stroke-linejoin="round"/>')
    for x, y, r in ((cx - 420, 930, 170), (cx + 60, 820, 210), (cx + 470, 960, 160), (cx - 120, 1180, 140)):
        p.append(f'<path d="M{x - r} {y} A{r} {r} 0 0 1 {x + r} {y}" fill="none" stroke="{INK}" stroke-width="26" stroke-linecap="round"/>')
    return p


def line(d, w=30, color=INK):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def stroked(path, width, cap=skia.Paint.kRound_Cap):
    paint = skia.Paint(Style=skia.Paint.kStroke_Style, StrokeWidth=width, StrokeJoin=skia.Paint.kRound_Join, StrokeCap=cap)
    o = skia.Path(); paint.getFillPath(path, o); return o


def P(d):
    return to_skia(se.Path(d))


def switch_parts():
    """Profile view: wall on the right, plate and toggle seen edge on, finger pushing the lever up."""
    import math
    p = []
    wx = cx + 300
    # wall with hatching
    p.append(f'<rect x="{wx}" y="3250" width="60" height="1500" fill="{INK}"/>')
    for y in range(3300, 4750, 120):
        p.append(line(f"M{wx + 60} {y} L{wx + 160} {y - 80}", 20))
    # plate edge on, switch body, lever angled down (off)
    p.append(f'<rect x="{wx - 60}" y="3500" width="60" height="1000" rx="14" fill="none" stroke="{INK}" stroke-width="30"/>')
    p.append(f'<rect x="{wx - 120}" y="3930" width="60" height="140" rx="10" fill="{RED}" stroke="{INK}" stroke-width="26"/>')
    ang = math.radians(25)
    lx0, ly0 = wx - 120, 4000
    L = 300
    lx1, ly1 = lx0 - L * math.cos(ang), ly0 + L * math.sin(ang)
    p.append(f'<path d="M{lx0} {ly0}L{lx1:.0f} {ly1:.0f}" stroke="{INK}" stroke-width="120" stroke-linecap="round" fill="none"/>')
    p.append(f'<path d="M{lx0} {ly0}L{lx1:.0f} {ly1:.0f}" stroke="{RED}" stroke-width="60" stroke-linecap="round" fill="none"/>')
    # finger from lower left, tip under the lever end
    tx, ty = lx1 + 40, ly1 + 95
    fa = math.radians(-50)  # pointing up and to the right
    ux, uy = math.cos(fa), math.sin(fa)
    nx, ny = -uy, ux
    w = 95
    bx, by = tx - ux * 900, ty - uy * 900
    finger = (f"M{bx + nx * w:.0f} {by + ny * w:.0f} L{tx + nx * w:.0f} {ty + ny * w:.0f} "
              f"A{w} {w} 0 0 0 {tx - nx * w:.0f} {ty - ny * w:.0f} L{bx - nx * w:.0f} {by - ny * w:.0f}")
    p.append(f'<path d="{finger}" fill="none" stroke="{INK}" stroke-width="{LINE}" stroke-linejoin="round" stroke-linecap="round"/>')
    # nail on the top side of the tip
    n0x, n0y = tx - ux * 40 - nx * 70, ty - uy * 40 - ny * 70
    n1x, n1y = tx - ux * 200 - nx * 70, ty - uy * 200 - ny * 70
    p.append(line(f"M{n0x:.0f} {n0y:.0f} L{n1x:.0f} {n1y:.0f}", 22))
    for k in (330, 380, 620):
        kx, ky = tx - ux * k, ty - uy * k
        p.append(line(f"M{kx + nx * 60:.0f} {ky + ny * 60:.0f} L{kx + nx * 10:.0f} {ky + ny * 10:.0f}", 18))
    # motion arcs showing the lever about to flip up
    for r in (360, 440):
        a0, a1 = math.radians(160), math.radians(125)
        p.append(line(f"M{lx0 + r * math.cos(a0):.0f} {ly0 - r * math.sin(a0) + 200:.0f} A{r} {r} 0 0 1 {lx0 + r * math.cos(a1):.0f} {ly0 - r * math.sin(a1) + 40:.0f}", 26))
    return p


def bulb_parts():
    """Bulb hanging from a ceiling socket, pull string hanging down being tugged."""
    p = []
    top = 3180
    # ceiling line and socket
    p.append(f'<rect x="{cx - 420}" y="{top}" width="840" height="50" rx="12" fill="{INK}"/>')
    p.append(f'<path d="M{cx - 200} {top + 50} L{cx + 200} {top + 50} L{cx + 200} {top + 300} C{cx + 200} {top + 360} {cx + 150} {top + 380} {cx + 120} {top + 380} '
             f'L{cx - 120} {top + 380} C{cx - 150} {top + 380} {cx - 200} {top + 360} {cx - 200} {top + 300} Z" fill="{RED}" stroke="{INK}" stroke-width="{LINE}" stroke-linejoin="round"/>')
    # screw base
    b0 = top + 380
    p.append(f'<path d="M{cx - 150} {b0} L{cx + 150} {b0} L{cx + 150} {b0 + 200} L{cx - 150} {b0 + 200} Z" fill="{ORANGE}" stroke="{INK}" stroke-width="30" stroke-linejoin="round"/>')
    for k in range(3):
        y = b0 + 45 + k * 55
        p.append(line(f"M{cx - 150} {y} L{cx + 150} {y + 25}", 18))
    # glass hanging down
    g0 = b0 + 200
    glass = (f"M{cx - 150} {g0} C{cx - 160} {g0 + 110} {cx - 280} {g0 + 170} {cx - 340} {g0 + 330} "
             f"C{cx - 420} {g0 + 550} {cx - 330} {g0 + 860} {cx} {g0 + 860} C{cx + 330} {g0 + 860} {cx + 420} {g0 + 550} {cx + 340} {g0 + 330} "
             f"C{cx + 280} {g0 + 170} {cx + 160} {g0 + 110} {cx + 150} {g0} Z")
    p.append(f'<path d="{glass}" fill="none" stroke="{INK}" stroke-width="{LINE}" stroke-linejoin="round"/>')
    p.append(line(f"M{cx - 70} {g0} L{cx - 70} {g0 + 300} C{cx - 70} {g0 + 410} {cx + 70} {g0 + 410} {cx + 70} {g0 + 300} L{cx + 70} {g0}", 22))
    p.append(line(f"M{cx - 70} {g0 + 300} C{cx - 40} {g0 + 360} {cx - 20} {g0 + 240} {cx} {g0 + 300} C{cx + 20} {g0 + 360} {cx + 40} {g0 + 240} {cx + 70} {g0 + 300}", 18))
    p.append(line(f"M{cx + 220} {g0 + 640} C{cx + 200} {g0 + 720} {cx + 140} {g0 + 770} {cx + 80} {g0 + 780}", 26))
    # pull string from the socket side, hanging down past the bulb, pulled taut
    sx = cx + 480
    p.append(line(f"M{cx + 200} {top + 250} L{sx} {top + 250} L{sx} {top + 1700}", 24))
    p.append(f'<path d="M{sx - 55} {top + 1700} L{sx + 55} {top + 1700} L{sx + 75} {top + 1860} L{sx - 75} {top + 1860} Z" fill="{RED}" stroke="{INK}" stroke-width="26" stroke-linejoin="round"/>')
    # tug lines and a down arrow beside the pull
    for dx in (-160, 160):
        p.append(line(f"M{sx + dx} {top + 1560} L{sx + dx} {top + 1800}", 26))
    p.append(f'<path d="M{sx + 220} {top + 1790} L{sx + 100} {top + 1790} L{sx + 160} {top + 1880} Z" fill="{INK}"/>')
    p.append(f'<path d="M{sx - 220} {top + 1790} L{sx - 100} {top + 1790} L{sx - 160} {top + 1880} Z" fill="{INK}"/>')
    return p


def write(folder, title, parts):
    out = os.path.join(ROOT, folder)
    os.makedirs(out, exist_ok=True)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<title>{title}, front</title><g transform="translate(0 150)">' + "\n".join(parts) + "</g></svg>")
    open(os.path.join(out, "front.svg"), "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(out, "front.png"), output_width=W, output_height=H, dpi=300)


if __name__ == "__main__":
    write("switch-nuke", "Switch Nuke", cloud_parts() + switch_parts())
    write("bulb-nuke", "Bulb Nuke", cloud_parts() + bulb_parts())
