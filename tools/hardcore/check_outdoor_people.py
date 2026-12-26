#!/usr/bin/env python3
"""Outdoor maps load one fixed list of people per map group (data/maps/area_outdoor_sprites.asm), not the map's own objects.
A person who is not on the list is drawn with somebody else's tiles, usually the player's.  This fails when that would happen."""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def read(p):
    return open(os.path.join(ROOT, p)).read()


def main():
    lists = {}
    cur = None
    for line in read("data/maps/area_outdoor_sprites.asm").splitlines():
        if line.endswith("GroupSprites:"):
            cur = line[:-len("GroupSprites:")]
            lists[cur] = set()
        elif cur and line.strip().startswith("db "):
            lists[cur].add(line.split()[1])
    group = None
    bad = []
    for line in read("data/maps/area_map_lists.asm").splitlines():
        m = re.match(r"MapGroup_(\w+):", line)
        if m:
            group = m.group(1)
        m = re.match(r"\tmap (\w+), \w+, (TOWN|ROUTE),", line)
        if not m:
            continue
        name = m.group(1)
        for sprite in re.findall(r"object_event[^\n]*?(SPRITE_[A-Z0-9_]+)", read(f"maps/gen/{name}.asm")):
            if sprite not in lists.get(group, set()) and sprite != "SPRITE_CORPSE":
                bad.append((group, name, sprite))
    for g, n, s in bad:
        print(f"{g} {n}: {s} is not in the outdoor list")
    print(f"outdoor people: {len(bad)} not loaded on {len(set(n for _, n, _ in bad))} maps")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
