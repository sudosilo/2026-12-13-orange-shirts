"""Turn text into outlined SVG path data so print files carry no live fonts."""
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONT_DIR = "/usr/share/fonts/opentype/inter/"
_cache = {}


def _font(name):
    if name not in _cache:
        _cache[name] = TTFont(FONT_DIR + name + ".otf")
    return _cache[name]


def width(text, size, font="Inter-Black", tracking=0):
    f = _font(font)
    upm = f["head"].unitsPerEm
    cmap, hmtx = f.getBestCmap(), f["hmtx"]
    adv = sum(hmtx[cmap[ord(c)]][0] for c in text if ord(c) in cmap)
    return adv * size / upm + tracking * size * max(len(text) - 1, 0)


def path(text, size, x, baseline, font="Inter-Black", anchor="middle", tracking=0):
    """Return SVG path d for text. anchor is start, middle or end."""
    f = _font(font)
    upm = f["head"].unitsPerEm
    gs, cmap, hmtx = f.getGlyphSet(), f.getBestCmap(), f["hmtx"]
    s = size / upm
    w = width(text, size, font, tracking)
    cx = x - (w / 2 if anchor == "middle" else w if anchor == "end" else 0)
    pen = SVGPathPen(gs)
    for c in text:
        g = cmap.get(ord(c))
        if g is None:
            continue
        gs[g].draw(TransformPen(pen, (s, 0, 0, -s, cx, baseline)))
        cx += hmtx[g][0] * s + tracking * size
    return pen.getCommands()
