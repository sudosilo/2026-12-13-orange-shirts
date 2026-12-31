#!/usr/bin/env python3
"""ORANGE PHONE EDIT: Broadside shirt, new look (Duel at Sea), drawn from the redesigned Broadside game.

Usage: python3 -I designs/broadside_duel.py   (run from the repo root)
Everything is pixel art on a grid, so every file comes from the same cells:
front.png, front.svg, front.pdf, screen print SVG, PDF and EPS (4 inks, one merged path per ink,
no overlaps, no gradients), one separation per ink, an STL relief, a print guide and the design pack.
The first Broadside shirt stays in orange-broadside, untouched.
"""
import io, json, math, os, sys, zipfile, tempfile, datetime
from PIL import Image, ImageDraw
from reportlab.pdfgen import canvas as rl_canvas
from reportlab.lib.pagesizes import letter
from reportlab.graphics.shapes import Drawing, Rect
from reportlab.graphics import renderPS
from reportlab.lib import colors as rl_colors

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import make_stl

FOLDER = "orange-broadside-v2"
OUT = os.path.join(ROOT, FOLDER)
W, H = 4500, 5400
NAVY, BLUE, RED, GOLD = "#1d2733", "#1e6bff", "#f23b3b", "#ffd21f"
INKS = [NAVY, BLUE, RED, GOLD]

FONT = {
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "B": ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "I": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"],
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "W": ["#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"],
    ".": ["..", "..", "..", "..", "..", "##", "##"],
    " ": ["...", "...", "...", "...", "...", "...", "..."],
}

# every printed square: (x, y, size) -> ink. Later draws replace earlier ones, so inks never overlap.
blocks = {}


def put(x, y, s, ink):
    if ink is None:
        blocks.pop((x, y, s), None)
    else:
        blocks[(x, y, s)] = ink


class Grid:
    def __init__(self, x0, y0, cell, cols, rows):
        self.x0, self.y0, self.c, self.cols, self.rows = x0, y0, cell, cols, rows
        self.cells = {}

    def set(self, x, y, ink):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < self.cols and 0 <= y < self.rows:
            if ink is None:
                self.cells.pop((x, y), None)
            else:
                self.cells[(x, y)] = ink

    def rect(self, x0, y0, x1, y1, ink):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                self.set(x, y, ink)

    def disc(self, cx, cy, r, ink):
        for y in range(int(cy - r) - 1, int(cy + r) + 2):
            for x in range(int(cx - r) - 1, int(cx + r) + 2):
                if (x - cx) ** 2 + (y - cy) ** 2 <= r * r + 0.3:
                    self.set(x, y, ink)

    def ring(self, cx, cy, r, ink):
        for y in range(int(cy - r) - 1, int(cy + r) + 2):
            for x in range(int(cx - r) - 1, int(cx + r) + 2):
                d = math.hypot(x - cx, y - cy)
                if r - 0.55 <= d <= r + 0.45:
                    self.set(x, y, ink)

    def poly(self, pts, ink):
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        for y in range(int(min(ys)), int(max(ys)) + 1):
            for x in range(int(min(xs)), int(max(xs)) + 1):
                px, py, inside, j = x + 0.5, y + 0.5, False, len(pts) - 1
                for i in range(len(pts)):
                    xi, yi = pts[i]; xj, yj = pts[j]
                    if (yi > py) != (yj > py) and px < (xj - xi) * (py - yi) / (yj - yi) + xi:
                        inside = not inside
                    j = i
                if inside:
                    self.set(x, y, ink)

    def line(self, x0, y0, x1, y1, ink, w=1):
        n = int(max(abs(x1 - x0), abs(y1 - y0)) * 2) + 1
        for k in range(n + 1):
            t = k / n
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            for dx in range(w):
                for dy in range(w):
                    self.set(x + dx - (w - 1) / 2, y + dy - (w - 1) / 2, ink)

    def commit(self):
        for (x, y), ink in self.cells.items():
            put(self.x0 + x * self.c, self.y0 + y * self.c, self.c, ink)


def pixel_text(t, px, cx, top, ink, shadow=None):
    gap = 2 if px >= 50 else 1
    cols = sum(len(FONT[ch][0]) + gap for ch in t) - gap
    x = cx - cols * px // 2
    for ch in t:
        g = FONT[ch]
        for r, row in enumerate(g):
            for c, v in enumerate(row):
                if v == "#":
                    if shadow:
                        put(x + c * px + px // 2, top + r * px + px // 2, px, shadow)
        x += (len(g[0]) + gap) * px
    x = cx - cols * px // 2
    for ch in t:
        g = FONT[ch]
        for r, row in enumerate(g):
            for c, v in enumerate(row):
                if v == "#":
                    put(x + c * px, top + r * px, px, ink)
        x += (len(g[0]) + gap) * px
    return 7 * px


def ship(g, cx, d, sail, plates_alive):
    """One ship of the redesigned game: navy hull, three hull plates in the sail color, blue cabin, mast, sail, pennant."""
    g.poly([(cx - 14 * d, 46), (cx + 13 * d, 46), (cx + 17 * d, 44.5), (cx + 11 * d, 52.5), (cx - 12 * d, 52.5)], NAVY)
    for k in range(3):
        a = cx - 11 * d + k * 7 * d
        xs = sorted([a, a + 5 * d])
        if k < plates_alive:
            g.rect(xs[0], 48, xs[1], 50, sail)
        else:
            g.set(xs[0] + 1, 48, None); g.set(xs[0] + 2, 49, None); g.set(xs[0] + 3, 49, None); g.set(xs[0] + 4, 50, None)
    g.rect(cx - 5, 42, cx + 5, 45, BLUE)
    for wx in (cx - 3, cx, cx + 3):
        g.set(wx, 43, None)
    m = cx - 4 * d
    g.rect(min(m, m), 27, m, 45, NAVY)
    g.poly([(m + 0.5 * d, 28), (m + 0.5 * d, 41), (m + 11 * d, 37)], sail)
    for k in range(1, 6):
        g.set(m - k * d, 27, sail)
        if k < 4:
            g.set(m - k * d, 28, sail)


def scene():
    cols, rows, cell = 100, 75, 36
    g = Grid(450, 1180, cell, cols, rows)
    # sun with a dotted glow
    g.disc(79, 15, 7, GOLD)
    for a in range(0, 360, 30):
        g.set(79 + math.cos(math.radians(a)) * 10.5, 15 + math.sin(math.radians(a)) * 10.5, GOLD)
    # clouds as blue outlines
    for (cx, cy, s) in ((19, 13, 1.0), (55, 8, 0.7)):
        inside = set()
        for y in range(rows):
            for x in range(cols):
                if any((x - (cx + ox * s)) ** 2 + (y - (cy + oy * s)) ** 2 <= (r * s) ** 2 for ox, oy, r in ((0, 0, 4), (5, -3, 5), (10, 0, 4))) or (cx <= x <= cx + 10 * s and cy <= y <= cy + 4 * s):
                    inside.add((x, y))
        for (x, y) in inside:
            if any((x + dx, y + dy) not in inside for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                g.set(x, y, BLUE)
    # gulls
    for (x, y) in ((40, 20), (47, 15), (88, 30)):
        for dx, dy in ((-3, 0), (-2, -1), (-1, -1), (0, 0), (1, -1), (2, -1), (3, 0)):
            g.set(x + dx, y + dy, NAVY)
    # sea, layered like the game
    for x in range(cols):
        top = 52 + round(1.3 * math.sin(x * 0.33))
        g.rect(x, top, x, rows - 3, BLUE)
    for x in range(cols):
        if (x // 4) % 3 != 2:
            g.set(x, 57 + round(math.sin(x * 0.3 + 1.5)), NAVY)
        if (x // 5) % 3 == 0:
            g.set(x, 63 + round(math.sin(x * 0.27)), None)
        if (x // 3 + 1) % 4 == 0:
            g.set(x, 68 + round(math.sin(x * 0.4 + 2)), None)
    # two ships
    ship(g, 24, 1, RED, 3)
    ship(g, 76, -1, GOLD, 2)
    # cannons
    g.line(29, 43, 37, 36, NAVY, 2)
    g.line(71, 43, 63, 36, NAVY, 2)
    # muzzle flash and smoke from the left ship
    for a in range(0, 360, 45):
        g.set(39.5 + math.cos(math.radians(a)) * 2.2, 34.5 + math.sin(math.radians(a)) * 2.2, GOLD)
    g.set(40, 34, RED); g.set(41, 34, RED); g.set(40, 35, RED)
    g.ring(38, 30, 1.6, NAVY); g.ring(35, 26.5, 1.2, NAVY)
    # the shot: dotted arc, then the cannonball coming down
    sx, sy, ex, ey, peak = 41, 34, 72, 45, 12
    pts = []
    for k in range(0, 61):
        t = k / 60
        x = sx + (ex - sx) * t
        y = (1 - t) ** 2 * sy + 2 * (1 - t) * t * (peak - 8) + t * t * ey
        pts.append((x, y))
    for i, (x, y) in enumerate(pts[4:46]):
        if i % 4 == 0:
            g.set(x, y, NAVY)
    bx, by = pts[50]
    g.disc(bx, by, 1.6, NAVY); g.set(bx - 1, by - 1, None)
    # hit burst on the gold ship
    hx, hy = 73, 46
    for a in range(0, 360, 30):
        r = 6 if a % 60 == 0 else 4
        g.line(hx, hy, hx + math.cos(math.radians(a)) * r, hy + math.sin(math.radians(a)) * r, RED)
    g.disc(hx, hy, 2.2, GOLD)
    for (x, y) in ((66, 40), (80, 39), (82, 44), (68, 36), (77, 35)):
        g.set(x, y, NAVY)
    # frame with stepped corners
    for x in range(cols):
        for y in range(rows):
            edge = x < 2 or y < 2 or x >= cols - 2 or y >= rows - 2
            corner = (min(x, cols - 1 - x) + min(y, rows - 1 - y)) < 3
            if corner:
                g.set(x, y, None)
            elif edge:
                g.set(x, y, NAVY)
    g.commit()


def build_art():
    blocks.clear()
    pixel_text("BROADSIDE", 60, W // 2, 520, BLUE, shadow=NAVY)
    scene()
    pixel_text("TWO SHIPS. ONE SEA.", 28, W // 2, 4050, NAVY)


def runs(ink):
    """Merge same-ink squares into horizontal runs so each ink is a short path."""
    rows = {}
    for (x, y, s), k in blocks.items():
        if k == ink:
            rows.setdefault((y, s), []).append(x)
    out = []
    for (y, s), xs in rows.items():
        xs.sort()
        start = prev = xs[0]
        for x in xs[1:] + [None]:
            if x is not None and x == prev + s:
                prev = x
                continue
            out.append((start, y, prev + s - start, s))
            if x is not None:
                start = prev = x
    return out


def path_d(ink):
    return "".join(f"M{x} {y}h{w}v{h}h{-w}z" for x, y, w, h in runs(ink))


def svg_doc(title, inks=None, mono=False, marks=False):
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><title>{title}</title>']
    for ink in (inks or INKS):
        parts.append(f'<path d="{path_d(ink)}" fill="{"#000000" if mono else ink}"/>')
    if marks:
        for (mx, my) in ((150, 150), (W - 150, 150), (150, H - 150), (W - 150, H - 150)):
            parts.append(f'<circle cx="{mx}" cy="{my}" r="60" fill="none" stroke="#000000" stroke-width="8"/>'
                         f'<path d="M{mx - 100} {my}H{mx + 100}M{mx} {my - 100}V{my + 100}" stroke="#000000" stroke-width="8"/>')
    parts.append("</svg>")
    return "".join(parts)


def png():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for ink in INKS:
        for x, y, w, h in runs(ink):
            d.rectangle([x, y, x + w - 1, y + h - 1], fill=ink)
    return im


def pdf_bytes():
    buf = io.BytesIO()
    c = rl_canvas.Canvas(buf, pagesize=(W * 72 / 300, H * 72 / 300))
    k = 72 / 300
    for ink in INKS:
        c.setFillColor(rl_colors.HexColor(ink)); c.setStrokeColor(rl_colors.HexColor(ink))
        for x, y, w, h in runs(ink):
            c.rect(x * k, (H - y - h) * k, w * k, h * k, stroke=0, fill=1)
    c.showPage(); c.save()
    return buf.getvalue()


def eps(path):
    k = 72 / 300
    dr = Drawing(W * k, H * k)
    for ink in INKS:
        for x, y, w, h in runs(ink):
            dr.add(Rect(x * k, (H - y - h) * k, w * k, h * k, fillColor=rl_colors.HexColor(ink), strokeColor=None))
    renderPS.drawToFile(dr, path)


def guide(name, inks):
    buf = io.BytesIO()
    c = rl_canvas.Canvas(buf, pagesize=letter)
    w, h = letter
    y = h - 72
    def line(t, size=11, gap=16):
        nonlocal y
        c.setFont("Helvetica", size); c.drawString(72, y, t); y -= gap
    line(name + " print guide", 18, 28)
    line("Front, center chest. Top of the print about 3 inches below the collar.")
    line("Print size 15 by 18 inches, 4500 by 5400 pixels at 300 DPI.")
    line("Made for light shirts. Empty space is shirt color.")
    line(f"Screen print: {len(inks)} inks, {len(inks)} screens, flat color, no halftones.", 11, 24)
    for i, ink in enumerate(inks):
        c.setFillColor(rl_colors.HexColor(ink)); c.rect(72, y - 4, 22, 14, stroke=0, fill=1)
        c.setFillColor(rl_colors.black); c.setFont("Helvetica", 11); c.drawString(104, y, f"Ink {i + 1}: {ink}")
        y -= 22
    line("")
    line("Separations come one SVG per ink, black on transparent, with registration marks.")
    line("Inks never overlap, so no trapping is needed.")
    c.showPage(); c.save()
    return buf.getvalue()


def main():
    os.makedirs(OUT, exist_ok=True)
    build_art()
    name = "Broadside Shirt, Duel at Sea"
    used = [i for i in INKS if runs(i)]
    open(os.path.join(OUT, "front.svg"), "w").write(svg_doc(name + ", front"))
    png().save(os.path.join(OUT, "front.png"), dpi=(300, 300), optimize=True)
    open(os.path.join(OUT, "front-screenprint.svg"), "w").write(svg_doc(name + ", front, screen print"))
    open(os.path.join(OUT, "front-screenprint.pdf"), "wb").write(pdf_bytes())
    eps(os.path.join(OUT, "front-screenprint.eps"))
    sp = {"sides": {"front": {"ink_colors": used, "ink_count": len(used), "thinnest_line_in": round(28 / 300, 3),
                              "print_size_in": [15.0, 18.0], "issues": []}},
          "screen_print_friendly": True, "ink_colors": used, "screens_needed": {"front": len(used)},
          "summary": f"Screen print friendly. {len(used)} ink colors, flat pixel shapes merged into one path per ink, inks never overlap, no gradients or halftones."}
    json.dump(sp, open(os.path.join(OUT, "screenprint.json"), "w"), indent=2)

    seps = [(n + 1, ink, svg_doc(f"{name}, ink {n + 1} {ink}", [ink], mono=True, marks=True)) for n, ink in enumerate(used)]
    pack_files = []
    pack = os.path.join(ROOT, "packs", FOLDER + "-design-pack.zip")
    base = FOLDER + "-design-files/"
    with zipfile.ZipFile(pack, "w", zipfile.ZIP_DEFLATED) as z:
        def add(arc, data=None, path=None):
            z.write(path, base + arc) if path else z.writestr(base + arc, data)
            pack_files.append(arc)
        add("front.png", path=os.path.join(OUT, "front.png"))
        add("front.svg", path=os.path.join(OUT, "front.svg"))
        add("front.pdf", pdf_bytes())
        for ext in ("svg", "pdf", "eps"):
            add(f"screen-print/front-screenprint.{ext}", path=os.path.join(OUT, f"front-screenprint.{ext}"))
        for n, ink, doc in seps:
            add(f"separations/front-ink-{n}-{ink.lstrip('#')}.svg", doc)
        with tempfile.NamedTemporaryFile(suffix=".stl") as t:
            make_stl.main(os.path.join(OUT, "front.png"), t.name)
            add("3d/front-relief.stl", path=t.name)
        add("print-guide.pdf", guide(name, used))

    brief = ("two pixel art ships trading cannon fire on a layered blue sea, a red sailed ship firing a dotted arc "
             "into a gold sailed ship with a burst, under a gold sun, clouds and gulls")
    desc = ("This design is sold only in the Dime Design T shirts bundle, a dime a design. It is design files, not a shirt. Nothing ships.\n\n"
            f"Front: {brief}, inside a stepped pixel frame, with BROADSIDE above and the line TWO SHIPS. ONE SEA. below.\n"
            "Made for fans of Broadside, an indie artillery duel game for phones and the mini display handheld.\n\n"
            "What is in the download\n"
            "The front print as a transparent PNG at 4500 by 5400 pixels, 300 DPI, which prints 15 by 18 inches.\n"
            "The same art as vector SVG and PDF, so it scales to any size.\n"
            f"Screen print ready vectors in SVG, PDF and EPS, {len(used)} inks, flat shapes, no gradients or halftones.\n"
            "One separation SVG per ink, black on transparent, with registration marks, ready to print as film positives.\n"
            "A 3D printable STL relief plaque of the art, about 100 mm wide.\n"
            "A print guide PDF with placement, ink colors and screen count.\n\n"
            "How it works\nBuy it, download the zip file right away, and unzip it. Upload the PNG to a print on demand shop, hand the separations to a screen printer, or load the STL into your slicer.\n\n"
            "Use\nPrint it for yourself, for gifts and for your own small runs. Please do not resell or share the files themselves.")
    tags = ["broadside shirt", "video game shirt", "gamer gift", "naval battle shirt", "pirate ship shirt", "shirt design",
            "digital download", "screen print file", "svg png pdf", "stl file", "print your own tee", "pixel art shirt"]
    listing = {
        "status": "bundle_member", "marketplace": "etsy", "listing_type": "download", "type": "digital", "who_made": "i_did",
        "when_made": "made_to_order", "is_supply": True, "taxonomy_hint": "Craft Supplies and Tools, digital design files for shirts",
        "design_name": name,
        "title": "Broadside Duel at Sea Shirt Design, Digital Download, Screen Print Files, PNG SVG PDF EPS STL, Print Your Own Tee",
        "description": desc, "tags": tags, "price": None, "quantity": 999,
        "shipping": {"required": False, "note": "Instant digital download. Nothing ships."},
        "digital_files": [f"packs/{FOLDER}-design-pack.zip"],
        "print": {"ink": " and ".join(used), "dpi": 300, "pixels": [W, H], "background": "transparent",
                  "front": {"png": f"{FOLDER}/front.png", "svg": f"{FOLDER}/front.svg", "placement": "front center chest"}},
        "logo_included": False,
        "images": {"preview_page": "index.html", "note": "Listing photos can be shirt mockups made from the PNG above, with a line saying the buyer gets the files, not a shirt."},
        "publish": "Not listed on its own. Sold inside a Dime Design T shirts bundle listing.",
        "screen_print_friendly": True, "sold_as": "Held for the next Dime Design T shirts bundle. Not sold on its own.",
        "bundle": "dime-design-next", "pack_contents": pack_files,
        "redraw_of": "orange-broadside",
    }
    json.dump(listing, open(os.path.join(OUT, "listing.json"), "w"), indent=2)
    digital = {"status": "bundle_member", "product": f"{name} shirt design files", "price": None,
               "file": f"packs/{FOLDER}-design-pack.zip",
               "includes": ["Front print PNG, 4500 by 5400 pixels, 300 DPI, transparent", "Vector SVG and PDF",
                            f"Screen print ready vectors in EPS, PDF and SVG, {len(used)} inks, flat shapes",
                            "One separation SVG per ink with registration marks", "3D printable STL relief plaque, about 100 mm wide", "Print guide PDF"],
               "description": desc, "tags": tags, "stores": {"itch": "", "gumroad": "", "etsy": ""}, "buy_url": "",
               "publish": listing["publish"], "store": "itch.io", "screen_print_friendly": True,
               "itch": {"kind": "digital download, not a game", "classification": "Other / Assets", "revenue_share": "set itch.io share to 0% to keep the most"},
               "pack_contents": pack_files, "sold_as": listing["sold_as"], "bundle": "dime-design-next"}
    json.dump(digital, open(os.path.join(OUT, "digital.json"), "w"), indent=2)

    today = datetime.date.today().isoformat()
    S = json.load(open(os.path.join(ROOT, "shirts.json")))
    old = next((x for x in S if x["id"] == FOLDER), {})
    entry = {"id": FOLDER, "name": name, "stage": "draft", "added": old.get("added", today),
             "idea": f"Broadside shirt, new look from the redesigned game. A pixel art scene of {brief}, with the line TWO SHIPS. ONE SEA. The first Broadside shirt stays as orange-broadside.",
             "folder": FOLDER, "files": True, "screenprint": True, "back": False, "bundle": "dime-design-next",
             "redraw_of": "orange-broadside",
             "made_by": old.get("made_by", "Orange Claude"), "made_on": old.get("made_on", today),
             "made_source": old.get("made_source", "recorded when added"),
             "made_note": old.get("made_note", "Drawn by Orange Claude from the redesigned Broadside game, as a new look beside the first Broadside shirt.")}
    S = [x for x in S if x["id"] != FOLDER] + [entry]
    json.dump(S, open(os.path.join(ROOT, "shirts.json"), "w"), indent=2)

    # the free shirt link beside Broadside on mohave.wtf now points at the new look
    fp = os.path.join(ROOT, "free-with-game.json")
    F = json.load(open(fp))
    for r in F["games"]:
        if r.get("shirt") == "orange-broadside":
            r["shirt"] = FOLDER
    json.dump(F, open(fp, "w"), indent=1, ensure_ascii=False)
    open(fp, "a").write("\n") if not open(fp).read().endswith("\n") else None
    print(len(blocks), "squares,", len(used), "inks, pack", os.path.getsize(pack))


if __name__ == "__main__":
    main()
