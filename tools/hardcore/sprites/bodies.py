"""Body templates for the hand drawn forms (alpha 3.4).  Each template draws a whole creature from a few parameters with the polish kit of handart.py
(smooth outlines, a one pixel black outline on every part, a shade band, hand stamped eyes) on a 72 pixel working canvas, then crops the 56 pixel front
picture (or the 48 pixel back picture) so the creature stands on the ground line and is centred, whatever the parameters said.  hand_specs.py lists the
species and the parameters that make each one a different animal.

A spec is a dict.  Common keys: mood (angry tired sly blank wide sad), eye (size 1 or 2), scar, tail_ph, name of the template in `kind`.
register(name, kind, **params) hooks a species into handart."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from handart import Canvas, Mask, back, erode, front, part, shape, spline  # noqa: E402

N = 72
G = 58          # ground row on the working canvas
CROP = {}       # (name, view) -> (ox, oy) crop offset taken from the rest picture


def M():
    return Mask(N)


def loop(*pts):
    return shape_n(list(pts))


def shape_n(lp):
    from handart import smooth
    m = M()
    m.poly(smooth(lp))
    return m


def shapes(*loops):
    from handart import smooth
    m = M()
    for lp in loops:
        m.poly(smooth(lp))
    return m


def poly(*pts):
    return M().poly(list(pts))


def ell(cx, cy, rx, ry=None):
    return M().ell(cx, cy, rx, ry)


def curve(pts, w0, w1, n=60):
    return M().curve(lambda s: spline(pts, s), w0, w1, n=n)


def P(cv, mask, depth=3, hi=True, fill=1, shade=2, edge=3):
    return part(cv, mask, depth=depth, hi=hi, fill=fill, shade=shade, edge=edge)


def stripes(cv, bits, bars, color=2):
    inner = erode(bits)
    m = M()
    for pg in bars:
        m.poly(pg)
    b = m.bits()
    for y in range(N):
        for x in range(N):
            if b[y][x] and inner[y][x] and cv.px[y][x] in (1, 2):
                cv.px[y][x] = color


# ---------------------------------------------------------------------------------------------------- eyes
EYE = {
    "angry": ["33333.", "30003.", "30P33.", ".3333."],
    "tired": ["33333.", "33333.", "30P03.", ".3333."],
    "sly": ["......", "33333.", "30P03.", ".333.."],
    "blank": [".3333.", "300003", "30PP03", ".3333."],
    "wide": [".3333.", "300003", "30P003", ".3333."],
    "sad": [".3333.", "30003.", "30P03.", "33333."],
    "mad": ["333333", "300003", "30PP03", ".3333."],
}


def eye(cv, x, y, mood="angry", flip=False, glow=False, big=1):
    rows = EYE[mood]
    if flip:
        rows = [r[::-1] for r in rows]
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch == ".":
                continue
            c = 2 if (ch == "P" and glow) else (3 if ch == "P" else int(ch))
            if ch in "0" and glow:
                c = 0
            cv.dot(x + i, y + j, c)


def brow(cv, x0, y0, x1, y1):
    cv.line(x0, y0, x1, y1, 3)


def spikes(cv, pts, h=4, w=2.6, base=3):
    """Triangular spikes standing on points (x, y) pointing up and a little away from the middle."""
    for x, y in pts:
        P(cv, poly((x - w, y + base), (x + 0.6, y - h), (x + w, y + base)), depth=2, hi=False)


def fit(canvases, size, ground, max_w, max_h, max_area=None):
    """Takes the working canvases of one picture (all frames), shrinks them together by whole rows and columns (ladder.shrink, outlines stay one pixel)
    when the creature is wider or taller than the picture allows or fills more than max_area pixels, then crops them to size x size with the lowest row of
    the rest frame on `ground` and the content centred.  Returns the cropped Canvases."""
    import numpy as np
    import ladder
    arrs = [np.array(c.px, dtype=np.int8) for c in canvases]
    union = np.zeros((N, N), bool)
    for a in arrs:
        union |= a != 0
    ys, xs = np.where(union)
    bw, bh = xs.max() - xs.min() + 1, ys.max() - ys.min() + 1
    s = min(1.0, max_w / bw, max_h / bh)
    if max_area:
        area = int((arrs[0] != 0).sum())
        if area * s * s > max_area:
            s = (max_area / area) ** 0.5
    if s < 0.999:
        arrs = ladder.shrink(arrs, s)
        union = np.zeros((N, N), bool)
        for a in arrs:
            union |= a != 0
        ys, xs = np.where(union)
    base = arrs[0] != 0
    bys, bxs = np.where(base)
    ox = int(round((xs.min() + xs.max() + 1) / 2 - size / 2))
    oy = int(bys.max()) - ground
    out = []
    for a in arrs:
        cv = Canvas(size)
        for y in range(size):
            for x in range(size):
                sx, sy = x + ox, y + oy
                if 0 <= sx < N and 0 <= sy < N:
                    cv.px[y][x] = int(a[sy, sx])
        out.append(cv)
    return out


# ---------------------------------------------------------------------------------------------------- registry
TEMPLATES = {}


def template(kind):
    def deco(cls):
        TEMPLATES[kind] = cls
        return cls
    return deco


FRAMES = [(0.0, 0, 0), (1.0, 0, 0), (2.2, 0, 1), (3.4, 1, 0)]
STAGE_AREA = {3: 1500, 4: 2000}
STAGE_WANT = {3: 1400, 4: 1850}
CACHE = {}


def register(name, kind, **p):
    """Hooks a species into handart.  The creature is drawn at its natural size (sc 1), measured, and redrawn larger when its stage wants more area than
    it fills (the size rule: a stage 3 about 1400 pixels, a stage 4 about 1850), then fitted to the picture (shrunk by rows and columns when too wide)."""
    import faces
    t = TEMPLATES[kind]
    p = dict(p)
    p["name"] = name
    st = faces.stage_of(name)
    cap, want = STAGE_AREA.get(st), STAGE_WANT.get(st)

    def draw(sc):
        q = dict(p)
        q["sc"] = sc
        return fit([t.front(q, *fr) for fr in FRAMES], 56, 53, 54, 51, cap)

    def f(ph, glow, open_):
        key = (ph, glow, open_)
        if key == FRAMES[0] or name not in CACHE:
            sc = p.get("sc", 1.0)
            fr = draw(sc)
            for _ in range(2):
                a = sum(1 for row in fr[0].px for v in row if v)
                if not want or a >= want * 0.95:
                    break
                sc *= (want / a) ** 0.5 * 1.04
                fr = draw(sc)
            CACHE[name] = fr
            CACHE_SC[name] = sc / p.get("sc", 1.0)
        return CACHE[name][FRAMES.index(key)]

    def b():
        q = dict(p)
        q["sc"] = p.get("sc", 1.0) * CACHE_SC.get(name, 1.0)
        return fit([t.back(q)], 48, 46, 45, 44)[0]

    front(name)(f)
    back(name)(b)
    if "anim" in p:
        from handart import anim
        anim(name, p["anim"])


CACHE_SC = {}


def scaled(q, keys):
    """Multiplies the size parameters in keys by the spec's sc (set by register when a stage wants a bigger creature)."""
    sc = q.get("sc", 1.0)
    for k in keys:
        if k in q and isinstance(q[k], (int, float)):
            q[k] = q[k] * sc
    return q
