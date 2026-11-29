"""Hand drawn creature pictures (alpha 3.4): the pixel painter of the Cthulhu forms, with a registry and a polish kit.

A hand drawn species is two functions in a module named hand_<anything>.py in this folder, registered with @front("NAME") and @back("NAME"):
  front(ph, glow, open_) -> Canvas(56)   ph is a phase (0 at rest) that moves a few parts a little, glow 0 or 1 lights the eyes, open_ 0 or 1 opens the mouth
  back()                 -> Canvas(48)
gen.py draws the four frames of the front picture (rest, ph 1.0, ph 2.2 with the mouth open, ph 3.4 with the glow), keeps the animation inside the tile
budget, and colours the picture with the palette of the line (palette index 1 body, 2 shade and accent, 3 black, 0 white).

Everything is drawn back to front, every part with its own one pixel outline, so a part that overlaps another reads as in front of it.  The polish kit
below gives parts volume (flat tones with a dithered edge instead of black speckle), hand placed eyes, and thorns, claws and fangs."""
import glob
import importlib
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from pixart import BAYER, Canvas, Mask, erode, preview, radial  # noqa: E402,F401

F = 56
B = 48
HAND = {}
ANIM = {}  # species -> text of its anim.asm (frames 1 to 3 are the animation frames of the front picture, see gfx/pokemon/meowth/anim.asm)


def front(name):
    def deco(fn):
        HAND.setdefault(name, {})["front"] = fn
        return fn
    return deco


def back(name):
    def deco(fn):
        HAND.setdefault(name, {})["back"] = fn
        return fn
    return deco


def anim(name, text):
    ANIM[name] = text


def load_all():
    for p in sorted(glob.glob(os.path.join(HERE, "hand_*.py"))):
        importlib.import_module(os.path.basename(p)[:-3])
    return HAND


def sources():
    """Bytes of every hand module, for the build hash."""
    out = b""
    for p in sorted(glob.glob(os.path.join(HERE, "hand_*.py"))) + [os.path.join(HERE, "handart.py"), os.path.join(HERE, "pixart.py")]:
        out += open(p, "rb").read()
    return out


def is_hand(name):
    load_all()
    h = HAND.get(name)
    return bool(h and "front" in h and "back" in h)


# ---------------------------------------------------------------------------------------------- polish kit
def spline(pts, s):
    """Catmull-Rom through pts, s in 0..1."""
    n = len(pts) - 1
    t = min(max(s, 0), 0.9999) * n
    i = int(t)
    u = t - i
    p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[min(i + 1, n)], pts[min(i + 2, n)]
    return tuple(0.5 * ((2 * p1[k]) + (-p0[k] + p2[k]) * u + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * u * u + (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * u ** 3)
                 for k in (0, 1))


def mirror(pts, n):
    return [(n - 1 - x, y) for x, y in pts]


def volume(cv, mask, cx, cy, rx, ry=None, light=(-0.55, -0.7), shade=2, base=1, hi=0, hi_size=0.0, edge=3, soft=0.14):
    """Paints a Mask as a lit rounded volume centred on (cx, cy) with radii (rx, ry): colour `base` where the surface faces the light, colour `shade`
    where it faces away, a one pixel checker of both between the two (the dithered terminator), and a small `hi` highlight when hi_size > 0
    (the share of the radius, 0.25 is a glint).  The outline is `edge` (3 black).  Returns the painted bits."""
    ry = rx if ry is None else ry
    b = mask.bits() if isinstance(mask, Mask) else mask
    inner = erode(b)
    lx, ly = light
    ln = math.hypot(lx, ly) or 1.0
    lx, ly = lx / ln, ly / ln
    for y in range(cv.n):
        for x in range(cv.n):
            if not b[y][x]:
                continue
            if edge is not None and not inner[y][x]:
                cv.px[y][x] = edge
                continue
            nx, ny = (x + 0.5 - cx) / rx, (y + 0.5 - cy) / ry
            d2 = nx * nx + ny * ny
            nz = math.sqrt(max(0.0, 1 - min(d2, 1.0)))
            lit = (nx * lx + ny * ly) * -1.0 * 0.6 + nz * 0.55  # 1 facing the light, -1 away
            lit = lit * 1.25
            t = (BAYER[y % 4][x % 4] + 0.5) / 16
            if hi_size and d2 < hi_size * hi_size * 1.0 and (nx * lx + ny * ly) < -0.1 and lit > 0.55:
                cv.px[y][x] = hi
            elif lit > soft:
                cv.px[y][x] = base
            elif lit > -soft:
                cv.px[y][x] = base if (x + y) % 2 == 0 else shade
            else:
                cv.px[y][x] = shade
    return b


def flat(cv, mask, fill=1, edge=3):
    """A flat part with an outline (horns, claws, plates)."""
    b = mask.bits() if isinstance(mask, Mask) else mask
    inner = erode(b)
    for y in range(cv.n):
        for x in range(cv.n):
            if b[y][x]:
                cv.px[y][x] = edge if (edge is not None and not inner[y][x]) else fill
    return b


def stamp(cv, art, x, y, key=None, flip=False):
    """Places an ASCII pixel stamp with its top left corner at (x, y).  '.' leaves the pixel alone, '0'..'3' are palette indices, other characters
    are looked up in key (a dict char -> index)."""
    rows = art.strip("\n").split("\n")
    if flip:
        rows = [r[::-1] for r in rows]
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch == ".":
                continue
            c = int(ch) if ch.isdigit() else (key or {})[ch]
            cv.dot(x + i, y + j, c)


# Eyes, 5 pixels wide and 3 or 4 high, drawn for the creature's left eye as seen by the viewer (use flip=True for the other).  0 is white, 3 black.
EYES = {
    "angry": "33333\n.3003\n..333",
    "sly": "33333\n.0033\n..33.",
    "round": ".333.\n30033\n3003.\n.33..",
    "tired": "33333\n30033\n.3330",
    "slit": ".3330\n30330\n.333.",
    "hollow": ".333.\n33333\n33333\n.333.",
    "dot": ".33.\n3003\n.33.",
}


def eye(cv, x, y, kind="angry", flip=False):
    stamp(cv, EYES[kind], x, y, flip=flip)


def thorn(cv, x, y, dx, dy, length, width=3, core=2):
    """A tapering spike from (x, y) pointing along the unit-ish direction (dx, dy): black outline, `core` inside."""
    n = max(abs(dx), abs(dy)) or 1
    ux, uy = dx / n, dy / n
    px, py = -uy, ux
    for j in range(length):
        w = max(0.0, width * (1 - j / max(length, 1)))
        for k in range(-int(w // 1), int(w // 1) + 1):
            xx, yy = round(x + ux * j + px * k * 0.5), round(y + uy * j + py * k * 0.5)
            edge = abs(k) >= int(w // 1) and w >= 1
            cv.dot(xx, yy, 3 if edge or w < 1 else core)
    cv.dot(round(x + ux * length), round(y + uy * length), 3)


def claws(cv, x, y, d, count=3, gap=2, length=2):
    for k in range(count):
        cx = x + (k - (count - 1) / 2) * gap
        for j in range(length):
            cv.dot(round(cx + d * j * 0.5 * (k - (count - 1) / 2)), y + j, 0)
        cv.dot(round(cx + d * length * 0.5 * (k - (count - 1) / 2)), y + length, 3)


def fangs(cv, x, y, count=2, gap=3, length=2):
    for k in range(count):
        for j in range(length):
            cv.dot(x + k * gap, y + j, 0)
        cv.dot(x + k * gap, y + length, 3)


def tube(cv, pts, w0, w1, fill=1, shade=2, edge=3, n=60):
    """A tapered limb or tail along the spline through pts, outlined, shaded on its lower right side."""
    m = Mask(cv.n).curve(lambda s: spline(pts, s), w0, w1, n=n)
    b = m.bits()
    inner = erode(b)
    for y in range(cv.n):
        for x in range(cv.n):
            if not b[y][x]:
                continue
            if not inner[y][x]:
                cv.px[y][x] = edge
            else:
                # shade the pixels whose upper left neighbour is outside the part's core (the underside is the lower right)
                under = (y + 1 < cv.n and x + 1 < cv.n and not inner[y + 1][x + 1]) or (y + 1 < cv.n and not inner[y + 1][x])
                cv.px[y][x] = shade if under and (x + y) % 2 == 0 else (shade if under and w1 > 3 else fill)
    return b


def smooth(pts, closed=True, per=10):
    """Points of a Catmull-Rom curve through pts (a closed loop by default), for Mask.poly: a smooth outline from a few hand placed points."""
    n = len(pts)
    out = []
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0, p1, p2, p3 = (pts[(i - 1) % n], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]) if closed else (pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, n - 1)])
        for k in range(per):
            u = k / per
            out.append(tuple(0.5 * ((2 * p1[c]) + (-p0[c] + p2[c]) * u + (2 * p0[c] - 5 * p1[c] + 4 * p2[c] - p3[c]) * u * u + (-p0[c] + 3 * p1[c] - 3 * p2[c] + p3[c]) * u ** 3)
                             for c in (0, 1)))
    return out


def shape(*loops):
    """A Mask from closed smooth loops of points (all united)."""
    m = Mask(F)
    for lp in loops:
        m.poly(smooth(lp))
    return m


def part(cv, mask, depth=3, hi=True, fill=1, shade=2, edge=3, dx=1, dy=1):
    """Paints a part with the look of the vanilla pictures: the fill, a one pixel black outline, a shade band on the sides facing away from the light
    (lower right, `depth` pixels deep, solid for the first depth - 1 and a checker on the last row) and a white glint on the upper left rim of large
    parts.  Returns the bits of the part so details can be clipped to it."""
    b = mask.bits() if isinstance(mask, Mask) else mask
    n = len(b)
    inner = erode(b)
    for y in range(n):
        for x in range(n):
            if not b[y][x]:
                continue
            if edge is not None and not inner[y][x]:
                cv.px[y][x] = edge
                continue
            cv.px[y][x] = fill
            if shade is None:
                continue
            # distance to the outside walking toward the lower right
            d = None
            for k in range(1, depth + 1):
                xx, yy = x + dx * k, y + dy * k
                if not (0 <= xx < n and 0 <= yy < n) or not b[yy][xx]:
                    d = k
                    break
            if d is not None:
                if d < depth or (x + y) % 2 == 0:
                    cv.px[y][x] = shade
    if hi:
        # a glint: the first inner pixels met when walking along the upper left rim of the part's top
        ys = [y for y in range(n) if any(inner[y])]
        if ys:
            y0 = min(ys) + 1
            xs = [x for x in range(n) if inner[y0][x]]
            if len(xs) > 3:
                x0 = xs[0] + 1
                if cv.px[y0][x0] == fill:
                    cv.px[y0][x0] = 0
                    if cv.px[y0][x0 + 1] == fill and len(xs) > 6:
                        cv.px[y0][x0 + 1] = 0
    return b
