#!/usr/bin/env python3
"""ORANGE PHONE EDIT: turn a shirt print PNG into a flat 3D printable relief plaque (STL).

The design is raised on a solid base plate, read straight from the PNG's transparency.
Usage: python3 tools/make_stl.py plug-nuke/front.png out.stl [width_mm]
"""
import sys, struct
import numpy as np
from PIL import Image

BASE = 2.0      # base plate thickness, mm
RELIEF = 1.6    # how far the design stands up, mm
CELL = 1.0      # grid size, mm


def heights(png, width_mm):
    im = Image.open(png).convert("RGBA")
    a = np.array(im)[:, :, 3]
    ys, xs = np.nonzero(a > 40)
    if len(xs) == 0:
        raise SystemExit("empty art")
    pad = int(0.04 * max(a.shape))
    y0, y1 = max(0, ys.min() - pad), min(a.shape[0], ys.max() + pad)
    x0, x1 = max(0, xs.min() - pad), min(a.shape[1], xs.max() + pad)
    a = a[y0:y1, x0:x1]
    cols = int(round(width_mm / CELL))
    rows = max(1, int(round(cols * a.shape[0] / a.shape[1])))
    small = np.array(Image.fromarray(a).resize((cols, rows), Image.BOX)) > 110
    # fill diagonal only contacts so every edge of the mesh is shared by exactly two faces
    for _ in range(4):
        p, q, r, s = small[:-1, :-1], small[:-1, 1:], small[1:, :-1], small[1:, 1:]
        bad = (p & s & ~q & ~r) | (q & r & ~p & ~s)
        if not bad.any():
            break
        ii, jj = np.nonzero(bad)
        small[ii, jj] = True; small[ii, jj + 1] = True
    return np.where(small, BASE + RELIEF, BASE)


def mesh(h):
    R, C = h.shape
    L, H = BASE, BASE + RELIEF
    tris = []
    def quad(a, b, c, d):
        tris.append((a, b, c)); tris.append((a, c, d))
    ii, jj = np.mgrid[0:R, 0:C]
    x0, x1 = jj * CELL, (jj + 1) * CELL
    yb, yt = (R - 1 - ii) * CELL, (R - ii) * CELL
    z = h
    # tops, one quad per cell, facing up
    for a in (x0, x1, yb, yt, z):
        pass
    T = np.stack([
        np.stack([x0, yb, z], -1), np.stack([x1, yb, z], -1),
        np.stack([x1, yt, z], -1), np.stack([x0, yt, z], -1)], -2).reshape(-1, 4, 3)
    tops = np.concatenate([T[:, [0, 1, 2]], T[:, [0, 2, 3]]])
    # bottom, a fan from the center so it meets the edge walls exactly
    W, Ht = C * CELL, R * CELL
    ring = [(j * CELL, 0.0) for j in range(C)] + [(W, i * CELL) for i in range(R)] + \
           [(W - j * CELL, Ht) for j in range(C)] + [(0.0, Ht - i * CELL) for i in range(R)]
    cx, cy = W / 2, Ht / 2
    bottom = []
    for k in range(len(ring)):
        p, q = ring[k], ring[(k + 1) % len(ring)]
        bottom.append(((cx, cy, 0.0), (q[0], q[1], 0.0), (p[0], p[1], 0.0)))
    walls = []
    levels = [0.0, L, H]
    def segs(lo, hi):
        return [(levels[k], levels[k + 1]) for k in range(2) if levels[k] >= lo - 1e-9 and levels[k + 1] <= hi + 1e-9]
    P = np.pad(h, 1, constant_values=0.0)
    # walls on vertical lines x = j * CELL, between padded columns j and j+1
    for i in range(R):
        y_lo, y_hi = (R - 1 - i) * CELL, (R - i) * CELL
        for j in range(C + 1):
            a, b = P[i + 1, j], P[i + 1, j + 1]   # left, right
            if a == b:
                continue
            x = j * CELL
            for zl, zh in segs(min(a, b), max(a, b)):
                v = [(x, y_lo, zl), (x, y_hi, zl), (x, y_hi, zh), (x, y_lo, zh)]   # faces +x
                if b > a:
                    v = v[::-1]
                walls.append((v[0], v[1], v[2])); walls.append((v[0], v[2], v[3]))
    # walls on horizontal lines, between padded rows i and i+1 (row i is above)
    for i in range(R + 1):
        y = (R - i) * CELL
        for j in range(C):
            a, b = P[i, j + 1], P[i + 1, j + 1]   # above, below
            if a == b:
                continue
            x_lo, x_hi = j * CELL, (j + 1) * CELL
            for zl, zh in segs(min(a, b), max(a, b)):
                v = [(x_lo, y, zl), (x_hi, y, zl), (x_hi, y, zh), (x_lo, y, zh)]   # faces -y
                if b > a:
                    v = v[::-1]
                walls.append((v[0], v[1], v[2])); walls.append((v[0], v[2], v[3]))
    allt = np.concatenate([tops, np.array(bottom), np.array(walls)]).astype(np.float32)
    return allt


def write(tris, path, name):
    n = np.cross(tris[:, 1] - tris[:, 0], tris[:, 2] - tris[:, 0])
    n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)
    rec = np.zeros(len(tris), dtype=[("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")])
    rec["n"], rec["v"] = n, tris
    with open(path, "wb") as f:
        f.write(name.encode()[:80].ljust(80, b" "))
        f.write(struct.pack("<I", len(tris)))
        f.write(rec.tobytes())
    return len(tris)


def main(png, out, width_mm=100.0):
    h = heights(png, float(width_mm))
    t = mesh(h)
    n = write(t, out, "relief plaque " + png)
    return {"triangles": n, "width_mm": h.shape[1] * CELL, "height_mm": h.shape[0] * CELL,
            "base_mm": BASE, "relief_mm": RELIEF}


if __name__ == "__main__":
    print(main(*sys.argv[1:]))
