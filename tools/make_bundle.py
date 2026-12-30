#!/usr/bin/env python3
"""ORANGE PHONE EDIT: build the Dime Design T shirts bundle, 80 design packs sold as one $8 download.

Splits the packs into parts that stay under Etsy's 20 MB per digital file limit (5 files max),
writes a contents PDF, listing photos, and the bundle listing.json at the repo root.
Usage: python3 tools/make_bundle.py [volume]
ORANGE PHONE EDIT: takes a volume number. A volume holds the shirts whose bundle is dime-design-vol<N>,
in shirts.json order. Volume 1 writes listing.json at the repo root, later volumes write listing-vol<N>.json.
"""
import json, os, sys, zipfile, io
from PIL import Image, ImageDraw, ImageFont
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BRAND = "Dime Design T shirts"
VOL = int(sys.argv[1]) if len(sys.argv) > 1 else 1
COUNT = 80
LIMIT = 19_500_000
PRICE = 8.0
VOL_BLURB = {
    1: "The designs run from mushroom clouds set off by everyday buttons to food warning labels, puns, pixel art and fake corporate slogans.",
    2: "Most of the designs are chunky pixel art shirts for a run of indie browser video games, each with the game's title and a gag line, set as badges, posters, game cartridges, retro screens, road signs and ticket stubs. The rest are a foil wrapped baked potato, a caution meal warning label and Coffee's For Coders.",
}
VOL_BLURB[3] = ("Half of the designs are chunky pixel art shirts for indie browser video games, each with the game's title and a gag line. "
                "The other half are new pixel art gag shirts about coding, field tech work, desert life, naps, food and gaming habits.")
VOL_TAG = {1: "mushroom cloud", 2: "video game shirt", 3: "pixel art shirt"}


def font(size):
    for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf"):
        if os.path.exists(f):
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def grid(items, path, title, cols, size=2000):
    im = Image.new("RGB", (size, size), "#f7f8fa")
    d = ImageDraw.Draw(im)
    top = 0
    if title:
        top = 230
        d.rectangle([0, 0, size, top], fill="#ffffff")
        d.rectangle([0, top - 12, size, top], fill="#2f6fdf")
        d.text((size // 2, 80), title[0], fill="#1d2733", font=font(92), anchor="mm")
        d.text((size // 2, 170), title[1], fill="#2f6fdf", font=font(58), anchor="mm")
    rows = (len(items) + cols - 1) // cols
    cw, ch = size / cols, (size - top) / rows
    for k, (folder, name) in enumerate(items):
        art = Image.open(os.path.join(ROOT, folder, "front.png")).convert("RGBA")
        box = art.getbbox() or (0, 0, art.width, art.height)
        art = art.crop(box)
        art.thumbnail((int(cw * 0.86), int(ch * 0.86)), Image.LANCZOS)
        x = int((k % cols) * cw + (cw - art.width) / 2)
        y = int(top + (k // cols) * ch + (ch - art.height) / 2)
        tile = Image.new("RGBA", (int(cw) - 8, int(ch) - 8), "#ffffff")
        im.paste(tile, (int((k % cols) * cw) + 4, int(top + (k // cols) * ch) + 4))
        im.paste(art, (x, y), art)
    im.save(path, "JPEG", quality=88)


def contents_pdf(items, parts):
    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=letter)
    w, h = letter
    y = h - 72
    def line(t, size=11, gap=15, bold=False):
        nonlocal y
        if y < 72:
            c.showPage(); y = h - 72
        c.setFont("Helvetica-Bold" if bold else "Helvetica", size); c.drawString(72, y, t); y -= gap
    line(f"{BRAND}, volume {VOL}", 18, 26, True)
    line(f"{len(items)} shirt designs for ${PRICE:.0f}, a dime a design. This is design files, not shirts.")
    line("Each design is its own zip inside the part files. Every design zip has a 300 DPI transparent PNG,")
    line("vector SVG and PDF, screen print vectors in SVG, PDF and EPS, one separation SVG per ink with")
    line("registration marks, a 3D printable STL relief plaque and a print guide PDF.")
    y -= 10
    line("Use", 13, 20, True)
    line("Print them for yourself, for gifts and for your own small runs. Do not resell or share the files.")
    y -= 10
    for p, members in parts:
        line(p, 13, 20, True)
        for folder, name in members:
            line(f"{name}   ({folder}-design-pack.zip)", 10, 13)
        y -= 6
    c.save()
    return buf.getvalue()


def main():
    S = json.load(open(os.path.join(ROOT, "shirts.json")))
    art = [s for s in S if s.get("folder") and os.path.exists(os.path.join(ROOT, s["folder"], "front.png"))]
    items = [(s["folder"], s["name"]) for s in art if s.get("bundle") == f"dime-design-vol{VOL}"][:COUNT]
    later = [s["id"] for s in art if s.get("bundle") == "dime-design-next"]
    pre = "" if VOL == 1 else f"vol{VOL}-"
    out = os.path.join(ROOT, "bundles")
    os.makedirs(out, exist_ok=True)
    parts, cur, size = [], [], 0
    for folder, name in items:
        n = os.path.getsize(os.path.join(ROOT, "packs", folder + "-design-pack.zip"))
        if cur and size + n > LIMIT - 400_000:
            parts.append(cur); cur, size = [], 0
        cur.append((folder, name)); size += n
    parts.append(cur)
    if len(parts) > 5:
        raise SystemExit("more than 5 parts, Etsy takes 5 files")
    named = [(f"dime-design-vol{VOL}-part{k + 1}-of-{len(parts)}.zip", p) for k, p in enumerate(parts)]
    pdf = contents_pdf(items, named)
    files = []
    for k, (fname, members) in enumerate(named):
        path = os.path.join(out, fname)
        with zipfile.ZipFile(path, "w", zipfile.ZIP_STORED) as z:
            if k == 0:
                z.writestr("dime-design-contents.pdf", pdf)
            for folder, _ in members:
                z.write(os.path.join(ROOT, "packs", folder + "-design-pack.zip"), folder + "-design-pack.zip")
        sz = os.path.getsize(path)
        assert sz < 20_000_000, (fname, sz)
        files.append({"file": "bundles/" + fname, "bytes": sz, "designs": [f for f, _ in members]})
    photos = []
    grid(items[:16], os.path.join(out, pre + "photo-1-cover.jpg"), (BRAND if VOL == 1 else f"{BRAND}, volume {VOL}", f"{len(items)} designs for ${PRICE:.0f}, a dime a design"), 4)
    photos.append("bundles/" + pre + "photo-1-cover.jpg")
    for k in range(0, len(items), 40):
        p = pre + f"photo-{2 + k // 40}-designs-{k + 1}-to-{min(k + 40, len(items))}.jpg"
        grid(items[k:k + 40], os.path.join(out, p), None, 6 if len(items[k:k + 40]) > 36 else 6)
        photos.append("bundles/" + p)
    L = {
        "status": "draft",
        "marketplace": "etsy",
        "brand": BRAND,
        "volume": VOL,
        "listing_type": "download",
        "type": "digital",
        "who_made": "i_did",
        "when_made": "made_to_order",
        "is_supply": True,
        "title": f"{BRAND}{'' if VOL == 1 else f' Vol {VOL}'}, {len(items)} Shirt Design Bundle, Digital Download, Screen Print PNG SVG PDF EPS STL Files, Print Your Own Tees",
        "description": (
            f"{len(items)} shirt designs for ${PRICE:.0f}. That is a dime a design. This is a digital download of design files, not shirts. Nothing ships.\n\n"
            "Every design comes as its own zip with:\n"
            "A transparent PNG at 4500 by 5400 pixels, 300 DPI, which prints 15 by 18 inches.\n"
            "The art as vector SVG and PDF, so it scales to any size.\n"
            "Screen print ready vectors in SVG, PDF and EPS, every line outlined, no gradients or halftones.\n"
            "One separation SVG per ink, black on transparent, with registration marks, ready for film positives.\n"
            "A 3D printable STL relief plaque of the art, about 100 mm wide.\n"
            "A print guide PDF with placement, ink colors and screen count.\n\n" +
            (VOL_BLURB.get(VOL, VOL_BLURB[1]) + " A contents PDF in part 1 names every design.\n\n") +
            f"How it works\nBuy it and download the {len(named)} zip files right away. Unzip them, then upload a PNG to a print on demand shop, hand the separations to a screen printer, or load an STL into your slicer.\n\n"
            "Use\nPrint them for yourself, for gifts and for your own small runs. Please do not resell or share the files themselves."),
        "tags": ["shirt design", "shirt svg bundle", "design bundle", "digital download", "screen print file", "svg png pdf", "stl file", "print your own tee", "funny shirt svg", "tshirt bundle", "print on demand", "craft supply", VOL_TAG.get(VOL, "mushroom cloud")],
        "price": {"amount": PRICE, "currency": "USD"},
        "quantity": 999,
        "shipping": {"required": False, "note": "Instant digital download. Nothing ships."},
        "digital_files": files,
        "photos": photos,
        "designs": [f for f, _ in items],
        "next_volume": later,
        "logo_included": False,
        "publish": "Do not publish without the owner's yes. Create as an Etsy draft listing only.",
        "stores": {"etsy": ""},
    }
    assert len(L["title"]) <= 140 and all(len(t) <= 20 for t in L["tags"]) and len(L["tags"]) <= 13
    json.dump(L, open(os.path.join(ROOT, "listing.json" if VOL == 1 else f"listing-vol{VOL}.json"), "w"), indent=2)
    print(json.dumps({"parts": [(f["file"], f["bytes"]) for f in files], "photos": photos, "later": later}, indent=1))


if __name__ == "__main__":
    main()
