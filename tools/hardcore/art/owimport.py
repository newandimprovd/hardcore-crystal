#!/usr/bin/env python3
"""Imports the author's pictures of trainers and NPCs as overworld sprites (16x16, indices 0 clear, 1 skin or light, 2 cloth, 3 dark).

Drop pictures into art/ow_imports/ named after the character slug (see docs/OVERWORLD_SPRITES.md):
    <slug>.png        front view
    <slug>_back.png   view from behind
    <slug>_left.png   view facing left (the engine mirrors it for right)
or one sheet <slug>_sheet.png with 3 or 4 equal panels side by side in the order front, back, left, (right, ignored).
A view that is missing keeps the generated drawing.  Any size, transparent or plain white background.

usage: owimport.py list | preview SLUG [SLUG...]     (preview writes /home/claude/scratch/ow/preview.png)
gen_sprites.py calls override() for every character."""
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(HERE, "ow_imports")
VIEWS = ("", "_back", "_left")  # front, back, left
FIT_W, FIT_H = 14, 16


def _background_to_alpha(im):
    """Plain white (or near white) background connected to the picture border becomes transparent."""
    im = im.convert("RGBA")
    px = im.load()
    w, h = im.size
    if any(px[x, y][3] < 255 for x in (0, w - 1) for y in (0, h - 1)):
        return im  # already has transparency
    seen = set()
    stack = [(x, y) for x in (0, w - 1) for y in range(h)] + [(x, y) for y in (0, h - 1) for x in range(w)]
    while stack:
        x, y = stack.pop()
        if (x, y) in seen or not (0 <= x < w and 0 <= y < h):
            continue
        r, g, b, a = px[x, y]
        if min(r, g, b) < 236:
            continue
        seen.add((x, y))
        px[x, y] = (r, g, b, 0)
        stack += [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
    return im


def _is_skin(r, g, b):
    lum = 0.299 * r + 0.587 * g + 0.114 * b
    return r >= g >= b and (r - b) > 0.12 and 0.45 <= lum <= 0.92 and (r - b) < 0.6


def _classify(r, g, b):
    lum = 0.299 * r + 0.587 * g + 0.114 * b
    sat = max(r, g, b) - min(r, g, b)
    if lum < 0.20 or (lum < 0.30 and sat < 0.30):  # black and charcoal are dark, a deep saturated robe stays cloth
        return 3
    if _is_skin(r, g, b) or lum > 0.82:
        return 1
    return 2


def convert(im):
    """One picture -> 16 rows of 16 indices (feet on the bottom row, centred, with a dark outline).
    Every source pixel is classified first and each of the 16x16 cells takes the majority, so thin dark lines survive the shrink."""
    im = _background_to_alpha(im)
    box = im.getchannel("A").point(lambda v: 255 if v > 128 else 0).getbbox()
    if box is None:
        raise ValueError("picture is empty")
    im = im.crop(box)
    w, h = im.size
    s = min(FIT_W / w, FIT_H / h)
    nw, nh = max(1, round(w * s)), max(1, round(h * s))
    px = im.load()
    cls = [[0] * w for _ in range(h)]
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            cls[y][x] = 0 if a < 128 else _classify(r / 255.0, g / 255.0, b / 255.0)
    g = [[0] * 16 for _ in range(16)]
    ox, oy = 1 + (FIT_W - nw) // 2, 16 - nh
    for cy in range(nh):
        y0, y1 = cy * h // nh, max(cy * h // nh + 1, (cy + 1) * h // nh)
        for cx in range(nw):
            x0, x1 = cx * w // nw, max(cx * w // nw + 1, (cx + 1) * w // nw)
            n = [0, 0, 0, 0]
            for yy in range(y0, y1):
                row = cls[yy]
                for xx in range(x0, x1):
                    n[row[xx]] += 1
            tot = sum(n)
            if n[0] * 2 > tot:
                continue
            solid = tot - n[0]
            if n[3] * 10 >= solid * 3:  # a third of the cell dark: keep the line
                v = 3
            else:
                v = 1 if n[1] >= n[2] else 2
            g[oy + cy][ox + cx] = v
    # every edge pixel is dark, like the generated figures
    edge = []
    for y in range(16):
        for x in range(16):
            if g[y][x] and any(not (0 <= x + dx < 16 and 0 <= y + dy < 16) or g[y + dy][x + dx] == 0
                               for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                edge.append((x, y))
    for x, y in edge:
        g[y][x] = 3
    return g


def _views(slug):
    """slug -> {view index: PIL image} for the pictures that exist."""
    out = {}
    for i, suf in enumerate(VIEWS):
        p = os.path.join(DIR, f"{slug}{suf}.png")
        if os.path.exists(p):
            out[i] = Image.open(p)
    sheet = os.path.join(DIR, f"{slug}_sheet.png")
    if os.path.exists(sheet):
        im = Image.open(sheet).convert("RGBA")
        n = 4 if round(im.size[0] / im.size[1]) >= 4 else 3
        pw = im.size[0] // n
        for i in range(3):
            out.setdefault(i, im.crop((i * pw, 0, (i + 1) * pw, im.size[1])))
    return out


def override(slug, rows):
    """rows is the generated 96 row sheet (stand down, up, left, then walk down, up, left).  Returns it with the imported views replaced.
    The walk frames of an imported view repeat its stand frame (the engine loads only the stand frames for these figures)."""
    views = _views(slug)
    if not views:
        return rows
    rows = [r[:] for r in rows]
    for i, im in views.items():
        g = convert(im)
        for k in (i, i + 3):
            rows[k * 16:(k + 1) * 16] = [r[:] for r in g]
    return rows


def imported():
    names = set()
    for f in os.listdir(DIR) if os.path.isdir(DIR) else ():
        if f.endswith(".png"):
            n = f[:-4]
            for suf in ("_sheet", "_back", "_left"):
                if n.endswith(suf):
                    n = n[:-len(suf)]
            names.add(n)
    return sorted(names)


def preview(slugs, path="/home/claude/scratch/ow/preview.png", scale=8):
    sys.path.insert(0, HERE)
    import cast
    import npcs
    pal = {0: (120, 160, 120), 1: (248, 200, 152), 2: (60, 96, 200), 3: (20, 16, 32)}
    cw, ch = 6 * 16 * scale + 20, 16 * scale + 10
    im = Image.new("RGB", (cw, len(slugs) * ch), (120, 160, 120))
    for n, slug in enumerate(slugs):
        base = npcs.sheet_rows(cast.CAST[slug])
        for tag, rows in ((0, base), (1, override(slug, base))):
            for k in range(3):
                for y in range(16):
                    for x in range(16):
                        c = pal[rows[k * 16 + y][x]]
                        for dy in range(scale):
                            for dx in range(scale):
                                im.putpixel(((tag * 3 + k) * 16 * scale + x * scale + dx + (10 if tag else 0), n * ch + y * scale + dy), c)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im.save(path)
    print("wrote", path)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "list":
        print(" ".join(imported()) or "(nothing imported yet)")
    elif len(sys.argv) > 2 and sys.argv[1] == "preview":
        preview(sys.argv[2:])
    else:
        print(__doc__)
