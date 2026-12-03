"""Hand drawn forms of four lines: PLAGUERAT and RATKING (Rattata), DREADBEAK and DOOMTALON (Spearow), PROFESSOWL and EMERITUS (Hoothoot),
SENTINEL and PANOPTICON (Sentret).  See handart.py for the kit."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from handart import Canvas, Mask, anim, back, erode, front, part, smooth, spline, stamp, tube  # noqa: E402


# ---------------------------------------------------------------------------------------------- helpers
def shp(n, *loops):
    """A Mask of size n from closed smooth loops of points (all united)."""
    m = Mask(n)
    for lp in loops:
        m.poly(smooth(lp))
    return m


def pol(n, *polys):
    """A Mask of size n from straight edged polygons (for blades, spikes and cut outs)."""
    m = Mask(n)
    for p in polys:
        m.poly(p)
    return m


def lmb(n, pts, w0, w1, *ells):
    """A Mask: a tapered limb along the spline through pts, plus ellipses (cx, cy, rx, ry) for hands and feet."""
    m = Mask(n).curve(lambda s: spline(pts, s), w0, w1, n=50)
    for e in ells:
        m.ell(*e)
    return m


def cut(bits, other):
    """bits with the pixels of `other` removed."""
    ob = other.bits() if isinstance(other, Mask) else other
    return [[bits[y][x] and not ob[y][x] for x in range(len(bits))] for y in range(len(bits))]


def clip(cv, bits, mask, color, only=(1, 2)):
    """Paints `color` on the inner pixels (not the outline) of a painted part where `mask` covers them."""
    inner = erode(bits)
    b = mask.bits() if isinstance(mask, Mask) else mask
    for y in range(cv.n):
        for x in range(cv.n):
            if b[y][x] and inner[y][x] and cv.px[y][x] in only:
                cv.px[y][x] = color


def bars(n, *quads):
    m = Mask(n)
    for q in quads:
        m.poly(q)
    return m


def pixels(cv, art, x, y, key=None, flip=False):
    stamp(cv, art, x, y, key, flip)
