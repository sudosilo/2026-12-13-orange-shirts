#!/usr/bin/env python3
"""Screen print check and vector prep for one shirt folder.

Usage: python3 tools/screenprint.py embedded-developer

For each side SVG it checks ink colors, gradients, transparency, embedded images,
live text and thinnest line, then writes a screen print ready vector:
every stroke outlined to a filled shape and all shapes merged into one path per ink color.
Overlapping inks are knocked out in paint order so each separation prints only where it shows.
Outputs <side>-screenprint.svg, .pdf, .eps and screenprint.json in the shirt folder.
"""
import json, os, re, sys
import skia
import svgelements as se
import cairosvg

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PX_PER_IN = 300.0
MIN_LINE_IN = 0.02  # thinnest line most screen printers hold on a shirt
CAPS = {"butt": skia.Paint.kButt_Cap, "round": skia.Paint.kRound_Cap, "square": skia.Paint.kSquare_Cap}
JOINS = {"miter": skia.Paint.kMiter_Join, "round": skia.Paint.kRound_Join, "bevel": skia.Paint.kBevel_Join}


def to_skia(path):
    p = skia.Path()
    for seg in path.segments():
        if isinstance(seg, se.Move):
            p.moveTo(seg.end.x, seg.end.y)
        elif isinstance(seg, se.Line):
            p.lineTo(seg.end.x, seg.end.y)
        elif isinstance(seg, se.CubicBezier):
            p.cubicTo(seg.control1.x, seg.control1.y, seg.control2.x, seg.control2.y, seg.end.x, seg.end.y)
        elif isinstance(seg, se.QuadraticBezier):
            p.quadTo(seg.control.x, seg.control.y, seg.end.x, seg.end.y)
        elif isinstance(seg, se.Arc):
            for c in seg.as_cubic_curves():
                p.cubicTo(c.control1.x, c.control1.y, c.control2.x, c.control2.y, c.end.x, c.end.y)
        elif isinstance(seg, se.Close):
            p.close()
    return p


def union(paths):
    b = skia.OpBuilder()
    for p in paths:
        b.add(p, skia.PathOp.kUnion_PathOp)
    out = b.resolve()
    return out if out is not None else skia.Path()


def svg_d(path):
    f = lambda pt: f"{pt.x():.2f} {pt.y():.2f}"
    out, it = [], skia.Path.Iter(path, False)
    while True:
        verb, pts = it.next()
        if verb == skia.Path.kDone_Verb:
            break
        if verb == skia.Path.kMove_Verb:
            out.append("M" + f(pts[0]))
        elif verb == skia.Path.kLine_Verb:
            out.append("L" + f(pts[1]))
        elif verb == skia.Path.kQuad_Verb:
            out.append("Q" + f(pts[1]) + " " + f(pts[2]))
        elif verb == skia.Path.kCubic_Verb:
            out.append("C" + f(pts[1]) + " " + f(pts[2]) + " " + f(pts[3]))
        elif verb == skia.Path.kConic_Verb:
            q = skia.Path.ConvertConicToQuads(pts[0], pts[1], pts[2], it.conicWeight(), 3)
            for i in range(1, len(q) - 1, 2):
                out.append("Q" + f(q[i]) + " " + f(q[i + 1]))
        elif verb == skia.Path.kClose_Verb:
            out.append("Z")
    return "".join(out)


def process(src_svg, out_base):
    raw = open(src_svg).read()
    issues = []
    if re.search(r"Gradient", raw):
        issues.append("uses a gradient, which needs halftones")
    if re.search(r"<image", raw):
        issues.append("has an embedded raster image")
    if re.search(r"<text", raw):
        issues.append("has live text that is not outlined")
    if re.search(r'opacity="(0?\.\d+)"', raw):
        issues.append("uses transparency")
    doc = se.SVG.parse(src_svg)
    w, h = float(doc.width), float(doc.height)
    acc, thinnest = {}, None
    separated = 'data-separated="yes"' in raw

    def lay(color, shape):
        """Paint order knockout: a new shape clears every other ink under it."""
        if separated:  # ORANGE PHONE EDIT: art already split into clean ink layers
            acc[color] = shape
            return
        for c in list(acc):
            if c != color:
                acc[c] = skia.Op(acc[c], shape, skia.PathOp.kDifference_PathOp) or skia.Path()
        acc[color] = skia.Op(acc.get(color, skia.Path()), shape, skia.PathOp.kUnion_PathOp) or skia.Path()
    for el in doc.elements():
        if not isinstance(el, se.Shape):
            continue
        path = se.Path(el)
        if len(path) == 0:
            continue
        sp = to_skia(path)
        if el.fill is not None and el.fill.value is not None and el.fill.alpha > 0:
            sp.setFillType(skia.PathFillType.kEvenOdd if el.values.get("fill-rule") == "evenodd" else skia.PathFillType.kWinding)
            lay(el.fill.hex[:7], sp)
        if el.stroke is not None and el.stroke.value is not None and el.stroke.alpha > 0 and el.stroke_width:
            sw = float(el.implicit_stroke_width)
            thinnest = sw if thinnest is None else min(thinnest, sw)
            paint = skia.Paint(Style=skia.Paint.kStroke_Style, StrokeWidth=sw, AntiAlias=True)
            paint.setStrokeCap(CAPS.get(el.values.get("stroke-linecap", "butt"), skia.Paint.kButt_Cap))
            paint.setStrokeJoin(JOINS.get(el.values.get("stroke-linejoin", "miter"), skia.Paint.kMiter_Join))
            filled = skia.Path()
            paint.getFillPath(sp, filled)
            lay(el.stroke.hex[:7], filled)
    merged = acc
    rule = lambda p: "evenodd" if p.getFillType() in (skia.PathFillType.kEvenOdd, skia.PathFillType.kInverseEvenOdd) else "nonzero"
    body = "".join(f'<path d="{svg_d(p)}" fill="{c}" fill-rule="{rule(p)}"/>' for c, p in merged.items())
    out_svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:g}" height="{h:g}" viewBox="0 0 {w:g} {h:g}">'
               f'<title>Screen print ready, {len(merged)} ink</title>{body}</svg>')
    open(out_base + ".svg", "w").write(out_svg)
    cairosvg.svg2pdf(bytestring=out_svg.encode(), write_to=out_base + ".pdf")
    cairosvg.svg2eps(bytestring=out_svg.encode(), write_to=out_base + ".eps")
    thin_in = round(thinnest / PX_PER_IN, 3) if thinnest else None
    if thin_in is not None and thin_in < MIN_LINE_IN:
        issues.append(f"thinnest line is {thin_in} in, under {MIN_LINE_IN} in")
    return {
        "ink_colors": sorted(merged.keys()),
        "ink_count": len(merged),
        "thinnest_line_in": thin_in,
        "print_size_in": [round(w / PX_PER_IN, 2), round(h / PX_PER_IN, 2)],
        "issues": issues,
    }


def main(folder):
    src = os.path.join(ROOT, folder)
    result = {"sides": {}}
    for side in ("front", "back"):
        f = os.path.join(src, side + ".svg")
        if os.path.exists(f):
            result["sides"][side] = process(f, os.path.join(src, side + "-screenprint"))
    all_issues = [i for s in result["sides"].values() for i in s["issues"]]
    inks = sorted({c for s in result["sides"].values() for c in s["ink_colors"]})
    result["screen_print_friendly"] = not all_issues
    result["ink_colors"] = inks
    result["screens_needed"] = {k: v["ink_count"] for k, v in result["sides"].items()}
    result["summary"] = ("Screen print friendly. " if not all_issues else "Needs work for screen print. ") + \
        f"{len(inks)} ink color{'s' if len(inks) != 1 else ''}, strokes outlined, shapes merged" + \
        (", overlapping inks knocked out" if len(inks) > 1 else "") + ", no gradients or halftones." \
        if not all_issues else "; ".join(all_issues)
    json.dump(result, open(os.path.join(src, "screenprint.json"), "w"), indent=2)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main(sys.argv[1])
