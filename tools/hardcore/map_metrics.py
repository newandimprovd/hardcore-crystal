#!/usr/bin/env python3
"""Map metrics of a pokecrystal tree (ours or a vanilla one): size, trainers, objects, warps and connections per map, grouped into routes, towns,
dungeons and interiors, plus the trainers met between two towns along connected route maps.
usage: map_metrics.py [ROOT] [--json OUT] [--maps]      (ROOT defaults to this repository)"""
import json
import os
import re
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
args = [a for a in sys.argv[1:] if not a.startswith("--")]
ROOT = args[0] if args else os.path.normpath(os.path.join(HERE, "..", ".."))


def read(p):
    try:
        return open(p, encoding="utf-8", errors="replace").read()
    except OSError:
        return ""


# --- sizes and attributes
size = {}
for f in ("constants/map_constants.asm", "constants/area_map_constants.asm"):
    for m in re.finditer(r"^\s*map_const (\w+),\s*(\d+),\s*(\d+)", read(os.path.join(ROOT, f)), re.M):
        size[m.group(1)] = (int(m.group(2)), int(m.group(3)))
label_of, conns = {}, defaultdict(list)
for f in ("data/maps/attributes.asm", "data/maps/area_data.asm"):
    cur = None
    for line in read(os.path.join(ROOT, f)).splitlines():
        m = re.match(r"\s*map_attributes (\w+), (\w+),", line)
        if m:
            cur = m.group(1)
            label_of[cur] = m.group(2)
            continue
        m = re.match(r"\s*connection (\w+), (\w+),", line)
        if m and cur:
            conns[cur].append(m.group(2))

# --- per map
maps = {}
for d in ("maps", "maps/gen"):
    p = os.path.join(ROOT, d)
    if not os.path.isdir(p):
        continue
    for fn in sorted(os.listdir(p)):
        if not fn.endswith(".asm"):
            continue
        lab = fn[:-4]
        if lab not in label_of:
            continue
        t = read(os.path.join(p, fn))
        ob = re.findall(r"^\s*object_event [^\n]*OBJECTTYPE_(\w+)", t, re.M)
        w, h = size.get(label_of[lab], (0, 0))
        maps[lab] = dict(w=w, h=h, trainers=ob.count("TRAINER"), items=ob.count("ITEMBALL"), objects=len(ob),
                         warps=len(re.findall(r"^\s*warp_event", t, re.M)), bgs=len(re.findall(r"^\s*bg_event", t, re.M)),
                         conns=len(conns[lab]))


def kind(lab):
    if re.search(r"^Route\d+$|Street\d+$|Bend[AB]\d+$|^TitheRoad$|^TitheJunction$", lab):
        return "route"
    if re.search(r"City$|Town$|Plaza\d+$", lab) and not re.search(r"Pokecenter|Mart|House|Gym|Gate", lab):
        return "town"
    if re.search(r"Cave|Tunnel|Mortar|IlexForest|Ruins|Tower|Path|Lair|Purg|Abyss|Cocytus|Chamber|Hall$|Ossuary", lab) and not re.search(r"Pokecenter|Gate$", lab):
        return "dungeon"
    return "interior"


for lab, m in maps.items():
    m["kind"] = kind(lab)

by = defaultdict(list)
for lab, m in maps.items():
    by[m["kind"]].append(m)
print("%-9s %5s %7s %8s %8s %9s %7s %6s %6s" % ("kind", "maps", "blocks", "trainers", "max tr.", "tr/100blk", "objects", "warps", "items"))
for k in ("route", "town", "dungeon", "interior"):
    L = by[k]
    if not L:
        continue
    n = len(L)
    blocks = sum(m["w"] * m["h"] for m in L)
    tr = sum(m["trainers"] for m in L)
    print("%-9s %5d %7.0f %8.2f %8d %9.2f %7.1f %6.1f %6.1f" % (k, n, blocks / n, tr / n, max(m["trainers"] for m in L), 100.0 * tr / max(1, blocks),
                                                              sum(m["objects"] for m in L) / n, sum(m["warps"] for m in L) / n, sum(m["items"] for m in L) / n))
print("trainers in total:", sum(m["trainers"] for m in maps.values()), "in", len(maps), "maps")

# --- trainers met between two towns: connected components of route maps (connections only)
seen, comps = set(), []
for lab in maps:
    if maps[lab]["kind"] != "route" or lab in seen:
        continue
    comp, stack = [], [lab]
    seen.add(lab)
    while stack:
        x = stack.pop()
        comp.append(x)
        for y in conns[x]:
            if y in maps and maps[y]["kind"] == "route" and y not in seen:
                seen.add(y)
                stack.append(y)
    comps.append(comp)
if comps:
    tr = sorted(sum(maps[x]["trainers"] for x in c) for c in comps)
    print("route chains between towns: %d chains, trainers per chain: min %d, median %d, mean %.1f, max %d; maps per chain mean %.1f" %
          (len(tr), tr[0], tr[len(tr) // 2], sum(tr) / len(tr), tr[-1], sum(len(c) for c in comps) / len(comps)))
if "--maps" in sys.argv:
    for lab, m in sorted(maps.items(), key=lambda kv: (kv[1]["kind"], kv[0])):
        print("%-9s %-24s %2dx%-2d tr %2d obj %2d warps %2d conns %d" % (m["kind"], lab, m["w"], m["h"], m["trainers"], m["objects"], m["warps"], m["conns"]))
if "--json" in sys.argv:
    out = sys.argv[sys.argv.index("--json") + 1]
    json.dump(maps, open(out, "w"), indent=1)
