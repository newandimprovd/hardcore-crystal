"""Menace pass (alpha 3.4): a fourth stage grown from the picture of the form before it, the way a line really evolves.

A hand drawn vanilla picture is more polished than anything the 3D generator draws, and a line keeps its design when its last form is the form before it
grown larger and meaner.  This module takes the index frames of a vanilla (or generated) picture and adds what the user asked for in the fourth stages,
bigger and more menacing, as pixel art on the real silhouette: a crest of thorns along the top of the body, spurs on the shoulders (the outer edges),
and a darker, harder palette (the palette is changed by gen.py, see lineage).  Positions are taken from the base frame and applied to every frame, so the
tiles that do not move stay identical and the animation keeps its tile budget.

All functions work on lists of 2D numpy arrays of palette indices (0 white, 1 body, 2 accent, 3 black) and return new lists."""
import numpy as np


def top_profile(f):
    """y of the first non-background pixel of every column (or None)."""
    prof = []
    for x in range(f.shape[1]):
        ys = np.where(f[:, x] != 0)[0]
        prof.append(int(ys.min()) if len(ys) else None)
    return prof


def side_profile(f, right):
    """x of the outermost non-background pixel of every row (or None)."""
    prof = []
    for y in range(f.shape[0]):
        xs = np.where(f[y] != 0)[0]
        prof.append((int(xs.max()) if right else int(xs.min())) if len(xs) else None)
    return prof


def thorn(f, x, y, h, dx=0, dy=-1, core=2):
    """A tapering thorn with its base at (x, y) pointing along (dx, dy), black with an accent core, h pixels long."""
    H, W = f.shape
    for j in range(h):
        hw = 1 if j < max(1, h - 2) else 0
        for k in range(-hw, hw + 1):
            if dy != 0:
                px, py = x + k + int(round(dx * j * 0.5)), y + dy * (j + 1)
            else:
                px, py = x + dx * (j + 1), y + k + int(round(dy * j * 0.5))
            if 0 <= px < W and 0 <= py < H and f[py, px] == 0:
                f[py, px] = 3 if (abs(k) == hw and hw > 0) or hw == 0 else core
    return f


def crest(frames, step=5, size=4, lo=None, hi=None, jitter=(0, 1, 0, -1, 1)):
    """Thorns along the top contour of the base frame.  step: pixels between thorns, size: thorn length in pixels."""
    base = frames[0]
    prof = top_profile(base)
    xs = [x for x, y in enumerate(prof) if y is not None]
    if not xs:
        return frames
    x0, x1 = (lo if lo is not None else xs[0] + 2), (hi if hi is not None else xs[-1] - 1)
    cols = list(range(x0, x1 + 1, step))
    out = []
    for f in frames:
        g = f.copy()
        pf = top_profile(g)
        for i, x in enumerate(cols):
            if x < 0 or x >= g.shape[1] or pf[x] is None:
                continue
            # lean away from the middle of the picture so the crest fans out
            lean = -1 if x < g.shape[1] * 0.4 else (1 if x > g.shape[1] * 0.6 else 0)
            h = size + jitter[i % len(jitter)]
            thorn(g, x, pf[x], h, dx=lean)
        out.append(g)
    return out


def spurs(frames, size=4, rows=(0.45, 0.62)):
    """Spurs on the left and right edges of the body at the given relative heights of the picture content."""
    base = frames[0]
    ys = np.where((base != 0).any(1))[0]
    top, bot = ys.min(), ys.max()
    out = []
    for f in frames:
        g = f.copy()
        for rel in rows:
            y = int(top + (bot - top) * rel)
            for right in (False, True):
                prof = side_profile(g, right)
                if prof[y] is None:
                    continue
                thorn(g, prof[y], y, size, dx=1 if right else -1, dy=0 if False else -1)
        out.append(g)
    return out


def menace(frames, step=5, size=4, spur_rows=(0.5,)):
    """Crest and spurs together."""
    out = crest(frames, step=step, size=size)
    if spur_rows:
        out = spurs(out, size=size, rows=spur_rows)
    return out
