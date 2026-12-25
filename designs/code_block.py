#!/usr/bin/env python3
"""Code Block. A chat code block with code block in the header and code inside it. Front only, three inks."""
import glob, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import cairosvg
from fontTools.ttLib import TTFont
import textpath as tp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "code-block")
W, H = 4500, 5400
FILL, GRAY, INK = "#eceff3", "#7b8694", "#1d2733"
MONO = sorted(glob.glob("/usr/share/fonts/**/DejaVuSansMono.ttf", recursive=True))[0]
tp._cache["Mono"] = TTFont(MONO)


def build():
    os.makedirs(OUT, exist_ok=True)
    x, y, w, h = 300, 1500, 3900, 1900
    icon = (f'fill="none" stroke="{GRAY}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"')
    parts = [
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="210" fill="{FILL}" stroke="{GRAY}" stroke-width="24"/>',
        f'<path d="{tp.path("code block", 270, x + 250, y + 420, "Inter-Regular", "start", 0)}" fill="{GRAY}"/>',
        # copy button
        f'<rect x="{x + w - 440}" y="{y + 270}" width="190" height="190" rx="36" {icon}/>',
        f'<path d="M{x + w - 510} {y + 390} Q{x + w - 540} {y + 384} {x + w - 540} {y + 350} L{x + w - 540} {y + 206} '
        f'Q{x + w - 540} {y + 170} {x + w - 504} {y + 170} L{x + w - 366} {y + 170} Q{x + w - 332} {y + 170} {x + w - 326} {y + 200}" {icon}/>',
        f'<path d="{tp.path("code", 640, x + 250, y + 1300, "Mono", "start", 0)}" fill="{INK}"/>',
    ]
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<title>Code Block, front</title>' + "\n".join(parts) + "</svg>")
    open(os.path.join(OUT, "front.svg"), "w").write(svg)
    cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(OUT, "front.png"), output_width=W, output_height=H, dpi=300)


if __name__ == "__main__":
    build()
