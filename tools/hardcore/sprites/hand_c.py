"""Hand drawn forms of the Mankey, Cubone, Drowzee and Smoochum lines (letter C): BERSERKER and ANGERILLA, BONEKEEPER and OSSUARY, NARCOLEPT and SANDMAN,
FROSTBITE and RIMEQUEEN.  See handart.py for the kit."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from handart import Canvas, Mask, anim, back, erode, front, part, shape, spline, stamp  # noqa: E402


# ---------------------------------------------------------------------------------------------- helpers
def poly(n, *loops):
    """A Mask of straight sided polygons."""
    m = Mask(n)
    for lp in loops:
        m.poly(lp)
    return m


def smoothm(n, *loops):
    from handart import smooth
    m = Mask(n)
    for lp in loops:
        m.poly(smooth(lp))
    return m


def limbm(n, pts, widths, steps=70):
    """A Mask along the spline through pts whose width follows the list widths (spread evenly along the curve)."""
    m = Mask(n)
    k = len(widths) - 1
    for i in range(steps + 1):
        s = i / steps
        x, y = spline(pts, s)
        t = s * k
        j = min(int(t), k - 1)
        u = t - j
        w = widths[j] * (1 - u) + widths[j + 1] * u
        m.ell(x, y, w / 2)
    return m


def ell(n, cx, cy, rx, ry=None):
    return Mask(n).ell(cx, cy, rx, ry)


def union(n, *masks):
    out = [[False] * n for _ in range(n)]
    for m in masks:
        b = m.bits() if isinstance(m, Mask) else m
        for y in range(n):
            for x in range(n):
                if b[y][x]:
                    out[y][x] = True
    return out


def minus(a, b):
    n = len(a)
    return [[a[y][x] and not b[y][x] for x in range(n)] for y in range(n)]


def sect(a, b):
    n = len(a)
    return [[a[y][x] and b[y][x] for x in range(n)] for y in range(n)]


def zig(cx, cy, rx, ry, a0, a1, n, depth, tip=1.0):
    """Zigzag polygon points along an ellipse arc from angle a0 to a1 (degrees, 0 = right, 90 = down): spikes of the given depth, for fur and crests."""
    pts = []
    for i in range(n * 2 + 1):
        a = math.radians(a0 + (a1 - a0) * i / (n * 2))
        r = 1.0 + (depth / max(rx, ry)) * tip if i % 2 else 1.0
        pts.append((cx + math.cos(a) * rx * r, cy + math.sin(a) * ry * r))
    return pts


def paint_bits(cv, bits, fill, only=(1, 2)):
    """Fill every inside pixel of bits that currently holds one of `only` with fill (markings clipped to a part)."""
    inner = erode(bits)
    for y in range(cv.n):
        for x in range(cv.n):
            if bits[y][x] and inner[y][x] and cv.px[y][x] in only:
                cv.px[y][x] = fill


def mark(cv, bits, poly_pts, fill=2, only=(1, 2)):
    m = Mask(cv.n)
    m.poly(poly_pts)
    paint_bits(cv, sect(bits, m.bits()), fill, only)


def mline(cv, bits, x0, y0, x1, y1, c, only=(0, 1, 2)):
    """A line clipped to the inside of a part."""
    inner = erode(bits)
    n = max(abs(x1 - x0), abs(y1 - y0), 1)
    for i in range(n + 1):
        x, y = round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n)
        if 0 <= x < cv.n and 0 <= y < cv.n and inner[y][x] and cv.px[y][x] in only:
            cv.px[y][x] = c


def ink(cv, x0, y0, x1, y1, c=3):
    cv.line(x0, y0, x1, y1, c)


def spikes(cv, pts_list, fill=1, shade=2, depth=2):
    for pts in pts_list:
        part(cv, poly(cv.n, pts), depth=depth, hi=False, fill=fill, shade=shade)
