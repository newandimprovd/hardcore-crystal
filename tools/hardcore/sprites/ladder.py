#!/usr/bin/env python3
"""The size ladder (alpha 3.4).  A creature should be bigger than the stage before it.

Measured on the 251 vanilla pictures (measure.py), the filled area of a stage grows about 1.4 times in the original chains and 92 to 100 percent of the
evolutions grow, but the largest vanilla picture covers 1936 of the 3136 pixels of its canvas.  The new forms have to fill the canvas to be menacing, so
a vanilla form of the same line that is already large leaves no room above it.  This script walks every line that has a new form from the top down, and
where a form covers more than 1/RATIO of the form after it, that form is shrunk by whole rows and columns of its picture to leave the room.

Shrinking removes rows and columns instead of blending pixels, so the outlines stay one pixel wide.  The rows and columns that go are the ones that
cost the least (a row that nearly repeats its neighbours), spread evenly through the picture and chosen once for all animation frames of the species,
so the animation still moves the same parts.  The front, the animation frames and the back picture of a vanilla species are always rebuilt from the
untouched pictures of the pret checkout, so running this twice gives the same result.  A generated form (stage 3 of a new line) takes its scale from
sizes.json in gen.py (a smaller silhouette fill) and is re-rendered by `gen.py all`.

usage: ladder.py bulk      makes the new forms plump enough (up to a cap) to reach the area their stage should have, writes sizes.json
       ladder.py plan      prints the ladder of every line and the scales it needs
       ladder.py apply     writes sizes.json and the shrunk vanilla pictures (then run gen.py all, then make)
       ladder.py check     prints the filled area of every stage of every line from the repo pictures and counts the steps that do not grow"""
import json
import math
import os
import shutil
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
REF = "/home/claude/pret_ref"
RATIO = 1.15         # the area of a stage over the area of the stage before it, at least (the vanilla median is 1.4, the smallest 1.0)
MIN_SCALE = 0.72     # no picture is shrunk below 72 percent of its size
SIZES = os.path.join(HERE, "sizes.json")


def lines():
    roster = json.load(open(os.path.join(ROOT, "tools/hardcore/roster/roster_out.json")))
    by = {}
    for x in roster:
        by.setdefault(x["line"], []).append(x)
    out = {}
    for ln, ms in by.items():
        ms.sort(key=lambda m: m["stage"])
        if any(m["new"] for m in ms):
            out[ln] = ms
    return out


TARGET = {3: 1450, 4: 1850}   # filled area the new forms are made plump enough to reach, if their own look allows it
BULK_CAP = {3: 1.3, 4: 1.4}   # beyond this a creature turns into a potato (tested on Kingpin at 1.4 and 1.8)


def load_sizes():
    return json.load(open(SIZES)) if os.path.exists(SIZES) else {}


def save_sizes(d):
    json.dump(d, open(SIZES, "w"), indent=1, sort_keys=True)


def front_area_of(name, bulk):
    sys.path.insert(0, HERE)
    import gen
    r = gen.make_rig(gen.RECIPES[name], name, bulk)
    r.ss = 3
    return int((r.render("front") != 0).sum())


def calibrate(name, stage):
    """Plumpness (radius multiplier up to BULK_CAP) that brings the front picture of `name` to TARGET[stage], and the area it reaches."""
    target, cap = TARGET[stage], BULK_CAP[stage]
    a1 = front_area_of(name, 1.0)
    if a1 >= target:
        return 1.0, a1
    ac = front_area_of(name, cap)
    if ac <= target:
        return cap, ac
    b = 1.0 + (cap - 1.0) * (target - a1) / (ac - a1)
    best = (abs(front_area_of(name, b) - target), b)
    a = front_area_of(name, b)
    for _ in range(2):
        if abs(a - target) <= 0.04 * target:
            break
        b = min(cap, max(1.0, b + (cap - 1.0) * (target - a) / max(ac - a1, 1)))
        a = front_area_of(name, b)
    return round(b, 3), a


def _calib_job(args):
    name, stage = args
    b, a = calibrate(name, stage)
    return name, b, a


def calibrate_all(names=None):
    from multiprocessing import Pool
    sys.path.insert(0, HERE)
    import gen
    import handart
    roster = {x["const"]: x for x in json.load(open(os.path.join(ROOT, "tools/hardcore/roster/roster_out.json")))}
    sizes = load_sizes()
    jobs = []
    for c, m in roster.items():
        if not m["new"] or (names and c not in names):
            continue
        rec = gen.RECIPES.get(c)
        p = os.path.join(ROOT, "gfx", "pokemon", c.lower(), "front.png")
        if gen.derived_parent(c):
            continue  # grown from the vanilla third stage, no plumpness to calibrate
        if rec is None or rec.get("import_front") or handart.is_hand(c):
            if os.path.exists(p):
                sizes.setdefault(c, {})["area"] = area_of(p) / (sizes.get(c, {}).get("scale", 1.0) ** 2)
            continue
        jobs.append((c, m["stage"]))
    with Pool(2) as pool:
        for c, b, a in pool.imap_unordered(_calib_job, jobs):
            sizes.setdefault(c, {}).update({"bulk": b, "area": a})
            print(c, "bulk", b, "area", a, flush=True)
            save_sizes(sizes)
    save_sizes(sizes)


def area_of(path):
    im = Image.open(path)
    w = im.size[0]
    return int((np.array(im.crop((0, 0, w, w)).convert("P")) != 0).sum())


def current_area(m):
    return area_of(os.path.join(ROOT, "gfx", "pokemon", m["const"].lower(), "front.png"))


def original_area(m):
    return area_of(os.path.join(REF, "gfx", "pokemon", m["const"].lower(), "front.png"))


def ladder(ms, areas):
    """Top down: the scale of each stage so that every stage has RATIO times the area of the one before it (when it can)."""
    n = len(ms)
    final = list(areas)
    scales = [1.0] * n
    for i in range(n - 2, -1, -1):
        limit = final[i + 1] / RATIO
        if areas[i] > limit:
            s = max(MIN_SCALE, math.sqrt(limit / areas[i]))
            scales[i] = round(s, 3)
        final[i] = areas[i] * scales[i] ** 2
    return scales, final


def plan():
    """{const: scale} for every member of every line with a new form, areas taken from the pictures the generators wrote at scale 1."""
    out = {}
    report = []
    for ln, ms in lines().items():
        areas = []
        for m in ms:
            if m["new"]:
                sizes = load_sizes()
                sys.path.insert(0, HERE)
                import gen
                par = gen.derived_parent(m["const"])
                a = int((gen.render_derived(par, m["const"], scaled=False)[0][0] != 0).sum()) if par else sizes.get(m["const"], {}).get("area")
                if a is None:
                    s0 = sizes.get(m["const"], {}).get("scale", 1.0)
                    a = current_area(m) / (s0 * s0)  # the picture on disk may already carry a scale
                areas.append(a)
            else:
                areas.append(original_area(m))
        scales, final = ladder(ms, areas)
        for m, s in zip(ms, scales):
            out[m["const"]] = s
        report.append((ln, [m["const"] for m in ms], [round(a) for a in areas], scales, [round(f) for f in final]))
    return out, report


# ------------------------------------------------------------------------------------------------ shrinking by rows and columns
def choose(cost_fn, lo, hi, d):
    """Picks d indices in [lo, hi), one per band of equal size, the cheapest of each band."""
    if d <= 0:
        return []
    picks = []
    span = (hi - lo) / d
    for k in range(d):
        a, b = lo + int(round(k * span)) + 1, lo + int(round((k + 1) * span)) - 1  # keep the outer rows of the picture
        a, b = max(a, lo + 1), min(b, hi - 2)
        if b < a:
            a = b = max(lo + 1, min(hi - 2, lo + int(round((k + 0.5) * span))))
        best = min(range(a, b + 1), key=lambda r: cost_fn(r))
        picks.append(best)
    return picks


def shrink(frames, s):
    """frames: list of 2D index arrays of one canvas size.  Returns the shrunk frames in the same canvas, ground line and centre kept."""
    W = frames[0].shape[1]
    H = frames[0].shape[0]
    union = np.zeros((H, W), bool)
    for f in frames:
        union |= f != 0
    ys, xs = np.where(union)
    top, bot, left, right = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    dy = int(round((1 - s) * (bot - top)))
    dx = int(round((1 - s) * (right - left)))

    def row_cost(r):
        c = 0.0
        for f in frames:
            a, b, m = f[r - 1], f[r + 1], f[r]
            c += float((a != b).sum()) + 0.5 * float(((m != a) & (m != b)).sum())
        return c

    def col_cost(cx):
        c = 0.0
        for f in frames:
            a, b, m = f[:, cx - 1], f[:, cx + 1], f[:, cx]
            c += float((a != b).sum()) + 0.5 * float(((m != a) & (m != b)).sum())
        return c

    rows = set(choose(row_cost, top, bot, dy))
    cols = set(choose(col_cost, left, right, dx))
    keep_r = [r for r in range(H) if r not in rows]
    keep_c = [c for c in range(W) if c not in cols]
    out = []
    f0 = frames[0]
    z0 = np.where((f0 != 0).any(1))[0].max() + 1
    zx0 = np.where((f0 != 0).any(0))[0]
    centre0 = (zx0.min() + zx0.max() + 1) / 2
    for f in frames:
        g = f[np.ix_(keep_r, keep_c)]
        canvas = np.zeros((H, W), f.dtype)
        # ground line: the lowest row of the base frame keeps its row, the horizontal centre of the base frame keeps its column
        nz = np.where((frames[0][np.ix_(keep_r, keep_c)] != 0).any(1))[0].max() + 1
        nx = np.where((frames[0][np.ix_(keep_r, keep_c)] != 0).any(0))[0]
        ncentre = (nx.min() + nx.max() + 1) / 2
        oy = z0 - nz
        ox = int(round(centre0 - ncentre))
        for yy in range(g.shape[0]):
            ty = yy + oy
            if not 0 <= ty < H:
                continue
            for xx in range(g.shape[1]):
                tx = xx + ox
                if 0 <= tx < W and g[yy, xx]:
                    canvas[ty, tx] = g[yy, xx]
        out.append(canvas)
    return out


def shrink_png(src, dst, s, frames_stacked=True):
    im = Image.open(src)
    W = im.size[0]
    k = im.size[1] // W if frames_stacked else 1
    arr = np.array(im)
    frames = [arr[i * W:(i + 1) * W] for i in range(k)]
    out = shrink(frames, s) if s < 0.999 else frames
    res = Image.new("P", im.size)
    res.putpalette(im.getpalette())
    res.putdata(np.concatenate(out, axis=0).astype(np.uint8).ravel().tolist())
    if "transparency" in im.info:
        res.info["transparency"] = im.info["transparency"]
    res.save(dst)


def apply():
    scales, report = plan()
    sizes = json.load(open(SIZES)) if os.path.exists(SIZES) else {}
    roster = {x["const"]: x for x in json.load(open(os.path.join(ROOT, "tools/hardcore/roster/roster_out.json")))}
    for c, s in scales.items():
        m = roster[c]
        if m["new"]:
            sizes.setdefault(c, {})["scale"] = s
            continue
        folder = os.path.join(ROOT, "gfx", "pokemon", c.lower())
        for name, stacked in (("front.png", True), ("back.png", False)):
            src = os.path.join(REF, "gfx", "pokemon", c.lower(), name)
            dst = os.path.join(folder, name)
            if s >= 0.999:
                if open(src, "rb").read() != open(dst, "rb").read():
                    shutil.copyfile(src, dst)
            else:
                shrink_png(src, dst, s, stacked)
    json.dump(sizes, open(SIZES, "w"), indent=1, sort_keys=True)
    return scales


def check():
    bad = 0
    tot = 0
    for ln, ms in lines().items():
        areas = [current_area(m) for m in ms]
        steps = [round(b / a, 2) for a, b in zip(areas, areas[1:])]
        tot += len(steps)
        bad += sum(1 for r in steps if r <= 1.0)
        print(ln.ljust(11), " ".join(str(a).rjust(5) for a in areas), "  ratios", steps)
    print("steps", tot, "that do not grow", bad)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "plan"
    if cmd == "plan":
        scales, report = plan()
        n = sum(1 for s in scales.values() if s < 0.999)
        for ln, names, areas, sc, fin in report:
            print(ln.ljust(11), areas, "scales", sc, "->", fin)
        vals = [s for s in scales.values() if s < 0.999]
        print("pictures to shrink", n, "of", len(scales), "smallest scale", min(vals) if vals else 1, "mean", round(sum(vals) / len(vals), 3) if vals else 1)
    elif cmd == "bulk":
        calibrate_all(set(a.upper() for a in sys.argv[2:]) or None)
    elif cmd == "apply":
        apply()
        print("done")
    elif cmd == "check":
        check()
