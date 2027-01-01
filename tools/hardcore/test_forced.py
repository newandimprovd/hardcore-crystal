#!/usr/bin/env python3
"""Model check of the forced bearers (areas/named.py forced=True): in every plaza that has a forced bearer, neither road out of the plaza
can be reached from the other without stepping on one of the trigger cells, and it can be reached once the trigger cells are walkable
(so the check itself is not vacuous). Roads leave a plaza on whichever sides its map connections say.

usage: test_forced.py            (reads the generated maps, needs no ROM)  Prints PASS or FAIL."""
import os
import re
import sys
from collections import deque

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from areamodel import World, WARPTILE  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(HERE))


def triggers(name):
    """Cells of the coord events that start a forced bearer's talk (script label ends in 'Trigger')."""
    out = set()
    path = os.path.join(ROOT, "maps/gen", f"{name}.asm")
    if not os.path.exists(path):
        return out  # a vanilla map
    for ln in open(path):
        m = re.match(r"\s*coord_event\s+(\d+),\s*(\d+),\s*-?\d+,\s*(\w+)Trigger\b", ln)
        if m:
            out.add((int(m[1]), int(m[2])))
    return out


def reach(w, mp, starts, avoid):
    seen = set(starts)
    q = deque(starts)
    while q:
        x, y = q.popleft()
        for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
            n = (x + dx, y + dy)
            if n in seen or n in avoid:
                continue
            if not w.walkable(mp, n[0], n[1]) or mp.cell(n[0], n[1]) in WARPTILE:
                continue  # a door tile warps at once, it is no way through
            seen.add(n)
            q.append(n)
    return seen


def main():
    w = World()
    bad = []
    found = 0
    for name, mp in w.maps.items():
        trig = triggers(name)
        if not trig:
            continue
        found += 1
        width, height = 2 * mp.w, 2 * mp.h
        edge = {"north": [(x, 0) for x in range(width)], "south": [(x, height - 1) for x in range(width)],
                "west": [(0, y) for y in range(height)], "east": [(width - 1, y) for y in range(height)]}
        sides = [d for d in mp.conns if any(w.walkable(mp, *c) for c in edge[d])]
        if len(sides) == 1 and "south" not in sides and any(w.walkable(mp, *c) for c in edge["south"]):
            sides = ["south"] + sides  # a city's first square is entered from its gate on the south, which is a door and not a connection
        if len(sides) != 2:
            print(f"FAIL {name}: expected a road in and a road out, found {sides}")
            bad.append(name)
            continue
        start = [c for c in edge[sides[0]] if w.walkable(mp, *c)]
        goal = set(edge[sides[1]])
        around = bool(goal & reach(w, mp, start, trig))
        through = bool(goal & reach(w, mp, start, set()))
        ok = through and not around
        print(("ok   " if ok else "FAIL ") + f"{name} ({sides[0]} to {sides[1]}): triggers {sorted(trig)[:3]}.. can be walked around: {around}, through: {through}")
        if not ok:
            bad.append(name)
    if not found:
        print("FAIL no forced bearer found")
        bad.append("none")
    print("PASS" if not bad else "FAIL " + ", ".join(bad))
    sys.exit(0 if not bad else 1)


if __name__ == "__main__":
    main()
