"""Cartoon pointing hand for the Nuke series. Fingertip at the origin, pointing up, filled orange with a navy outline and a red cuff."""
from plug_nuke import INK, RED, ORANGE, LINE

HAND = ("M-62 50 C-62 -18 62 -18 62 50 L62 300 "
        "C70 262 175 262 182 318 C190 290 280 296 284 350 C296 330 360 350 352 420 "
        "L336 560 C326 650 262 700 180 700 L20 700 C-60 700 -112 660 -128 600 "
        "L-150 500 C-240 470 -270 380 -210 345 C-160 318 -110 352 -62 400 Z")
CREASES = ("M62 300 C66 340 66 360 60 392 M182 318 C186 356 182 380 172 410 M284 350 C288 380 282 410 270 438 "
           "M-62 400 C-20 430 30 432 62 392 M-30 150 C-10 160 10 160 30 150 M-30 190 C-10 200 10 200 30 190")
NAIL = "M-34 40 C-34 8 34 8 34 40 L30 96 C10 104 -10 104 -30 96 Z"
CUFF = "M-150 690 L360 690 L360 830 L-150 830 Z"


def hand(x, y, angle=0, scale=1.0, mirror=False):
    """Fingertip at x, y. angle in degrees clockwise from pointing up."""
    sx = -scale if mirror else scale
    return (f'<g transform="translate({x} {y}) rotate({angle}) scale({sx} {scale})">'
            f'<path d="{CUFF}" fill="{RED}" stroke="{INK}" stroke-width="{LINE / scale:.0f}" stroke-linejoin="round"/>'
            f'<path d="{HAND}" fill="{ORANGE}" stroke="{INK}" stroke-width="{LINE / scale:.0f}" stroke-linejoin="round"/>'
            f'<path d="{CREASES}" fill="none" stroke="{INK}" stroke-width="{24 / scale:.0f}" stroke-linecap="round"/>'
            f'<path d="{NAIL}" fill="none" stroke="{INK}" stroke-width="{20 / scale:.0f}" stroke-linejoin="round"/>'
            '</g>')
