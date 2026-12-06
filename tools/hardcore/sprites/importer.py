"""Import a finished multi-colour sprite (pixel art, any size, transparent or white background) as a four-colour Game Boy Color picture.

The Game Boy Color picture format allows white, two colours and black.  The importer
  1. undoes an integer upscaling of the source (a 288x288 image that is a 96x96 sprite drawn at 3x becomes 96x96 again),
  2. classifies every source pixel as white, colour 1, colour 2 or black (nearest colour in Lab, lightness weighted up),
  3. shrinks the class map to the picture size with area weights that favour black, so the thin outline of the source survives,
  4. closes the outline around the silhouette and removes stray pixels.
`suggest_palette()` finds the two colours from the source (the recipe keeps them as explicit 5-bit RGB).
"""
import numpy as np
from PIL import Image


def load_native(path):
    a = np.array(Image.open(path).convert("RGBA"))
    h, w = a.shape[:2]
    best = 1
    for k in range(2, 9):
        if h % k or w % k:
            continue
        small = a[::k, ::k]
        if np.array_equal(np.kron(small, np.ones((k, k, 1), a.dtype)), a):
            best = k
    return a[::best, ::best], best


def rgb2lab(rgb):
    c = np.asarray(rgb, float) / 255.0
    c = np.where(c > 0.04045, ((c + 0.055) / 1.055) ** 2.4, c / 12.92)
    m = np.array([[0.4124564, 0.3575761, 0.1804375], [0.2126729, 0.7151522, 0.0721750], [0.0193339, 0.1191920, 0.9503041]])
    xyz = c @ m.T / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def foreground(nat):
    return nat[..., 3] >= 128


def suggest_palette(path):
    """Two 8-bit colours (lit body, shade/second colour) from the mid-tone pixels of the source, by a weighted two-means in Lab."""
    nat, _ = load_native(path)
    fg = foreground(nat)
    rgb = nat[..., :3][fg].reshape(-1, 3)
    lab = rgb2lab(rgb)
    keep = (lab[:, 0] > 22) & (lab[:, 0] < 86)
    pts, lb = rgb[keep].astype(float), lab[keep]
    order = np.argsort(lb[:, 0])
    c = np.array([lb[order[int(len(order) * 0.75)]], lb[order[int(len(order) * 0.25)]]])
    for _ in range(20):
        d = ((lb[:, None, :] - c[None]) ** 2 * np.array([1.6, 1, 1])).sum(-1)
        lab_ = d.argmin(1)
        for k in range(2):
            if (lab_ == k).any():
                c[k] = lb[lab_ == k].mean(0)
    cols = []
    for k in range(2):
        sel = lab_ == k
        cols.append(tuple(int(round(v)) for v in pts[sel].mean(0)))
    if rgb2lab(np.array(cols[0]))[0] < rgb2lab(np.array(cols[1]))[0]:
        cols.reverse()
    return cols


def classify(nat, pal8, lw=1.5):
    """Class map 0 white, 1 colour 1, 2 colour 2, 3 black for every pixel of nat (the background is classified too; use foreground())."""
    pal = np.array([(255, 255, 255), pal8[0], pal8[1], (0, 0, 0)], float)
    plab = rgb2lab(pal)
    lab = rgb2lab(nat[..., :3])
    d = ((lab[..., None, :] - plab[None, None]) ** 2 * np.array([lw, 1.0, 1.0])).sum(-1)
    return d.argmin(-1)


def fit(cls, fg, size, margin=1, black_w=1.7, bottom=True):
    """Shrink class map and mask to a size x size picture.  Returns (indices, mask)."""
    ys, xs = np.where(fg)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    cls, fg = cls[y0:y1, x0:x1], fg[y0:y1, x0:x1]
    h, w = cls.shape
    s = min((size - 2 * margin) / w, (size - 2 * margin) / h)
    tw, th = max(1, int(round(w * s))), max(1, int(round(h * s)))
    chans = []
    for k in range(4):
        ch = ((cls == k) & fg).astype(np.float32)
        chans.append(np.array(Image.fromarray(ch, "F").resize((tw, th), Image.BOX)))
    cover = np.array(Image.fromarray(fg.astype(np.float32), "F").resize((tw, th), Image.BOX))
    chans = np.stack(chans, -1)
    wgt = np.array([1.0, 1.0, 1.0, black_w])
    idx = (chans * wgt).argmax(-1)
    mask = cover >= 0.5
    out = np.zeros((size, size), np.int8)
    om = np.zeros((size, size), bool)
    ox = (size - tw) // 2
    oy = size - margin - th if bottom else (size - th) // 2
    out[oy:oy + th, ox:ox + tw] = idx
    om[oy:oy + th, ox:ox + tw] = mask
    return out, om


def clean(idx, mask, outline=True):
    n = idx.shape[0]
    idx = np.where(mask, idx, 0).astype(np.int8)
    # remove isolated pixels: a non-black pixel whose four neighbours are all one other class takes that class
    for _ in range(2):
        p = np.pad(idx, 1, mode="edge")
        nb = np.stack([p[:-2, 1:-1], p[2:, 1:-1], p[1:-1, :-2], p[1:-1, 2:]], -1)
        same = (nb == nb[..., :1]).all(-1)
        iso = same & (nb[..., 0] != idx) & mask & (idx != 3)
        idx = np.where(iso, nb[..., 0], idx)
    if outline:
        pm = np.pad(mask, 1, constant_values=False)
        edge = mask & ~(pm[:-2, 1:-1] & pm[2:, 1:-1] & pm[1:-1, :-2] & pm[1:-1, 2:])
        idx = np.where(edge, 3, idx)
    return idx.astype(np.int8)


def convert(path, pal8, size=56, **kw):
    nat, _ = load_native(path)
    fg = foreground(nat)
    cls = classify(nat, pal8)
    idx, mask = fit(cls, fg, size, **kw)
    return clean(idx, mask), mask


def bob_frames(base, mask, bands=((0.0, 0.33),), dx=(1, 0, -1), dy=(0, -1, 0), limbs=()):
    """Three animation frames: the top part of the picture (rows between the given fractions of its height) shifted a pixel, the rest left alone
    (so only a few tiles change).  `limbs` lifts parts of the body as well: a list of {"box": [x0, y0, x1, y1] as fractions of the picture's
    bounding box, "dx": three shifts, "dy": three shifts}.  The pixels inside the box move (a raised leg or arm) and the vacated pixels are cleared."""
    ys = np.where(mask.any(1))[0]
    xs = np.where(mask.any(0))[0]
    top, bot = ys.min(), ys.max() + 1
    left, right = xs.min(), xs.max() + 1
    out = []
    for k in range(3):
        fr = base.copy()
        for lm in limbs:
            fx0, fy0, fx1, fy1 = lm["box"]
            c0, c1 = int(left + (right - left) * fx0), int(left + (right - left) * fx1)
            r0, r1 = int(top + (bot - top) * fy0), int(top + (bot - top) * fy1)
            patch = base[r0:r1, c0:c1]
            fr[r0:r1, c0:c1] = 0
            for y, x in zip(*np.nonzero(patch)):
                yy, xx = r0 + y + lm["dy"][k], c0 + x + lm["dx"][k]
                if 0 <= yy < fr.shape[0] and 0 <= xx < fr.shape[1]:
                    fr[yy, xx] = patch[y, x]
        for f0, f1 in bands:
            r0, r1 = int(top + (bot - top) * f0), int(top + (bot - top) * f1)
            band = base[r0:r1].copy()
            band = np.roll(band, dx[k], axis=1)
            if dy[k] < 0:
                # up: the top rows leave the band and the last row stays as it was, so no white seam crosses the body
                band = np.vstack([band[-dy[k]:], base[r1 + dy[k]:r1]])
            elif dy[k] > 0:
                band = np.vstack([base[r0:r0 + dy[k]], band[:-dy[k]]])
            fr[r0:r1] = band
        out.append(fr)
    return out


def _rect(mask, box, mirror=True):
    """Pixel rectangle (r0, r1, c0, c1) of a box given as fractions [x0, y0, x1, y1] of the picture's bounding box in the FRONT picture, for the
    mirrored picture `mask` belongs to (so the x fractions are flipped)."""
    ys = np.where(mask.any(1))[0]
    xs = np.where(mask.any(0))[0]
    top, bot, left, right = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    x0, y0, x1, y1 = box
    if mirror:
        x0, x1 = 1 - x1, 1 - x0
    return (int(round(top + (bot - top) * y0)), int(round(top + (bot - top) * y1)),
            int(round(left + (right - left) * x0)), int(round(left + (right - left) * x1)))


def back_view(idx, mask, face=(), belly=(), flat=False, fill=None, arms=(), hands=(), mirror_boxes=True, torso=(), auto=False):
    """Turns a mirrored front picture into a view from behind.  Each `face` box (fractions of the front picture's bounding box) is an ellipse in which
    the eyes, mouth, teeth, nose and inner lines are wiped: interior white and black pixels and small patches of the other colour take the colour that
    dominates the ellipse, so the head reads as the back of a head.  Large patches of colour (a mane, armour, a hood) and the outline pixels on the
    silhouette stay, so ears, horns and the head's shape remain.  `flat` fills the whole ellipse with the dominant colour instead (a face disc, a hood), `fill` (0 to 2) names that colour when the dominant one is the wrong one.  Inside
    each `belly` box the pale or accent colour of the front of the body becomes the body colour, because a belly cannot be seen from behind; black
    lines stay there."""
    from scipy import ndimage
    out = idx.copy()
    n = out.shape[0]
    pm = np.pad(mask, 1, constant_values=False)
    interior = mask & pm[:-2, 1:-1] & pm[2:, 1:-1] & pm[1:-1, :-2] & pm[1:-1, 2:]
    yy, xx = np.mgrid[0:n, 0:n]

    def ellipse(r0, r1, c0, c1):
        cy, cx = (r0 + r1 - 1) / 2, (c0 + c1 - 1) / 2
        ry, rx = max((r1 - r0) / 2, 0.5), max((c1 - c0) / 2, 0.5)
        return ((yy - cy) / ry) ** 2 + ((xx - cx) / rx) ** 2 <= 1.0

    for boxes, is_face in ((face, True), (belly, False)):
        for box in boxes:
            r0, r1, c0, c1 = _rect(mask, box, mirror_boxes)
            sel = ellipse(r0, r1, c0, c1) if is_face else np.zeros(mask.shape, bool)
            if not is_face:
                sel[max(0, r0):r1, max(0, c0):c1] = True
            reg = sel & interior
            if not reg.any():
                continue
            counts = [int(((idx == c) & reg).sum()) for c in (0, 1, 2)] if is_face else [0, int(((idx == 1) & reg).sum()), int(((idx == 2) & reg).sum())]
            k = int(np.argmax(counts))
            if is_face and fill is not None and mirror_boxes:
                k = int(fill)
            elif is_face and not mirror_boxes:
                k = 1 + int(counts[2] > counts[1])        # hands: the arm's colour, never white
            hit = np.zeros(mask.shape, bool)
            if is_face:
                if flat:
                    hit = reg & (idx != k)
                else:
                    hit = reg & ((idx == 0) | (idx == 3)) & (idx != k)
                    other = reg & (idx != 3) & (idx != k) & (idx != 0)
                    lab, cnt = ndimage.label(other)
                    for c in range(1, cnt + 1):
                        if (lab == c).sum() <= 10:
                            hit |= lab == c
            else:
                # the belly takes the body colour: pale or accent pixels inside the box, black lines stay
                body = 1 if counts[1] >= counts[2] else 2
                k = body
                hit = reg & (idx != 3) & (idx != body)
            out = np.where(hit, k, out)
    for tb in torso:
        # the chest and the front of the arms become a back: interior black lines and highlights go, then a dashed black spine runs down the middle
        r0, r1, c0, c1 = _rect(mask, tb["box"], mirror=False)
        cy, cx = (r0 + r1 - 1) / 2, (c0 + c1 - 1) / 2
        sel = ((yy - cy) / max((r1 - r0) / 2, 0.5)) ** 2 + ((xx - cx) / max((c1 - c0) / 2, 0.5)) ** 2 <= 1.0
        reg = sel & interior
        k = 1 if ((out == 1) & reg).sum() >= ((out == 2) & reg).sum() else 2
        out = np.where(reg & ((out == 0) | (out == 3)), k, out)
        if tb.get("spine", True):
            col = int(round(cx))
            for y in range(r0, r1):
                if 0 <= y < n and 0 <= col < n and reg[y, col] and (y - r0) % 3 != 2:
                    out[y, col] = 3
    if hands:
        # hands, fists and claws held in front of the body: wiped like a face (boxes are in the BACK picture's orientation)
        out = back_view(out, mask, face=[h for h in hands], flat=True, mirror_boxes=False)
    if arms:
        out, mask = draw_arms(out, mask, arms)
    if auto:
        out, mask = auto_arms(out, mask)
    return out.astype(np.int8)


def draw_arms(idx, mask, arms):
    """Redraws arms as they look from behind: hanging at the sides as plain tapered limbs with a shoulder cap and a hand, instead of the arms held
    forward with the fists, claws and weapons on show.  Each arm is {"erase": [x0, y0, x1, y1], "pivot": [x, y], "len": pixels, "w": [shoulder, hand]
    width in pixels, "hang": degrees away from the body, "claws": n, "item": {"len": pixels, "cls": 0 to 2}}.  Boxes and the pivot are fractions of the
    BACK picture's bounding box.  The old arm inside `erase` goes (what it uncovers takes the body colour if it lies inside the body and is empty
    otherwise), the new limb takes the old arm's colour with a shaded outer edge and a black contour, and an `item` (a bone, a club) continues
    past the hand."""
    from scipy import ndimage
    n = idx.shape[0]
    out, m = idx.copy(), mask.copy()
    ys, xs = np.where(mask.any(1))[0], np.where(mask.any(0))[0]
    top, bot, left, right = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    centre = (left + right) / 2
    yy, xx = np.mgrid[0:n, 0:n]
    pad = lambda a: np.pad(a, 1, constant_values=False)
    for a in arms:
        r0, r1, c0, c1 = _rect(mask, a["erase"], mirror=False)
        box = np.zeros(mask.shape, bool)
        box[max(0, r0):r1, max(0, c0):c1] = True
        old = box & m
        rest = m & ~box
        closed = ndimage.binary_fill_holes(ndimage.binary_closing(rest, iterations=2))
        inter = rest & pad(rest)[:-2, 1:-1] & pad(rest)[2:, 1:-1] & pad(rest)[1:-1, :-2] & pad(rest)[1:-1, 2:]
        body = 1 if ((out == 1) & inter).sum() >= ((out == 2) & inter).sum() else 2
        n1, n2 = int(((out == 1) & old).sum()), int(((out == 2) & old).sum())
        arm_k = 1 if n1 >= n2 else 2
        shade = 3 - arm_k
        out = np.where(old & closed, body, np.where(old, 0, out))
        m = np.where(old, closed, m)
        px = left + (right - left) * a["pivot"][0]
        py = top + (bot - top) * a["pivot"][1]
        side = 1 if px > centre else -1
        ang = np.radians(a.get("hang", 8))
        d = np.array([side * np.sin(ang), np.cos(ang)])          # (dx, dy) along the limb
        L = a["len"]
        w0, w1 = a["w"]
        ex, ey = px + d[0] * L, py + d[1] * L
        t = np.clip(((xx - px) * d[0] + (yy - py) * d[1]) / L, 0, 1)
        cx, cy = px + d[0] * L * t, py + d[1] * L * t
        half = (w0 + (w1 - w0) * t) / 2
        dist = np.hypot(xx - cx, yy - cy)
        shape = dist <= half
        shape |= np.hypot(xx - px, yy - py) <= w0 / 2 + 0.6          # shoulder cap
        shape |= np.hypot(xx - ex, yy - ey) <= w1 / 2 + 0.7          # hand
        outer = (xx - cx) * side
        sh = shape & (outer > 0.35 * half) & (t > 0.1)
        item = np.zeros(mask.shape, bool)
        if a.get("item"):
            il = a["item"]["len"]
            t2 = np.clip(((xx - ex) * d[0] + (yy - ey) * d[1]) / il, 0, 1)
            dist2 = np.hypot(xx - (ex + d[0] * il * t2), yy - (ey + d[1] * il * t2))
            item = (dist2 <= 0.9) & (((xx - ex) * d[0] + (yy - ey) * d[1]) > -1)
        new = shape | item
        out = np.where(new, arm_k, out)
        out = np.where(sh, shade, out)
        if a.get("item"):
            out = np.where(item & ~shape, a["item"]["cls"], out)
        m = m | new
        # contour: the limb's edge is black where it meets the body or the background
        pn = pad(new)
        edge = new & ~(pn[:-2, 1:-1] & pn[2:, 1:-1] & pn[1:-1, :-2] & pn[1:-1, 2:])
        out = np.where(edge, 3, out)
        for k in range(a.get("claws", 0)):
            yc, xc = int(round(ey + w1 / 2 + 1.2)), int(round(ex + (k - (a["claws"] - 1) / 2) * 1.5))
            if 0 <= yc < n and 0 <= xc < n:
                out[yc, xc] = 3
                m[yc, xc] = True
    out = clean(np.where(m, out, 0).astype(np.int8), m, outline=False)
    return out.astype(np.int8), m


def auto_arms(idx, mask, hang=12, min_angle=40):
    """Finds arms without any hand placed boxes and swings them down to hang at the sides, as they do seen from behind.  The thick core of the
    silhouette (head, torso, thighs: what survives a morphological opening) is taken away, and every thin piece that sticks out of it at shoulder
    height (a limb, a held bone, a raised claw) is an arm if it points sideways or up (more than `min_angle` degrees from straight down).  Each arm is
    rotated about the point where it joins the core until it points down and `hang` degrees away from the body; the pixels keep their colours, so a held
    bone or club comes along; fists and claws (white at the far end) take the arm's colour; the arm gets a black contour against the body.  Tails,
    horns, ears and wings (low or high attachment, or thick) stay where they are."""
    from scipy import ndimage
    n = idx.shape[0]
    ys, xs = np.where(mask.any(1))[0], np.where(mask.any(0))[0]
    top, bot, left, right = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    H, Wd = bot - top, right - left
    centre = (left + right) / 2
    r = max(2, int(round(0.085 * min(H, Wd))))
    disk = ndimage.generate_binary_structure(2, 1)
    disk = ndimage.iterate_structure(disk, r)
    core = ndimage.binary_opening(mask, structure=disk)
    lab, cnt = ndimage.label(mask & ~core, structure=np.ones((3, 3)))
    out, m = idx.copy(), mask.copy()
    yy, xx = np.mgrid[0:n, 0:n]
    grown = ndimage.binary_dilation(core, structure=np.ones((3, 3)))
    moved = np.zeros(mask.shape, bool)
    new_px = []
    for c in range(1, cnt + 1):
        q = lab == c
        area = int(q.sum())
        if area < 6:
            continue
        att = ndimage.binary_dilation(q, structure=np.ones((3, 3))) & core
        if not att.any():
            continue
        ay, ax = np.nonzero(att)
        px, py = ax.mean(), ay.mean()
        qy, qx = np.nonzero(q)
        dist = np.hypot(qx - px, qy - py)
        L = dist.max()
        if L < 5 or area / L > 6.5:
            continue                                        # too short, or thick like a wing
        fy = (py - top) / H
        if not (0.18 <= fy <= 0.64):
            continue                                        # horns and ears up high, tails and feet down low
        if abs(px - centre) < 0.12 * Wd:
            continue
        cx, cy = qx.mean(), qy.mean()
        cur = np.degrees(np.arctan2(cx - px, cy - py))
        side = 1 if px > centre else -1
        if abs(cur) < min_angle and np.sign(cur) == side:
            continue                                        # already hangs
        if np.sign(cur) == -side and abs(cur) < min_angle:
            continue
        delta = np.radians(side * hang) - np.radians(cur)
        # fists and claws: white pixels in the far part take the arm's colour
        k = 1 if ((out == 1) & q).sum() >= ((out == 2) & q).sum() else 2
        far = q & (np.hypot(xx - px, yy - py) > 0.6 * L)
        arm_cols = np.where(far & (out == 0), k, out)
        rel_x, rel_y = xx - px, yy - py
        rr = np.hypot(rel_x, rel_y)
        phi = np.arctan2(rel_x, rel_y) - delta
        sx = np.rint(px + rr * np.sin(phi)).astype(int)
        sy = np.rint(py + rr * np.cos(phi)).astype(int)
        ok = (sx >= 0) & (sx < n) & (sy >= 0) & (sy < n)
        dst = np.zeros(mask.shape, bool)
        dst[ok] = q[sy[ok], sx[ok]]
        col = np.zeros_like(out)
        col[ok] = arm_cols[sy[ok], sx[ok]]
        moved |= q
        new_px.append((dst, col))
    if not new_px:
        return out, m
    out = np.where(moved, 0, out)
    m = m & ~moved
    for dst, col in new_px:
        out = np.where(dst, col, out)
        m = m | dst
        pd = np.pad(dst, 1, constant_values=False)
        edge = dst & ~(pd[:-2, 1:-1] & pd[2:, 1:-1] & pd[1:-1, :-2] & pd[1:-1, 2:])
        pm = np.pad(m & ~dst, 1, constant_values=False)
        touch = pm[:-2, 1:-1] | pm[2:, 1:-1] | pm[1:-1, :-2] | pm[1:-1, 2:]
        out = np.where(edge & touch, 3, out)
    out = clean(np.where(m, out, 0).astype(np.int8), m)
    return out.astype(np.int8), m


def convert_mirror(path, pal8, size=48, drop_c2=False, back=None, **kw):
    """A stand-in back picture made from the front sprite: mirrored, smaller, and with colour 2 folded into colour 1 when it only marks
    front-only details such as a belly patch (drop_c2).  `back` ({"face": [...], "belly": [...]}, see back_view and backview.json) then wipes the
    face and the belly so the figure is seen from behind.  Used until the author supplies a real back sprite."""
    nat, _ = load_native(path)
    nat = nat[:, ::-1]
    fg = foreground(nat)
    cls = classify(nat, pal8)
    idx, mask = fit(cls, fg, size, **kw)
    if drop_c2:
        idx = np.where(idx == 2, 1, idx)
    idx = clean(idx, mask)
    if back:
        idx = back_view(idx, mask, back.get("face", ()), back.get("belly", ()), back.get("flat", False), back.get("fill"), back.get("arms", ()), back.get("hands", ()), True, back.get("torso", ()), back.get("auto", False))
    return idx
