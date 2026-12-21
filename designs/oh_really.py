#!/usr/bin/env python3
"""Oh Really. A sweating red person and a broken thermometer in a puddle of mercury, with thought bubbles. Front only."""
# GREEN PHONE EDIT
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import cairosvg
import textpath as tp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "oh-really")

def t(x, y, s, z):
    return f'<path d="{tp.path(s, z, x, y, font="Inter-Bold")}" fill="#14281d"/>'

K='#14281d';M='#d42a1c';S='#f0705a';W='#fff'
def cloud(cx,cy,rx,ry,n,r):
    c=[(cx+rx*math.cos(2*math.pi*i/n),cy+ry*math.sin(2*math.pi*i/n)) for i in range(n)]
    o=''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{K}"/>' for x,y in c)
    i=''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r-30}" fill="{W}"/>' for x,y in c)
    return o+i+f'<ellipse cx="{cx}" cy="{cy}" rx="{rx+40}" ry="{ry+40}" fill="{W}"/>'
def dots(l): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{W}" stroke="{K}" stroke-width="28"/>' for x,y,r in l)
def limb(d,c,w=150): return f'<path d="{d}" fill="none" stroke="{K}" stroke-width="{w+56}"/><path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"/>'
def drop(x,y,s=1): return f'<path transform="translate({x} {y}) scale({s})" d="M0 -80 C-60 10 -60 70 0 70 S60 10 0 -80 Z" fill="#7cc8f0" stroke="{K}" stroke-width="22"/>'
person=f'''{limb("M860 2850 V3340",S)}{limb("M1140 2850 V3340",S)}
<path d="M940 3330 V3480 H660 Q660 3360 780 3340 Z M1060 3330 V3480 H1340 Q1340 3360 1220 3340 Z" fill="{W}" stroke="{K}" stroke-width="28"/>
<path d="M720 2700 H1280 V3080 H1030 L1000 2960 L970 3080 H720 Z" fill="#4d7fb0" stroke="{K}" stroke-width="28"/>
{limb("M1240 2290 C1400 2450 1420 2600 1400 2790",S,130)}
{limb("M760 2290 C600 2450 580 2600 600 2790",S,130)}
{limb("M1000 1950 V2150",S,150)}
<path d="M790 2130 Q1000 2220 1210 2130 Q1290 2150 1310 2260 L1280 2760 H720 L690 2260 Q710 2150 790 2130 Z" fill="#2f9e5b" stroke="{K}" stroke-width="28"/>
<circle cx="1000" cy="1720" r="330" fill="{S}" stroke="{K}" stroke-width="28"/>
<path d="M680 1660 C660 1380 860 1310 1010 1330 C1200 1330 1350 1440 1320 1660 C1240 1610 1200 1560 1180 1500 C1040 1570 830 1560 760 1510 C750 1580 720 1630 680 1660 Z" fill="#5b3a24" stroke="{K}" stroke-width="28"/>
<path fill="none" d="M810 1700 H930 M1070 1700 H1190" stroke="{K}" stroke-width="30"/>
<path fill="none" d="M870 1712 v32 M1130 1712 v32" stroke="{K}" stroke-width="42"/>
<path d="M890 1900 q28 -46 56 0 t56 0 t56 0 t56 0" fill="none" stroke="{K}" stroke-width="28"/>
{drop(570,1560)}{drop(500,1850,.8)}{drop(1430,1600)}{drop(1500,1890,.8)}{drop(765,1800,.65)}{drop(1235,1830,.65)}'''
puddle=f'''<path d="M2050 3480 C1900 3380 2150 3290 2500 3310 C2900 3250 3500 3270 3800 3290 C4200 3270 4400 3400 4230 3500 C4150 3640 3700 3600 3400 3640 C3000 3690 2700 3610 2450 3620 C2200 3620 2050 3580 2050 3480 Z" fill="{M}" stroke="{K}" stroke-width="28"/>
<path d="M2300 3530 q130 40 280 30 M3750 3540 q160 0 260 -40" fill="none" stroke="#ff9a8a" stroke-width="28"/>'''
# thermometer drawn along +x from the bulb
therm=f'''<g transform="translate(2420 3140) rotate(3)">
<path d="M262 -150 H1420 L1360 -95 L1430 -40 L1350 15 L1425 75 L1365 120 L1410 150 H262 A302 302 0 1 1 262 -150 Z" fill="{W}" stroke="{K}" stroke-width="32"/>
<circle r="215" fill="{M}"/><path d="M190 -62 H620 Q680 0 610 62 H190 Z" fill="{M}"/>
<path d="M1180 62 Q1300 20 1375 40 L1350 15 L1425 75 L1365 120 L1385 140 H1100 Q1120 80 1180 62 Z" fill="{M}"/>
{''.join(f'<path fill="none" d="M{x} -132 v{70 if i%2 else 45}" stroke="{K}" stroke-width="22"/>' for i,x in enumerate(range(420,1300,110)))}
<g transform="rotate(-3)"><path fill="none" d="M-130 -50 H-30 M40 -50 H140" stroke="{W}" stroke-width="30"/><path fill="none" d="M-60 -36 v26 M110 -36 v26" stroke="{W}" stroke-width="38"/>
<path fill="none" d="M-60 95 H80" stroke="{W}" stroke-width="28"/></g></g>'''
art=f'''<g stroke-linecap="round" stroke-linejoin="round">{person}{puddle}{therm}
{cloud(1500,540,1000,270,14,250)}{dots([(1330,1130,62),(1225,1235,38)])}
{cloud(3150,1880,870,300,13,260)}{dots([(2700,2530,80),(2570,2690,52)])}</g>
<g>
{t(1500,500,"Man, it's",265)}{t(1500,775,"hot outside",265)}
{t(3150,1850,"Oh really?",270)}{t(3150,2130,"You don't say...",215)}</g>'''


def build():
    os.makedirs(OUT, exist_ok=True)
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="4500" height="5400" viewBox="0 0 4500 5400">'
           f'<title>Oh Really, front</title><g transform="translate(0 750)">{art}</g></svg>')
    open(os.path.join(OUT, "front.svg"), "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(OUT, "front.png"), output_width=4500, output_height=5400)


if __name__ == "__main__":
    build()
