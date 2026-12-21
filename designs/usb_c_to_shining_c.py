#!/usr/bin/env python3
"""USB C To Shining C. A short cable with a C plug on both ends. Front only."""
# GREEN PHONE EDIT
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import cairosvg
import textpath as tp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "usb-c-to-shining-c")

def t(x, y, s, z):
    return f'<path d="{tp.path(s, z, x, y, font="Inter-Bold")}" fill="#14281d"/>'

plug='''<g stroke="#14281d" stroke-width="26" stroke-linejoin="round">
<rect x="-60" y="-62" width="150" height="124" rx="30" fill="#2f9e5b"/>
<rect x="60" y="-125" width="430" height="250" rx="62" fill="#2f9e5b"/>
<path d="M490 -88 H690 Q738 -88 738 -40 V40 Q738 88 690 88 H490 Z" fill="#dfe5e8"/></g>
<path fill="none" d="M530 -44 H670" stroke="#fff" stroke-width="22" stroke-linecap="round"/>
<path fill="none" d="M130 -68 H410" stroke="#8fd6a8" stroke-width="22" stroke-linecap="round"/>'''
wire="M1330 1000 C1700 1000 1750 1480 2250 1480 S2800 1000 3170 1000"
art=f'''<g><path d="{wire}" fill="none" stroke="#14281d" stroke-width="118"/>
<path d="{wire}" fill="none" stroke="#2f9e5b" stroke-width="68"/>
<g transform="translate(3170 1000)">{plug}</g><g transform="translate(1330 1000) scale(-1 1)">{plug}</g>
{t(2250, 2130, "USB C to shining C", 430)}</g>'''


def build():
    os.makedirs(OUT, exist_ok=True)
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="4500" height="5400" viewBox="0 0 4500 5400">'
           f'<title>USB C To Shining C, front</title><g transform="translate(0 1150)">{art}</g></svg>')
    open(os.path.join(OUT, "front.svg"), "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(OUT, "front.png"), output_width=4500, output_height=5400)


if __name__ == "__main__":
    build()
