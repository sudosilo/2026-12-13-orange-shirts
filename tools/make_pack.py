#!/usr/bin/env python3
"""Build a sellable design-file pack for one shirt folder.

Usage: python3 tools/make_pack.py embedded-developer
Output: packs/<id>-design-pack.zip
"""
import json, os, sys, zipfile, io
import cairosvg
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
        line(f"{s}.png is the print file at 4500 by 5400 pixels, 300 DPI, transparent background. Most print on demand shops take this file as is.")
        line(f"{s}.svg is the vector version. It scales to any size for screen printing, vinyl or embroidery digitizing.")
        line(f"{s}.pdf is the same vector art as a PDF for shops that ask for PDF.")
    y -= 8
    line("How to use it", 13, 20, True)
    p = listing.get("print", {})
    spots = [f"the {sd} file at " + p.get(sd, {}).get("placement", "front center chest" if sd == "front" else "back upper center") for sd in sides]
    line("Upload the PNG file" + ("s" if len(sides) > 1 else "") + " to your print shop. Place " + " and ".join(spots) + ".")
    inks = sp.get("ink_colors", []) if sp else [p.get("ink", "dark")]
    line(("The ink colors are " if len(inks) > 1 else "The ink color is ") + ", ".join(inks) + ". It is made for light shirt colors such as white, ash, sport grey, light blue and natural.")
    if sp:
        y -= 8
        line("Screen printing", 13, 20, True)
        line(("Screen print friendly. " if sp.get("screen_print_friendly") else "Not screen print ready yet. ") +
             f"Ink colors: {', '.join(sp.get('ink_colors', []))}. Screens needed: " +
             ", ".join(f"{k} {v}" for k, v in sp.get("screens_needed", {}).items()) + ".")
        line("The screen-print folder has vector files where every line is outlined into a solid shape and all shapes are merged into one path per ink color, with overlapping inks knocked out so each screen prints only where its color shows. No gradients, no halftones, no transparency. Give the EPS, PDF or SVG to the printer.")
        for k, v in sp.get("sides", {}).items():
            line(f"{k}: print area {v['print_size_in'][0]} by {v['print_size_in'][1]} in, thinnest line {v['thinnest_line_in']} in.")
    y -= 8
    line("Use", 13, 20, True)
    line("You may print this design on shirts for yourself, for gifts, and for your own small runs. Reselling or sharing the design files themselves is not allowed.")
    c.save()
    return buf.getvalue()


def main(folder):
    src = os.path.join(ROOT, folder)
    listing = json.load(open(os.path.join(src, "listing.json")))
    name = listing.get("title", folder).split(",")[0].replace(" T-Shirt", "")
    sides = [s for s in ("front", "back") if os.path.exists(os.path.join(src, s + ".png"))]
    os.makedirs(os.path.join(ROOT, "packs"), exist_ok=True)
    out = os.path.join(ROOT, "packs", folder + "-design-pack.zip")
    base = folder + "-design-files/"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for s in sides:
            z.write(os.path.join(src, s + ".png"), base + s + ".png")
            z.write(os.path.join(src, s + ".svg"), base + s + ".svg")
            z.writestr(base + s + ".pdf", cairosvg.svg2pdf(url=os.path.join(src, s + ".svg")))
            for ext in ("svg", "pdf", "eps"):
                f = os.path.join(src, f"{s}-screenprint.{ext}")
                if os.path.exists(f):
                    z.write(f, base + "screen-print/" + f"{s}-screenprint.{ext}")
        spf = os.path.join(src, "screenprint.json")
        sp = json.load(open(spf)) if os.path.exists(spf) else None
        z.writestr(base + "print-guide.pdf", guide_pdf(name, listing, sides, sp))
    print(out, os.path.getsize(out))


if __name__ == "__main__":
    main(sys.argv[1])
