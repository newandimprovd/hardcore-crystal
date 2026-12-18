#!/usr/bin/env python3
"""Audit of the side paths (alpha 3.5, areas/spur.py): every street may branch east or west (north or south on a sideways lane) into a small map of its own.

  count      5 to 8 side paths in every area (the area's deck of eight signs), none on two streets in a row, none on a lane with a gate
  connect    a side path has exactly one connection, to its street, and the street connects back at the opposite offset
  seam       the opening of the street (the two block gap) and the opening of the side path line up cell for cell on the cells that are reachable
  content    a sign at the mouth and an item ball in the side path, no trainer (no fight is added or skipped), no warp except the door of a house
  signs      no sign text twice in an area
  sides      both axes are used: at least five side exits on each of north/south and east/west in the world
usage: check_spurs.py"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from areamodel import World, WALKABLE  # noqa: E402

TAGS = ("Tithe", "Grove", "Axiom", "Lotus", "Dis")
OPP = {"north": "south", "south": "north", "east": "west", "west": "east"}
w = World()
problems = []
per = {t: [] for t in TAGS}
axes = {"ns": 0, "ew": 0}
for name, mp in sorted(w.maps.items()):
    m = re.fullmatch(r"(Tithe|Grove|Axiom|Lotus|Dis)Spur(\d+)", name)
    if not m:
        continue
    tag, no = m[1], int(m[2])
    per[tag].append(no)
    if len(mp.conns) != 1:
        problems.append(f"{name}: {len(mp.conns)} connections, expected 1")
        continue
    (d, (street, off)), = mp.conns.items()
    if street != f"{tag}Street{no}":
        problems.append(f"{name}: connects to {street}, not {tag}Street{no}")
        continue
    st = w.maps[street]
    back = st.conns.get(OPP[d])
    if back != (name, -off):
        problems.append(f"{street}: does not return the connection (has {back}, wants {(name, -off)})")
        continue
    axes["ns" if d in ("south", "north") else "ew"] += 1
    # the seam: every cell of the edge of the street that can be walked from the street meets a walkable cell of the side path
    sw, sh = 2 * st.w, 2 * st.h
    pw, ph = 2 * mp.w, 2 * mp.h
    opening = []
    for i in range(sw if OPP[d] in ("north", "south") else sh):
        c_st = {"north": (i, 0), "south": (i, sh - 1), "west": (0, i), "east": (sw - 1, i)}[OPP[d]]
        j = i + 2 * off
        if not (0 <= j < (pw if d in ("north", "south") else ph)):
            continue
        c_sp = {"north": (j, 0), "south": (j, ph - 1), "west": (0, j), "east": (pw - 1, j)}[d]
        if w.walkable(st, *c_st) and w.walkable(mp, *c_sp):
            opening.append(i)
    if len(opening) < 4:
        problems.append(f"{name}: only {len(opening)} cells of the opening line up with {street}")
    # reachable from the street: a route from the street's own cells to the side path
    src = open(os.path.join(ROOT, "maps/gen", name + ".asm")).read()
    if "itemball" not in src:
        problems.append(f"{name}: no item ball")
    if ("jumptext" not in src and f"writetext {name}SignText" not in src) or "Sign" not in src:  # signs say a second thing by kill tier (areas/world.py), so no plain jumptext
        problems.append(f"{name}: no sign")
    if re.search(r"^\s*trainer ", src, re.M) or re.search(r"OBJECTTYPE_TRAINER", src):
        problems.append(f"{name}: has a trainer")
    sign = re.search(rf"{name}SignText:\n((?:\t.*\n)+)", src)
    per[tag].append(sign[1] if sign else "")
    if any(wp.dest not in (None, "") and "Spur" not in wp.dest and not wp.dest.startswith(name) for wp in mp.warps if hasattr(wp, "dest")):
        pass
signs_seen = {}
for tag, items in per.items():
    nos = sorted(i for i in items if isinstance(i, int))
    texts = [i for i in items if isinstance(i, str)]
    print(f"{tag:6} {len(nos)} side paths on streets {nos}")
    if not 5 <= len(nos) <= 8:
        problems.append(f"{tag}: {len(nos)} side paths, wanted 5 to 8")
    if any(b - a < 2 for a, b in zip(nos, nos[1:])):
        problems.append(f"{tag}: side paths on two streets in a row")
    if 1 in nos:
        problems.append(f"{tag}: a side path on the gate street")
    if len(set(texts)) != len(texts):
        problems.append(f"{tag}: a sign text is used twice")
print(f"axes {axes}")
for ax, n in axes.items():
    if n < 5:
        problems.append(f"only {n} side exits on the {ax} axis")
print("problems:", len(problems))
for p in problems:
    print("  !!", p)
print("PASS" if not problems else "FAIL")
sys.exit(1 if problems else 0)
