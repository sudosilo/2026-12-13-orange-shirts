#!/usr/bin/env python3
"""Build a sellable design-file pack for one shirt folder.

Usage: python3 tools/make_pack.py embedded-developer
Output: packs/<id>-design-pack.zip
"""
import json, os, sys, zipfile, io, re, tempfile
import cairosvg
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_stl
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.utils import simpleSplit

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def guide_pdf(name, listing, sides, sp=None):
    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=letter)
    w, h = letter
    y = h - 72
    def line(text, size=11, gap=16, bold=False):
        nonlocal y
        c.setFont("Helvetica-Bold" if bold else "Helvetica", size)
        for part in simpleSplit(text, "Helvetica-Bold" if bold else "Helvetica", size, w - 144):
            if y < 72:
                c.showPage(); y = h - 72
                c.setFont("Helvetica-Bold" if bold else "Helvetica", size)
            c.drawString(72, y, part); y -= gap
    line(name + " shirt design files", 18, 26, True)
    line("This pack is the design only. Send these files to any print on demand shop or local screen printer and order the shirt yourself.")
    y -= 8
    line("What is inside", 13, 20, True)
    for s in sides:
        line(f"{s}.png is the print file at 4500 by 5400 pixels, 300 DPI, which prints 15 by 18 inches, transparent background. Most print on demand shops take this file as is.")
        line(f"{s}.svg is the vector version. It scales to any size for screen printing, vinyl or embroidery digitizing.")
        line(f"{s}.pdf is the same vector art as a PDF for shops that ask for PDF.")
        line(f"{s}-relief.stl in the 3d folder is a 3D printable relief plaque of the {s} art, about 100 mm wide, with the design raised 1.6 mm on a 2 mm base. Print it as a sign, a coaster or a stamp blank.")
    y -= 8
    line("How to use it", 13, 20, True)
    p = listing.get("print", {})
    spots = [f"the {sd} file at " + p.get(sd, {}).get("placement", "front center chest" if sd == "front" else "back upper center") for sd in sides]
    line("Upload the PNG file" + ("s" if len(sides) > 1 else "") + " to your print shop. Place " + " and ".join(spots) + ".")
    inks = sp.get("ink_colors", []) if sp else [p.get("ink", "dark")]
    line(("The ink colors are " if len(inks) > 1 else "The ink color is ") + ", ".join(inks) + ". It is made for " + p.get("shirts", "light shirt colors such as white, ash, sport grey, light blue and natural") + ".")
    if sp:
        y -= 8
        line("Screen printing", 13, 20, True)
        line(("Screen print friendly. " if sp.get("screen_print_friendly") else "Not screen print ready yet. ") +
             f"Ink colors: {', '.join(sp.get('ink_colors', []))}. Screens needed: " +
             ", ".join(f"{k} {v}" for k, v in sp.get("screens_needed", {}).items()) + ".")
        line("The separations folder has one SVG per ink, in black on a transparent background, ready to print as film positives. Each file has the same three registration marks so the screens line up. The file name tells you which ink it is.")
        line("The screen-print folder has vector files where every line is outlined into a solid shape and all shapes are merged into one path per ink color, with overlapping inks knocked out so each screen prints only where its color shows. No gradients, no halftones, no transparency. Give the EPS, PDF or SVG to the printer.")
        for k, v in sp.get("sides", {}).items():
            line(f"{k}: print area {v['print_size_in'][0]} by {v['print_size_in'][1]} in." if not v["thinnest_line_in"] else f"{k}: print area {v['print_size_in'][0]} by {v['print_size_in'][1]} in, thinnest line {v['thinnest_line_in']} in.")
    y -= 8
    line("Use", 13, 20, True)
    line("You may print this design on shirts for yourself, for gifts, and for your own small runs. Reselling or sharing the design files themselves is not allowed.")
    c.save()
    return buf.getvalue()


# ORANGE PHONE EDIT: packs now add 300 DPI PNGs, one SVG per ink and a 3D printable STL
def png300(path):
    buf = io.BytesIO()
    Image.open(path).save(buf, "PNG", dpi=(300, 300), optimize=True)
    return buf.getvalue()


def separations(svg_path):
    s = open(svg_path).read()
    head = re.search(r"<svg[^>]*>", s).group(0)
    w = float(re.search(r'width="([\d.]+)"', head).group(1))
    h = float(re.search(r'height="([\d.]+)"', head).group(1))
    marks = ""
    for cx, cy in ((w / 2, 60), (60, h / 2), (w - 60, h / 2)):
        marks += (f'<circle cx="{cx:g}" cy="{cy:g}" r="28" fill="none" stroke="#000" stroke-width="6"/>'
                  f'<path d="M{cx - 48:g} {cy:g}H{cx + 48:g}M{cx:g} {cy - 48:g}V{cy + 48:g}" stroke="#000" stroke-width="6"/>')
    out = []
    n = 0
    for m in re.finditer(r"<path\b[^>]*>", s):
        tag = m.group(0)
        fill = re.search(r'fill="(#[0-9a-fA-F]{3,8})"', tag)
        if not fill:
            continue
        n += 1
        ink = fill.group(1).lower()
        body = re.sub(r'fill="#[0-9a-fA-F]{3,8}"', 'fill="#000000"', tag)
        doc = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:g}" height="{h:g}" viewBox="0 0 {w:g} {h:g}">'
               f'<title>Ink {n} of the screen print set, prints in {ink}</title>{body}{marks}</svg>')
        out.append((n, ink, doc))
    return out


def main(folder):
    src = os.path.join(ROOT, folder)
    listing = json.load(open(os.path.join(src, "listing.json")))
    name = listing.get("design_name") or listing.get("title", folder).split(",")[0].replace(" T-Shirt", "")
    sides = [s for s in ("front", "back") if os.path.exists(os.path.join(src, s + ".png"))]
    os.makedirs(os.path.join(ROOT, "packs"), exist_ok=True)
    out = os.path.join(ROOT, "packs", folder + "-design-pack.zip")
    base = folder + "-design-files/"
    files = []
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        def put(arc, data=None, path=None):
            if path:
                z.write(path, base + arc)
            else:
                z.writestr(base + arc, data)
            files.append(arc)
        for s in sides:
            put(s + ".png", png300(os.path.join(src, s + ".png")))
            put(s + ".svg", path=os.path.join(src, s + ".svg"))
            put(s + ".pdf", cairosvg.svg2pdf(url=os.path.join(src, s + ".svg")))
            for ext in ("svg", "pdf", "eps"):
                f = os.path.join(src, f"{s}-screenprint.{ext}")
                if os.path.exists(f):
                    put("screen-print/" + f"{s}-screenprint.{ext}", path=f)
            spsvg = os.path.join(src, f"{s}-screenprint.svg")
            if os.path.exists(spsvg):
                for n, ink, doc in separations(spsvg):
                    put(f"separations/{s}-ink-{n}-{ink.lstrip('#')}.svg", doc)
            with tempfile.NamedTemporaryFile(suffix=".stl") as t:
                make_stl.main(os.path.join(src, s + ".png"), t.name)
                put(f"3d/{s}-relief.stl", path=t.name)
        spf = os.path.join(src, "screenprint.json")
        sp = json.load(open(spf)) if os.path.exists(spf) else None
        put("print-guide.pdf", guide_pdf(name, listing, sides, sp))
    print(out, os.path.getsize(out))
    return files


if __name__ == "__main__":
    main(sys.argv[1])
