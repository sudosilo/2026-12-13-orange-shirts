#!/usr/bin/env python3
"""What was Old MacDonald's URL? ee-eye-ee.io in an address bar with a barn for the site icon.
Front only, two inks: dark navy and barn red."""
# ORANGE PHONE EDIT
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import cairosvg
import textpath as tp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "old-macdonald-url")
W, H = 4500, 5400
INK, RED = "#1d2733", "#b3261e"
F = "Inter-Black"


def text(s, size, x, y, color, anchor="middle"):
    return f'<path d="{tp.path(s, size, x, y, F, anchor, -0.01)}" fill="{color}"/>'


def build():
    os.makedirs(OUT, exist_ok=True)
    size = 3800 / tp.width("Old MacDonald\u2019s", 1, F, -0.01)
    y = 420 + size * 0.727
    art = "".join(text(s, size, W / 2, y + i * size * 1.12, INK) for i, s in enumerate(["What was", "Old MacDonald\u2019s", "URL?"]))
    top = y + 2 * size * 1.12 + 330
    h = 860
    r = h / 2
    art += (f'<path d="M{350 + r} {top:.1f} H{4150 - r} A{r} {r} 0 0 1 {4150 - r} {top + h:.1f} H{350 + r} A{r} {r} 0 0 1 {350 + r} {top:.1f} Z" '
            f'fill="none" stroke="{INK}" stroke-width="80"/>')
    # barn: gambrel roof, wall, loft window and an X braced door, open areas show the shirt
    k = 0.76
    bx, by = 590, top + h / 2 - 325 * k
    art += (f'<g transform="translate({bx} {by:.1f}) scale({k})">'
            f'<path fill="{RED}" fill-rule="evenodd" d="M325 0 L540 110 L650 330 V650 H0 V330 L110 110 Z '
            f'M255 190 V310 H395 V190 Z M165 390 V608 H485 V390 Z"/>'
            f'<path fill="none" stroke="{RED}" stroke-width="42" d="M147 374 L503 626 M503 374 L147 626"/></g>')
    room0, room1 = bx + 650 * k + 110, 4150 - 200
    s2 = (room1 - room0) / tp.width("ee-eye-ee.io", 1, F, -0.01)
    s2 = min(s2, 900)
    art += text("ee-eye-ee.io", s2, (room0 + room1) / 2, top + h / 2 + s2 * 0.3, RED)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<title>What was Old MacDonald\u2019s URL, front</title>{art}</svg>')
    open(os.path.join(OUT, "front.svg"), "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(OUT, "front.png"), output_width=W, output_height=H, dpi=300)


if __name__ == "__main__":
    build()
