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
    diff = skia.PathOp.kDifference_PathOp
    p = []
    ox, oy, ow, oh = cx - 330, 3300, 660, 1100
    # finger from below, slightly angled, pushing the lever up
    fx, fy = cx, oy + 560
    finger = P(f"M{fx - 95} {fy + 40} C{fx - 95} {fy - 80} {fx + 95} {fy - 80} {fx + 95} {fy + 40} "
               f"L{fx + 120} {fy + 760} C{fx + 125} {fy + 820} {fx - 165} {fy + 820} {fx - 160} {fy + 760} Z")
    cut = union([finger, stroked(finger, LINE + 40)])
    ink = []
    ink.append(stroked(rrect(ox, oy, ox + ow, oy + oh, 60), LINE))
    for sy in (oy + 110, oy + oh - 110):
        ink.append(stroked(circle(cx, sy, 32), 22))
        ink.append(stroked(P(f"M{cx - 20} {sy} L{cx + 20} {sy}"), 14))
    ink.append(stroked(rrect(cx - 120, oy + 330, cx + 120, oy + oh - 330, 40), 30))
    for r in (230, 310):
        ink.append(stroked(P(f"M{cx + r * 0.5} {oy + 560 - r * 0.2} A{r} {r} 0 0 0 {cx + r * 0.75} {oy + 300}"), 26))
    lever = P(f"M{cx - 70} {oy + 560} L{cx - 55} {oy + 400} C{cx - 50} {oy + 350} {cx + 50} {oy + 350} {cx + 55} {oy + 400} L{cx + 70} {oy + 560} Z")
    ink.append(stroked(lever, 30))
    p.append(f'<path d="{svg_d(skia.Op(lever, cut, diff))}" fill="{RED}"/>')
    p.append(f'<path d="{svg_d(skia.Op(union(ink), cut, diff))}" fill="{INK}"/>')
    # finger outline, nail, knuckle creases
    p.append(f'<path d="{svg_d(finger)}" fill="none" stroke="{INK}" stroke-width="{LINE}" stroke-linejoin="round"/>')
    p.append(f'<path d="M{fx - 55} {fy + 10} C{fx - 50} {fy - 45} {fx + 50} {fy - 45} {fx + 55} {fy + 10} L{fx + 50} {fy + 110} L{fx - 50} {fy + 110} Z" fill="none" stroke="{INK}" stroke-width="22" stroke-linejoin="round"/>')
    for k, y in enumerate((fy + 290, fy + 340, fy + 560)):
        w = 50 if k < 2 else 70
        p.append(line(f"M{fx - w} {y} C{fx - w / 2} {y + 20} {fx + w / 2} {y + 20} {fx + w} {y}", 18))
    return p


def bulb_parts():
    p = []
    by = 3350
    # bulb glass, base pointing down
    glass = (f"M{cx} {by} C{cx + 330} {by} {cx + 420} {by + 300} {cx + 340} {by + 520} "
             f"C{cx + 280} {by + 680} {cx + 160} {by + 740} {cx + 150} {by + 860} L{cx - 150} {by + 860} "
             f"C{cx - 160} {by + 740} {cx - 280} {by + 680} {cx - 340} {by + 520} C{cx - 420} {by + 300} {cx - 330} {by} {cx} {by} Z")
    p.append(f'<path d="{glass}" fill="none" stroke="{INK}" stroke-width="{LINE}" stroke-linejoin="round"/>')
    p.append(line(f"M{cx - 70} {by + 860} L{cx - 70} {by + 560} C{cx - 70} {by + 450} {cx + 70} {by + 450} {cx + 70} {by + 560} L{cx + 70} {by + 860}", 22))
    p.append(line(f"M{cx - 70} {by + 560} C{cx - 40} {by + 500} {cx - 20} {by + 620} {cx} {by + 560} C{cx + 20} {by + 500} {cx + 40} {by + 620} {cx + 70} {by + 560}", 18))
    p.append(line(f"M{cx - 220} {by + 230} C{cx - 200} {by + 150} {cx - 140} {by + 100} {cx - 80} {by + 90}", 26))
    # screw base with threads
    p.append(f'<path d="M{cx - 160} {by + 860} L{cx + 160} {by + 860} L{cx + 160} {by + 1090} L{cx - 160} {by + 1090} Z" fill="{ORANGE}" stroke="{INK}" stroke-width="30" stroke-linejoin="round"/>')
    for k in range(4):
        y = by + 900 + k * 55
        p.append(line(f"M{cx - 160} {y} L{cx + 160} {y + 25}", 18))
    p.append(f'<path d="M{cx - 90} {by + 1090} L{cx + 90} {by + 1090} L{cx + 50} {by + 1160} L{cx - 50} {by + 1160} Z" fill="{INK}"/>')
    # socket below, bulb just above it
    sy = by + 1210
    p.append(f'<path d="M{cx - 230} {sy} L{cx + 230} {sy} L{cx + 230} {sy + 330} C{cx + 230} {sy + 420} {cx + 120} {sy + 450} {cx} {sy + 450} '
             f'C{cx - 120} {sy + 450} {cx - 230} {sy + 420} {cx - 230} {sy + 330} Z" fill="{RED}" stroke="{INK}" stroke-width="{LINE}" stroke-linejoin="round"/>')
    p.append(f'<path d="M{cx - 180} {sy} L{cx + 180} {sy} L{cx + 180} {sy + 70} L{cx - 180} {sy + 70} Z" fill="{INK}"/>')
    p.append(line(f"M{cx} {sy + 450} L{cx} {sy + 620}", 70))
    # twist arrows around the base
    for s in (1, -1):
        x0 = cx + s * 300
        p.append(line(f"M{x0} {by + 880} C{x0 + s * 90} {by + 940} {x0 + s * 90} {by + 1040} {x0} {by + 1100}", 30))
        tip = (x0, by + 1100)
        p.append(f'<path d="M{tip[0] - s * 10} {tip[1] + 40} L{tip[0] + s * 70} {tip[1] - 40} L{tip[0] - s * 60} {tip[1] - 30} Z" fill="{INK}"/>')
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
