#!/usr/bin/env python3
"""Company brags with the brag missing. Front only, one ink, under the seal and wordmark.
Lines are lists of rows. A row ending in an underscore gets a real line to fill in."""
# ORANGE PHONE EDIT
import os
import cairosvg
import one_of_the_worlds as base
from one_of_the_worlds import tp, F, INK, CX, CY, RINGS, LOGO, SQUARES, S, TOP, LEFT, RIGHT, W, H, ROOT

TR = 0.012
SLOGANS = {
    "a-leading-provider-of": ["A leading provider of."],
    "voted-number-one-by": ["Voted number one", "by _"],
    "trusted-by-blank": ["Trusted by _", "of companies"],
    "ask-me-about-our": ["Ask me about", "our _"],
    "our-people-are-our": ["Our people are our."],
    "established": ["Established."],
    "award-eligible": ["Award eligible."],
    "serving-since-earlier": ["Serving customers", "since earlier."],
    "now-with-technology": ["Now with technology."],
    "over-one-customer": ["Over one", "customer served."],
    "technically-a-group": ["Technically a group."],
}


def build(folder, rows):
    out = os.path.join(ROOT, folder)
    os.makedirs(out, exist_ok=True)
    full, mid = RIGHT - LEFT, (LEFT + RIGHT) / 2
    size = min([112 if len(rows) == 1 else 92] + [full / tp.width(r, 1, F, TR) for r in rows if not r.endswith("_")])
    y = 1804 + size * 0.69
    art = "".join(f'<circle cx="{CX}" cy="{CY}" r="{r}" fill="none" stroke="{INK}" stroke-width="{w}"/>' for r, w in RINGS)
    art += f'<path d="{LOGO}" fill="{INK}" fill-rule="evenodd"/>'
    art += "".join(f'<rect x="{a}" y="{b}" width="34.4" height="34.4" fill="{INK}"/>' for a, b in SQUARES)
    for r in rows:
        if r.endswith("_"):
            t = r[:-1].strip()
            tw, gap, line = tp.width(t, size, F, TR), size * 0.24, 420
            x = mid - (tw + gap + line) / 2
            art += f'<path d="{tp.path(t, size, x, y, F, "start", TR)}" fill="{INK}"/>'
            art += f'<rect x="{x + tw + gap:.1f}" y="{y + 4:.1f}" width="{line}" height="9" fill="{INK}"/>'
        else:
            art += f'<path d="{tp.path(r, size, mid, y, F, "middle", TR)}" fill="{INK}"/>'
        y += size * 9 / 7
    title = " ".join(rows).replace("_", "blank")
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><title>{title}, front</title>'
           f'<g transform="translate({W / 2 - CX * S:.1f} {200 - TOP * S:.1f}) scale({S})">{art}</g></svg>')
    open(os.path.join(out, "front.svg"), "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(out, "front.png"), output_width=W, output_height=H, dpi=300)


if __name__ == "__main__":
    for k, v in SLOGANS.items():
        build(k, v)
