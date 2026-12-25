#!/usr/bin/env python3
"""Animals With Pockets. Thirteen animals that really have a pouch, each pouch drawn as a denim pocket. Four inks, no words.
Every animal stands on y=0 with x=0 in the middle."""
import cairosvg
from kit import *
import flat

BRN, GRY, BLU = "#b0733c", "#a9b1b6", "#3a78b0"
LW = 30


def flip(p):
    m = skia.Matrix(); m.setScale(-1, 1); q = skia.Path(p); q.transform(m); return q
def two(p):
    p = P(p) if isinstance(p, str) else p
    return (p, flip(p))
def half(d):
    """Right half of a symmetric shape (let it cross x=0 a little) made whole."""
    return join(two(d))
def tube(ctl):
    """Smooth tapered limb through (x, y, radius) points."""
    n, pts = len(ctl), []
    for i in range(n - 1):
        g = [ctl[max(0, min(n - 1, j))] for j in (i - 1, i, i + 1, i + 2)]
        for q in range(7):
            t = q / 7
            pts.append(tuple(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3) for a, b, c, d in zip(*g)))
    pts.append(ctl[-1])
    return join([limb(*pts[i], *pts[i + 1]) if math.hypot(pts[i][0] - pts[i + 1][0], pts[i][1] - pts[i + 1][1]) > abs(pts[i][2] - pts[i + 1][2]) else C(*pts[i]) for i in range(len(pts) - 1)])
def dash(a, pts, on=30, off=24, w=11, c="W"):
    """Stitching along a polyline."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        L = math.hypot(x1 - x0, y1 - y0); n = max(1, round((L + off) / (on + off))); st = (L + off) / n
        ux, uy = (x1 - x0) / L, (y1 - y0) / L
        for i in range(n):
            s = i * st + 6; e = s + st - off - 12
            a.l(f"M{x0+ux*s} {y0+uy*s} L{x0+ux*e} {y0+uy*e}", w, c)
def pocket(w=400, h=360, halo=False):
    """Jeans pocket, top edge centred on 0,0."""
    a = Art(); q = w / 2
    s = P(f"M{-q} 0 L{q} 0 L{q*.94} {h*.74} L0 {h} L{-q*.94} {h*.74} Z")
    if halo: a.f(stroke(s, LW + 44), "W")
    a.o(s, BLU, LW)
    a.l(f"M{-q+12} {h*.2} L{q-12} {h*.2}", 13, INK)
    i = 34
    dash(a, [(-q + i, h * .1), (q - i, h * .1)])
    dash(a, [(-q + i, h * .3), (-q * .94 + i, h * .7), (0, h - i * 1.1), (q * .94 - i, h * .7), (q - i, h * .3)])
    for s in (-1, 1): a.f(C(s * (q - 6), 10, 17), "W"); a.l(C(s * (q - 6), 10, 17), 10)
    return a
def eye(a, x, y, r=30, ring=0):
    if ring: a.f(C(x, y, r + ring), "W")
    a.f(C(x, y, r), INK); a.f(C(x + r * .32, y - r * .36, r * .34), "W")
def eyes(a, x, y, r=30, ring=0):
    eye(a, -x, y, r, ring); eye(a, x, y, r, ring)
def claws(a, x, y, n=3, dx=46, ln=36, c=INK):
    for i in range(n): a.l(f"M{x+(i-(n-1)/2)*dx} {y} L{x+(i-(n-1)/2)*dx} {y+ln}", 15, c)


# ---------- animals
def roo_head(joey=False):
    a = Art()
    for p in two("M60 -170 C40 -330 90 -500 190 -560 C290 -460 270 -270 170 -130 Z"): a.o(p, BRN, LW)
    for p in two("M118 -190 C100 -310 130 -410 185 -470 C230 -390 215 -280 160 -180 Z"): a.f(p, "W")
    a.o(half("M-10 -210 C120 -215 215 -130 205 10 C195 110 150 150 140 230 C128 320 70 350 -10 350 Z"), BRN, LW)
    a.o(half("M-10 130 C70 130 122 180 118 240 C108 312 60 336 -10 336 Z"), "W", 0)
    a.f(half("M-5 150 C60 146 88 170 80 200 C66 236 30 246 -5 246 Z"), INK)
    a.l("M0 240 L0 280 M-54 272 C-30 300 30 300 54 272", 15)
    eyes(a, 122, -10, 36); return a
def kangaroo():
    a = Art()
    a.o(tube([(200, -260, 170), (460, -130, 120), (700, -120, 84), (860, -230, 58), (900, -360, 36)]), BRN, LW)
    a.o(half("M-10 -1420 C110 -1420 160 -1330 200 -1200 C290 -1060 330 -900 400 -700 C470 -480 440 -160 250 -90 L-10 -70 Z"), BRN, LW)
    a.f(half("M-10 -1130 C120 -1120 190 -940 230 -740 C280 -500 250 -200 120 -120 L-10 -100 Z"), "W")
    for s in two("M250 -520 C470 -540 540 -330 460 -160 C430 -90 330 -70 250 -110 Z"): a.o(s, BRN, LW)
    for s in two(R(190, -130, 560, 0, 62)): a.o(s, BRN, LW)
    for x in (-430, 430): claws(a, x, -52, 3, 62, 30)
    a.add(roo_head(), 0, -760, 0, .52); a.add(pocket(470, 420), 0, -640)
    for s in two(tube([(235, -1130, 74), (370, -930, 62), (262, -790, 54)])): a.o(s, BRN, LW)
    for x in (-250, 250): claws(a, x, -770, 3, 34, 28)
    a.add(roo_head(), 0, -1580, 0, 1.12)
    return a

def koala_head():
    a = Art()
    for p in two("M250 -190 C260 -350 430 -390 520 -290 C600 -210 580 -60 470 10 C420 40 340 40 280 20 Z"): a.o(p, GRY, LW)
    for p in two("M320 -190 C340 -280 430 -290 470 -220 C500 -160 480 -80 420 -40 L396 -78 L372 -28 L340 -60 Z"): a.f(p, "W")
    a.o(half("M-10 -330 C210 -335 370 -200 375 0 C380 190 240 290 -10 290 Z"), GRY, LW)
    a.f(half("M-10 160 C70 160 140 190 150 220 C110 262 60 274 -10 274 Z"), "W")
    a.f(half("M-10 -110 C70 -110 96 -40 96 40 C96 120 60 160 -10 160 Z"), INK); a.l("M-34 -50 C-44 -20 -46 10 -42 40", 17, "W")
    a.l("M-56 204 C-20 232 20 232 56 204", 15)
    eyes(a, 190, -40, 36); return a
def koala():
    a = Art()
    a.o(half("M-10 -800 C220 -800 360 -600 380 -360 C395 -140 260 -40 -10 -40 Z"), GRY, LW)
    a.f(half("M-10 -700 C160 -690 210 -520 215 -350 C215 -160 120 -60 -10 -60 Z"), "W")
    for s in two(E(300, -100, 170, 110)): a.o(s, GRY, LW)
    for x in (-320, 320): claws(a, x, -58, 3, 60, 34)
    a.add(koala_head(), 0, -500, 0, .44); a.add(pocket(420, 350), 0, -420)
    for s in two(tube([(330, -600, 100), (400, -430, 88), (285, -330, 74)])): a.o(s, GRY, LW)
    for x in (-262, 262): claws(a, x, -318, 3, 40, 30)
    return a.add(koala_head(), 0, -960, 0, 1.0)

def wombat_head():
    a = Art()
    for p in two("M170 -230 C190 -340 290 -370 340 -310 C370 -260 340 -170 290 -120 Z"): a.o(p, BRN, LW)
    for p in two("M228 -232 C240 -290 290 -300 306 -272 C316 -240 300 -200 276 -176 Z"): a.f(p, INK)
    a.o(half("M-10 -270 C200 -280 350 -170 370 10 C385 180 240 260 -10 260 Z"), BRN, LW)
    a.o(half("M-10 -10 C120 -20 210 50 200 130 C190 210 100 232 -10 232 Z"), "W", 0)
    a.f(half("M-10 -40 C80 -46 130 -10 122 40 C110 90 50 104 -10 104 Z"), INK); a.l("M-60 -8 C-40 -18 -20 -20 0 -20", 14, "W")
    a.l("M0 100 L0 140 M-70 140 C-40 172 40 172 70 140", 15)
    eyes(a, 205, -70, 32); return a
def wombat():
    a = Art()
    a.o(half("M-10 -900 C300 -900 520 -720 540 -420 C555 -150 380 -40 -10 -40 Z"), BRN, LW)
    a.f(half("M-10 -760 C200 -750 330 -600 335 -400 C340 -180 200 -64 -10 -64 Z"), "W")
    for s in two(R(170, -130, 500, 0, 64)): a.o(s, BRN, LW)
    for x in (-335, 335): claws(a, x, -50, 4, 56, 32)
    # a wombat pouch opens backwards, so hers is on upside down
    b = Art().add(wombat_head(), 0, 0, 0, .46); a.add(b, 0, -130, 180)
    a.add(pocket(450, 370), 0, -190, 180)
    for s in two(tube([(440, -640, 110), (500, -470, 96), (360, -360, 82)])): a.o(s, BRN, LW)
    for x in (-335, 335): claws(a, x, -346, 3, 42, 32)
    return a.add(wombat_head(), 0, -960, 0, 1.12)

def possum_head(teeth=True):
    a = Art()
    for p in two(E(235, -220, 105, 115)): a.o(p, INK, LW)
    for p in two(E(245, -215, 52, 62)): a.f(p, BRN)
    a.o(half("M-10 -250 C150 -255 270 -170 275 -40 C275 90 190 150 130 240 C100 296 60 316 -10 316 Z"), "W", LW)
    for p in two("M60 -100 C120 -190 220 -150 215 -60 C190 10 110 20 70 -10 Z"): a.f(p, GRY)
    a.f(P("M0 -236 L46 -236 C36 -160 20 -110 0 -70 C-20 -110 -36 -160 -46 -236 Z"), GRY)
    if teeth:
        a.f(half("M-5 196 C50 196 110 160 150 84 C160 170 100 286 -5 286 Z"), INK)
        for x, y in ((26, 200), (62, 186), (96, 160)):
            for s in (-1, 1): a.f(P(f"M{s*(x-17)} {y+2} L{s*(x+17)} {y-14} L{s*(x+3)} {y+40} Z"), "W")
    a.o(E(0, 160 if teeth else 190, 52, 40), BRN, 18)
    eyes(a, 130, -66, 36); return a
def opossum():
    a = Art()
    t = [(300, -170, 60), (560, -110, 48), (700, -260, 40), (690, -480, 34), (560, -560, 28), (490, -460, 22), (560, -390, 15)]
    a.o(tube(t), BRN, LW)
    for x, y, u, v in ((520, -168, 540, -72), (610, -190, 690, -130), (662, -300, 738, -270), (660, -420, 728, -420)): a.l(f"M{x} {y} L{u} {v}", 13)
    a.o(half("M-10 -900 C170 -900 260 -740 330 -520 C410 -270 330 -40 -10 -40 Z"), GRY, LW)
    a.f(half("M-10 -700 C120 -690 180 -520 190 -350 C190 -160 120 -60 -10 -60 Z"), "W")
    for s in two(E(230, -70, 160, 72)): a.o(s, BRN, LW)
    for x in (-240, 240): claws(a, x, -52, 4, 48, 36)
    for x, y, r in ((-165, -465, -20), (165, -465, 20), (0, -500, 0)): a.add(possum_head(False), x, y, r, .36)
    a.add(pocket(440, 360), 0, -410)
    for s in two(tube([(250, -680, 74), (370, -530, 64), (290, -400, 54)])): a.o(s, GRY, LW)
    for s in two(tube([(300, -420, 50), (258, -366, 46)])): a.o(s, BRN, LW)
    return a.add(possum_head(), 0, -1010, 0, 1.15)

def devil_head():
    a = Art()
    for p in two("M130 -190 C150 -330 270 -390 350 -320 C390 -240 340 -120 270 -60 Z"): a.o(p, INK, LW)
    for p in two("M200 -200 C215 -280 280 -310 312 -272 C326 -220 300 -160 262 -122 Z"): a.f(p, BRN)
    a.f(half("M-10 -260 C180 -265 330 -150 340 20 C345 200 230 330 -10 340 Z"), INK)
    m = half("M-10 60 C120 50 210 20 262 -10 C280 160 190 290 -10 292 Z")
    a.f(stroke(m, 16), "W"); a.f(m, BRN)
    a.f(half("M-10 214 C70 206 120 226 140 246 C100 282 60 290 -10 290 Z"), "W")
    for x, y, w, h in ((40, 56, 44, 50), (118, 42, 46, 84), (190, 22, 40, 52)):
        for s in (-1, 1): a.f(P(f"M{s*(x-w)} {y+8} L{s*(x+w)} {y-10} L{s*x} {y+h} Z"), "W")
    for x, y, w, h in ((52, 296, 36, 48), (130, 268, 38, 72)):
        for s in (-1, 1): a.o(P(f"M{s*(x-w)} {y+4} L{s*(x+w)} {y-28} L{s*(x-4)} {y-h-14} Z"), "W", 10)
    a.f(E(0, 0, 84, 50), "W"); a.f(E(0, 0, 66, 36), INK); a.l("M-26 -12 L8 -16", 11, "W")
    for s in (-1, 1): a.f(C(s * 152, -96, 48), "W"); a.f(C(s * 142, -86, 22), INK); a.f(P(f"M{s*70} -100 L{s*220} -170 L{s*200} -190 L{s*60} -160 Z"), INK)
    for x, y, u, v in ((250, 60, 420, 30), (252, 100, 420, 110)):
        for s in (-1, 1): a.l(f"M{s*(x+70)} {y} L{s*(u+20)} {v}", 13)
    return a
def devil():
    a = Art()
    a.o(tube([(280, -200, 120), (520, -150, 90), (700, -240, 40)]), INK, LW)
    a.o(half("M-10 -860 C220 -860 330 -660 370 -420 C400 -160 290 -40 -10 -40 Z"), INK, LW)
    for s in two(E(250, -76, 170, 78)): a.f(stroke(s, 44), "W"); a.f(s, INK)
    for x in (-265, 265): claws(a, x, -56, 4, 50, 34, "W")
    a.f(P("M-230 -650 C-100 -560 100 -560 230 -650 L250 -560 C100 -470 -100 -470 -250 -560 Z"), "W")
    b = Art().f(stroke(half("M-10 -260 C180 -265 330 -150 340 20 L340 300 L-10 340 Z"), 90), "W").add(devil_head())
    a.add(b, 0, -470, 0, .4); a.add(pocket(430, 350, True), 0, -390)
    for s in two(tube([(310, -640, 84), (400, -480, 72), (300, -350, 60)])): a.f(stroke(s, 44), "W"); a.f(s, INK)
    for x in (-296, 296): claws(a, x, -336, 3, 36, 30, "W")
    return a.add(devil_head(), 0, -1010, 0, 1.12)

def quokka_head():
    a = Art()
    for p in two(E(225, -235, 92, 96)): a.o(p, BRN, LW)
    for p in two(E(228, -230, 44, 50)): a.f(p, "W")
    a.o(half("M-10 -280 C190 -285 290 -160 310 0 C345 170 220 280 -10 280 Z"), BRN, LW)
    a.f(half("M-10 20 C120 0 230 70 240 140 C220 226 120 262 -10 262 Z"), "W")
    a.f(half("M-5 0 C50 -6 86 16 78 46 C64 84 30 94 -5 94 Z"), INK)
    a.f(half("M-5 128 C70 128 130 110 172 76 C168 180 80 226 -5 226 Z"), INK); a.f(half("M-5 188 C40 184 70 192 88 200 C56 218 30 222 -5 222 Z"), BRN)
    a.f(R(-42, 126, 42, 158, 8), "W"); a.l("M0 90 L0 126", 14)
    eyes(a, 150, -70, 38); return a
def quokka():
    a = Art()
    a.o(tube([(200, -140, 80), (420, -60, 46), (600, -90, 24)]), BRN, LW)
    a.o(half("M-10 -780 C220 -780 350 -590 370 -370 C385 -140 260 -40 -10 -40 Z"), BRN, LW)
    a.f(half("M-10 -680 C140 -670 215 -520 220 -350 C220 -160 120 -60 -10 -60 Z"), "W")
    for s in two(R(80, -120, 400, 0, 60)): a.o(s, BRN, LW)
    for x in (-270, 270): claws(a, x, -46, 3, 60, 28)
    a.add(quokka_head(), 0, -490, 0, .44); a.add(pocket(420, 340), 0, -400)
    a.o(tube([(-300, -600, 82), (-380, -450, 72), (-275, -350, 58)]), BRN, LW); claws(a, -262, -340, 3, 34, 28)
    a.o(tube([(290, -610, 82), (470, -690, 66), (520, -880, 58)]), BRN, LW)
    for d in ("M494 -900 L484 -948", "M524 -906 L526 -956", "M552 -892 L570 -938"): a.l(d, 15)
    return a.add(quokka_head(), 0, -960, 0, 1.12)

def glider_head():
    a = Art()
    for p in two("M130 -120 C150 -270 270 -330 330 -270 C370 -200 320 -80 230 -20 Z"): a.o(p, GRY, LW)
    for p in two("M196 -130 C210 -215 270 -245 296 -222 C310 -170 280 -110 236 -76 Z"): a.f(p, "W")
    a.o(half("M-10 -190 C140 -195 250 -110 245 20 C235 130 110 190 -10 200 Z"), GRY, LW)
    a.f(half("M-10 -176 L34 -176 C40 -100 30 -20 -10 30 Z"), INK)
    a.f(half("M-10 90 C60 60 150 40 190 80 C150 150 60 182 -10 184 Z"), "W")
    a.f(E(0, 96, 36, 28), INK); a.l("M-36 142 C-14 162 14 162 36 142", 14)
    eyes(a, 122, 0, 56, 10); return a
def glider():
    a = Art()
    a.o(tube([(0, 330, 70), (-60, 520, 84), (40, 720, 94), (180, 850, 84), (300, 860, 50)]), GRY, LW)
    a.f(op(tube([(0, 330, 70), (-60, 520, 84), (40, 720, 94), (180, 850, 84), (300, 860, 50)]), P("M170 700 L460 700 L460 980 L110 980 Z"), IN), INK)
    mem = half("M-10 -260 L160 -260 C300 -330 480 -430 640 -480 C560 -200 540 120 600 420 C420 380 260 380 140 460 L-10 480 Z")
    a.o(mem, GRY, LW); a.l(half("M-10 -200 L200 -200 C330 -270 440 -330 560 -380 C500 -160 480 90 520 330 C390 310 260 320 130 390 L-10 400 Z"), 16)
    a.o(half("M-10 -300 C140 -300 200 -160 210 40 C215 260 140 430 -10 430 Z"), "W", LW)
    for s in two(tube([(630, -480, 40), (700, -530, 40)])): a.o(s, "W", 24)
    for s in two(tube([(590, 420, 40), (650, 480, 40)])): a.o(s, "W", 24)
    for s in (-1, 1):
        for x, y, u, v in ((720, -556, 740, -600), (738, -536, 780, -560), (742, -512, 788, -512), (668, 506, 684, 550), (686, 488, 726, 516), (690, 466, 736, 466)): a.l(f"M{s*x} {y} L{s*u} {v}", 14)
    a.add(glider_head(), 0, 30, 0, .46); a.add(pocket(330, 300), 0, 80)
    return a.add(glider_head(), 0, -390, 0, 1.15)

def bilby_head():
    a = Art()
    for p in two("M50 -120 C20 -330 90 -640 230 -760 C340 -620 350 -330 220 -90 Z"): a.o(p, GRY, LW)
    for p in two("M118 -170 C100 -350 150 -540 224 -640 C280 -520 280 -330 196 -160 Z"): a.f(p, BRN)
    a.o(half("M-10 -190 C120 -195 215 -120 210 0 C200 110 100 180 76 330 C66 390 40 410 -10 410 Z"), GRY, LW)
    a.f(half("M-10 60 C60 90 90 160 62 330 C54 384 36 394 -10 394 Z"), "W")
    a.f(E(0, 366, 50, 38), BRN); a.l(E(0, 366, 50, 38), 15)
    for x, y, u, v in ((78, 250, 210, 220), (74, 290, 214, 296)):
        for s in (-1, 1): a.l(f"M{s*x} {y} L{s*u} {v}", 11)
    eyes(a, 116, -20, 36); return a
def bilby():
    a = Art()
    t = tube([(200, -160, 80), (430, -90, 60), (600, -220, 54), (640, -420, 40), (610, -560, 22)])
    a.o(t, "W", LW); a.f(op(t, P("M200 -400 L395 -400 L480 60 L100 60 Z"), IN), GRY); a.f(op(t, P("M395 -300 L540 -320 L560 60 L420 60 Z"), IN), INK); a.l(t, LW)
    a.o(half("M-10 -900 C180 -900 290 -660 320 -380 C340 -140 240 -40 -10 -40 Z"), GRY, LW)
    a.f(half("M-10 -680 C130 -670 190 -520 195 -350 C195 -160 110 -60 -10 -60 Z"), "W")
    for s in two(R(70, -110, 400, 0, 55)): a.o(s, "W", LW)
    for x in (-280, 280): claws(a, x, -46, 3, 56, 28)
    a.add(bilby_head(), 0, -430, 0, .36); a.add(pocket(400, 340), 0, -390)
    for s in two(tube([(250, -620, 72), (350, -480, 62), (262, -350, 50)])): a.o(s, GRY, LW)
    for x in (-252, 252): claws(a, x, -334, 3, 32, 30)
    return a.add(bilby_head(), 0, -1150, 0, 1.05)

def echidna():
    a = Art()
    n = 21; pts = []
    for i in range(n * 2 + 1):
        t = math.radians(200 - i * 220 / (n * 2)); r = (650, 500)[i % 2]
        pts.append((r * math.cos(t) * .92, -560 - r * math.sin(t)))
    sp = P("M" + " L".join(f"{x} {y}" for x, y in pts) + " C560 -160 480 -70 380 -60 L-380 -60 C-480 -70 -560 -160 " + f"{pts[0][0]} {pts[0][1]} Z")
    a.o(sp, INK, LW)
    for row, (r, m) in enumerate(((500, 17), (400, 13))):
        for i in range(m):
            t = math.radians(188 - i * 196 / (m - 1)); c, s = math.cos(t) * .92, math.sin(t)
            x, y = r * c, -560 - r * s; nx, ny = -s, -c
            a.f(P(f"M{x+nx*22} {y+ny*22} L{x+c*104} {y-s*104} L{x-nx*22} {y-ny*22} Z"), "W" if row else BRN)
    a.o(half("M-10 -880 C200 -880 330 -720 350 -460 C360 -180 260 -40 -10 -40 Z"), BRN, LW)
    for s in two(E(230, -66, 160, 70)): a.o(s, BRN, LW)
    for x in (-240, 240): claws(a, x, -56, 4, 52, 44)
    a.o("M-130 -380 C-130 -500 -70 -570 -10 -570 C50 -570 110 -500 110 -380 Z", "W", LW)
    a.add(pocket(420, 330), 0, -410)
    for s in two(tube([(320, -590, 78), (400, -450, 70), (300, -340, 58)])): a.o(s, BRN, LW)
    for x in (-296, 296): claws(a, x, -326, 3, 38, 40)
    a.f(E(-170, -790, 62, 56), "W"); a.f(E(170, -790, 62, 56), "W"); eyes(a, 166, -786, 32)
    a.o(tube([(0, -770, 96), (50, -690, 58), (150, -650, 42), (260, -668, 32)]), INK, 20); a.l("M-24 -790 C-16 -744 10 -710 50 -694", 15, "W")
    return a

def horse(baby=False):
    """Seahorse in profile, facing left."""
    a = Art()
    sp = [(120, -1180, 120), (170, -960, 130), (110, -720, 190), (90, -520, 170), (170, -340, 100), (210, -190, 70), (150, -60, 54), (20, -40, 42), (-20, -130, 32), (50, -170, 22)]
    if not baby:
        a.o("M240 -900 C400 -960 500 -860 480 -740 C470 -640 380 -570 260 -580 Z", GRY, LW)
        for d in ("M280 -850 L440 -850", "M290 -770 L460 -760", "M280 -680 L430 -660"): a.l(d, 14)
    for d in ("M70 -1250 L20 -1390 L130 -1330 L170 -1440 L210 -1310 L320 -1340 L250 -1200 Z",): a.o(d, BRN, LW)
    for x, y in ((300, -1080), (312, -960)): a.o(f"M{x-40} {y-60} L{x+70} {y} L{x-40} {y+60} Z", BRN, LW)
    b = tube(sp); a.o(b, BRN, LW)
    a.o(join([limb(60, -1170, 70, -190, -1110, 40), R(-250, -1160, -190, -1050, 26)]), BRN, LW)
    a.f(op(join([C(120, -1180, 120 - LW / 2), limb(60, -1170, 70 - LW / 2, -170, -1115, 40 - LW / 2)]), P("M-150 -1300 L400 -1300 L400 -900 L-150 -900 Z"), IN), BRN)
    a.f(C(100, -1200, 58), "W"); a.f(C(88, -1198, 32), INK); a.f(C(98, -1210, 11), "W")
    for y, x0, x1 in () if baby else ((-960, 60, 300), (-860, 20, 300), (-420, 20, 240), (-330, 80, 260), (-250, 120, 290)): a.clip(b, f"M{x0} {y} C{x0+60} {y+34} {x1-60} {y+34} {x1} {y}", 15)
    return a
def seahorse():
    a = horse()
    for x, y, r in ((-150, -360, -12), (-10, -380, 0), (110, -350, 10)): a.add(horse(True), x, y, r, .25)
    return a.add(pocket(440, 340), 0, -560, 5)

def otter_head():
    a = Art()
    for p in two(C(260, -170, 66)): a.o(p, BRN, LW)
    a.o(half("M-10 -270 C190 -275 310 -150 310 10 C310 170 190 260 -10 260 Z"), GRY, LW)
    a.f(op(half("M-10 -255 C185 -260 295 -150 295 -40 C200 -110 80 -110 -10 -90 Z"), half("M-10 -270 C190 -275 310 -150 310 10 L-10 10 Z"), IN), BRN)
    for p in two(E(72, 100, 92, 74)): a.f(p, "W")
    a.f(half("M-5 -10 C60 -14 84 12 70 44 C50 78 20 88 -5 88 Z"), INK)
    a.l("M0 84 L0 124 M-76 128 C-50 160 -14 156 0 124 C14 156 50 160 76 128", 15)
    for x, y, u, v in ((120, 80, 380, 50), (126, 108, 390, 110), (120, 136, 370, 170)):
        for s in (-1, 1): a.l(f"M{s*x} {y} L{s*u} {v}", 11)
    eyes(a, 150, -30, 36); return a
def otter():
    a = Art()
    a.o(tube([(140, -200, 110), (360, -110, 80), (560, -120, 54)]), BRN, LW)
    a.o(half("M-10 -1040 C200 -1040 270 -900 300 -700 C350 -400 350 -60 -10 -50 Z"), BRN, LW)
    for s in two("M60 -120 C160 -160 330 -130 390 -40 C360 10 100 10 60 -10 Z"): a.o(s, BRN, LW)
    for s in (-1, 1): a.l(f"M{s*220} -80 L{s*250} -20 M{s*290} -84 L{s*325} -30", 14)
    # one arm up, the armpit pocket holds a rock and a clam
    a.o("M170 -640 C130 -760 200 -860 290 -830 C360 -810 380 -730 350 -640 Z", GRY, LW); a.l("M220 -760 L262 -720 L300 -760", 13)
    a.o("M10 -640 C-20 -740 40 -800 110 -790 C190 -780 220 -720 190 -640 Z", "W", LW)
    for d in ("M100 -650 L50 -750", "M104 -650 L104 -776", "M110 -650 L160 -744"): a.l(d, 13)
    a.add(pocket(370, 330), 180, -650, -4)
    a.o(tube([(230, -900, 88), (440, -1010, 76), (520, -1240, 66)]), BRN, LW); claws(a, 524, -1292, 3, 36, 34)
    a.o(tube([(-230, -870, 88), (-330, -640, 76), (-190, -500, 64)]), BRN, LW); claws(a, -176, -510, 3, 36, 32)
    return a.add(otter_head(), 0, -1130, 0, 1.15)

def pelican():
    """Faces right, throat pouch is the pocket."""
    a = Art()
    for x in (-110, 70):
        a.l(f"M{x} -330 L{x} -50", 74); a.l(f"M{x} -330 L{x} -50", 34, BRN)
        a.o(f"M{x-20} -80 C{x+60} -70 {x+190} -40 {x+210} 0 L{x-70} 0 C{x-70} -40 {x-50} -70 {x-20} -80 Z", BRN, LW)
        a.l(f"M{x+30} -44 L{x+80} -14 M{x+80} -50 L{x+140} -14", 12)
    a.o("M-420 -560 L-680 -500 L-620 -430 L-690 -360 L-560 -340 L-300 -360 Z", INK, LW)
    a.o(join([E(-60, -560, 440, 300), tube([(180, -640, 200), (260, -860, 120), (190, -1090, 90), (180, -1290, 110)])]), "W", LW)
    a.o("M160 -700 C-20 -820 -330 -760 -500 -520 C-420 -400 -200 -330 20 -390 C160 -430 230 -580 160 -700 Z", "W", LW)
    a.f(P("M-500 -520 C-420 -400 -200 -330 20 -390 C60 -400 90 -420 115 -450 C-60 -430 -260 -490 -360 -600 Z"), INK)
    a.l("M90 -640 C40 -560 -60 -520 -160 -540 M30 -720 C-20 -660 -110 -620 -220 -630", 17)
    a.o("M110 -1370 C40 -1440 -40 -1430 -80 -1380 C-20 -1380 40 -1330 84 -1290 Z", "W", LW)
    # fish going down
    f = Art(); f.o("M-60 -10 C-120 -150 -90 -240 -10 -330 L-90 -440 L0 -410 L90 -440 L30 -330 C110 -240 110 -130 70 -10 Z", GRY, LW)
    f.l("M-40 -190 C-10 -170 20 -170 50 -190 M-46 -110 C-10 -90 24 -90 60 -110", 13)
    a.add(f, 640, -1140, 14, 1); a.add(f, 450, -1120, -8, .8)
    # pouch, then top bill
    po = P("M200 -1200 L980 -1120 C900 -900 760 -740 560 -720 C380 -710 260 -860 230 -1040 Z")
    a.o(po, BLU, LW)
    a.l("M218 -1110 L940 -1040", 13)
    dash(a, [(262, -1155), (915, -1085)])
    dash(a, [(262, -1040), (330, -880), (430, -790), (560, -762), (700, -812), (800, -900), (880, -1000)])
    a.o("M190 -1330 C420 -1330 760 -1420 1010 -1560 C1060 -1560 1070 -1500 1030 -1460 C800 -1310 480 -1230 210 -1210 Z", BRN, LW)
    a.f(C(186, -1316, 56), "W"); a.l(C(186, -1316, 56), 14); a.f(C(200, -1310, 28), INK); a.f(C(208, -1322, 10), "W")
    return a

def gopher():
    a = Art()
    a.o(tube([(200, -130, 60), (400, -60, 44), (560, -80, 28)]), GRY, LW)
    a.o(half("M-10 -780 C220 -780 340 -600 360 -380 C380 -140 260 -40 -10 -40 Z"), BRN, LW)
    a.f(half("M-10 -640 C130 -630 210 -500 215 -340 C215 -160 120 -60 -10 -60 Z"), "W")
    for s in two(R(60, -110, 340, 0, 55)): a.o(s, GRY, LW)
    for x in (-210, 210): claws(a, x, -50, 4, 50, 32)
    h = Art()
    for p in two(E(190, -270, 60, 56)): h.o(p, BRN, LW)
    h.o(half("M-10 -290 C200 -295 300 -180 340 -20 C390 190 220 290 -10 290 Z"), BRN, LW)
    h.f(half("M-10 10 C80 0 130 40 124 100 C110 150 60 164 -10 164 Z"), "W")
    h.f(E(0, 14, 56, 40), GRY); h.l(E(0, 14, 56, 40), 16)
    for s in (-1, 1):
        for x, y, u, v in ((90, 60, 150, 40), (92, 92, 150, 100)): h.l(f"M{s*x} {y} L{s*u} {v}", 11)
    h.o(R(-66, 128, 0, 268, 18), "W", 18); h.o(R(0, 128, 66, 268, 18), "W", 18)
    eyes(h, 120, -130, 34)
    # cheek pockets, packed with roots
    for s in (-1, 1):
        k = Art()
        for x, r in ((-70, -16), (66, 14), (0, 0)):
            c = Art()
            for d in ("M0 -190 C-60 -240 -70 -290 -50 -330 C-14 -300 0 -260 0 -190 Z", "M0 -190 C60 -240 70 -290 50 -330 C14 -300 0 -260 0 -190 Z"): c.o(d, "W", 18)
            c.o("M-50 -180 C-50 -215 50 -215 50 -180 L34 40 L-34 40 Z", GRY, 20); c.l("M-30 -130 L6 -126 M30 -80 L-2 -76", 12); k.add(c, x, 30, r, .72)
        k.add(pocket(270, 270)); h.add(k, s * 345, 60, s * 9)
    for s in two(tube([(280, -600, 80), (350, -430, 72), (190, -340, 62)])): a.o(s, BRN, LW)
    for x in (-160, 160):
        claws(a, x, -330, 4, 34, 62)
    return a.add(h, 0, -880, 0, 1.15)


# name, scale, x, feet y
ALL = dict(kangaroo=kangaroo, koala=koala, wombat=wombat, opossum=opossum, devil=devil, quokka=quokka, glider=glider, bilby=bilby, echidna=echidna, seahorse=seahorse, otter=otter, pelican=pelican, gopher=gopher)

def sheet():
    pg = Art()
    for i, f in enumerate(ALL.values()):
        g = f(); b = g.bounds(); k = min(840 / (b[2] - b[0]), 1200 / (b[3] - b[1]))
        pg.add(g, 450 + (i % 5) * 900 - (b[0] + b[2]) / 2 * k, 1300 + (i // 5) * 1350 - b[3] * k, 0, k)
    return pg

PLACE = [("glider", .57, 3740, 1050), ("seahorse", 1.1, 560, 2470), ("kangaroo", .97, 1690, 2470), ("bilby", 1.0, 2720, 2470), ("otter", .94, 3800, 2470),
         ("pelican", .74, 690, 3860), ("koala", .98, 1830, 3860), ("devil", .98, 2840, 3860), ("opossum", .98, 3790, 3860),
         ("quokka", .97, 720, 5200), ("wombat", .95, 1730, 5200), ("echidna", .92, 2790, 5200), ("gopher", .95, 3800, 5200)]

def build(tilt=0):
    pg = Art()
    for n, k, x, y in PLACE:
        g = ALL[n](); b = g.bounds()
        pg.add(g, x - (b[0] + b[2]) / 2 * k, y - (b[3] * k if n == "glider" else 0), tilt, k)
    return pg

if __name__ == "__main__":
    if "sheet" in sys.argv:
        cairosvg.svg2png(bytestring=svg(sheet(), "x").encode(), write_to="/tmp/sheet.png", output_width=2000, output_height=2400, background_color="white")
    else:
        out = os.path.join(HERE, "..", "..", "animals-with-pockets"); os.makedirs(out, exist_ok=True)
        pg = build(); print([round(v) for v in pg.bounds()])
        s = flat.svg(pg, [GRY, BRN, BLU, INK], "Animals With Pockets", W, H); open(os.path.join(out, "front.svg"), "w").write(s)
        cairosvg.svg2png(bytestring=s.encode(), write_to=os.path.join(out, "front.png"), output_width=W, output_height=H, dpi=300)
