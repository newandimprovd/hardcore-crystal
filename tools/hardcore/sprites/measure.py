#!/usr/bin/env python3
"""Measures the vanilla Pokémon front pictures so the generator rules come from data (alpha 3.4 design study).

Reads the untouched pret checkout in /home/claude/pret_ref (the evolution chains and every front.png of the original 251) and prints,
per evolution stage of the original chains, the canvas size, the filled area, the bounding box, the palette index shares, the outline
share, the number of separate parts and the left right balance.  With --json it writes the per species table to the scratch folder so
the design document and the generator can read the same numbers.

usage: measure.py [--json]"""
import json
import os
import re
import statistics
import sys

from PIL import Image

REF = "/home/claude/pret_ref"
OUT = "/home/claude/scratch/vanilla_measure.json"


def species_names():
    names = []
    for ln in open(os.path.join(REF, "constants/pokemon_constants.asm")):
        m = re.match(r"\s*const (\w+)\s*;", ln)
        if m and m[1] not in ("NO_POKEMON", "EGG"):
            names.append(m[1])
        if m and m[1] == "CELEBI":
            break
    return names


def chains():
    """{species: next species} from the vanilla evolution data."""
    txt = open(os.path.join(REF, "data/pokemon/evos_attacks.asm")).read()
    nxt = {}
    cur = None
    for ln in txt.splitlines():
        m = re.match(r"(\w+)EvosAttacks:", ln)
        if m:
            cur = m[1].upper()
        m = re.match(r"\s*db EVOLVE_\w+,.*?,\s*(\w+)\s*$", ln)
        if m and cur:
            nxt.setdefault(cur, []).append(m[1])
    return nxt


def measure(name):
    folder = os.path.join(REF, "gfx/pokemon", name.lower())
    p = os.path.join(folder, "front.png")
    if not os.path.exists(p):
        return None
    im = Image.open(p)
    w = im.size[0]
    c = im.crop((0, 0, w, w)).convert("P")
    px = c.load()
    pts = [(x, y) for y in range(w) for x in range(w) if px[x, y] != 0]
    if not pts:
        return None
    xs = [q[0] for q in pts]
    ys = [q[1] for q in pts]
    bw, bh = max(xs) - min(xs) + 1, max(ys) - min(ys) + 1
    area = len(pts)
    idx = [0, 0, 0, 0]
    for q in pts:
        idx[min(px[q], 3)] += 1
    # outline share: darkest index pixels touching the background
    edge = 0
    for x, y in pts:
        if px[x, y] != 3:
            continue
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if nx < 0 or ny < 0 or nx >= w or ny >= w or px[nx, ny] == 0:
                edge += 1
                break
    # separate parts (4 connected, ignoring parts under 6 pixels)
    seen = set()
    parts = 0
    ptset = set(pts)
    for s in pts:
        if s in seen:
            continue
        stack = [s]
        seen.add(s)
        n = 0
        while stack:
            x, y = stack.pop()
            n += 1
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)):
                t = (x + dx, y + dy)
                if t in ptset and t not in seen:
                    seen.add(t)
                    stack.append(t)
        if n >= 6:
            parts += 1
    cx = sum(xs) / area
    left = sum(1 for q in pts if q[0] < min(xs) + bw / 2)
    return {"name": name, "canvas": w, "area": area, "bw": bw, "bh": bh, "bottom": max(ys), "fill_box": round(area / (bw * bh), 3),
            "fill_canvas": round(area / (w * w), 3), "i1": round(idx[1] / area, 3), "i2": round(idx[2] / area, 3), "i3": round(idx[3] / area, 3),
            "outline": round(edge / area, 3), "parts": parts, "balance": round(left / area, 3), "cx": round(cx, 1)}


def main():
    rows = {}
    for n in species_names():
        m = measure(n)
        if m:
            rows[n] = m
    nxt = chains()
    prev = {}
    for a, bs in nxt.items():
        for b in bs:
            prev.setdefault(b, a)

    def stage(n):
        s = 1
        while n in prev:
            n = prev[n]
            s += 1
        return s

    def length(n):
        s = stage(n)
        while n in nxt:
            n = nxt[n][0]
            s += 1
        return s

    by = {}
    for n, m in rows.items():
        by.setdefault((length(n), stage(n)), []).append(m)
    print("original chains  (length of chain, stage)  species  median area  median canvas  fill of canvas  fill of box  outline  parts  black share")
    for k in sorted(by):
        v = by[k]
        print(k, len(v), round(statistics.median(m["area"] for m in v)), statistics.median(m["canvas"] for m in v),
              round(statistics.mean(m["fill_canvas"] for m in v), 3), round(statistics.mean(m["fill_box"] for m in v), 3),
              round(statistics.mean(m["outline"] for m in v), 3), round(statistics.mean(m["parts"] for m in v), 2),
              round(statistics.mean(m["i3"] for m in v), 3))
    # growth between neighbouring stages inside the original chains
    ratios = {}
    for a, bs in nxt.items():
        for b in bs[:1]:
            if a in rows and b in rows:
                key = (length(a), stage(a))
                ratios.setdefault(key, []).append(rows[b]["area"] / rows[a]["area"])
    print("growth of filled area from stage to the next, by chain length")
    for k in sorted(ratios):
        v = ratios[k]
        print(k, len(v), "median", round(statistics.median(v), 2), "mean", round(statistics.mean(v), 2), "min", round(min(v), 2), "max", round(max(v), 2),
              "share that grow", round(sum(1 for r in v if r > 1.0) / len(v), 2))
    cw = {}
    for a, bs in nxt.items():
        for b in bs[:1]:
            if a in rows and b in rows:
                cw.setdefault((rows[a]["canvas"], rows[b]["canvas"]), 0)
                cw[(rows[a]["canvas"], rows[b]["canvas"])] += 1
    print("canvas of a stage and of its evolution", dict(sorted(cw.items())))
    allv = list(rows.values())
    print("all", len(allv), "median area", round(statistics.median(m["area"] for m in allv)), "p10", sorted(m["area"] for m in allv)[len(allv) // 10],
          "p90", sorted(m["area"] for m in allv)[9 * len(allv) // 10], "max", max(m["area"] for m in allv))
    print("bottom row of content (canvas 56)", statistics.median(m["bottom"] for m in allv if m["canvas"] == 56),
          " bottom for canvas 40", statistics.median(m["bottom"] for m in allv if m["canvas"] == 40))
    if "--json" in sys.argv:
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        json.dump({"rows": rows, "next": nxt}, open(OUT, "w"), indent=1)
        print("wrote", OUT)


if __name__ == "__main__":
    main()
