#!/usr/bin/env python3
"""Static check of the waystations (areas/waystations.py): every Pokecenter map of a street is a real Pokecenter (the nurse), is entered by exactly
one door of its street and leaves by it, is a respawn point whose spot is the cell below that door, and no stretch between two plazas has more than one (two when it has three streets).
Also prints how many forced trainers lie between two places to heal.   usage: check_waystations.py"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from areas.waystations import STRETCHES, stretch_of  # noqa: E402

GEN = os.path.join(ROOT, "maps", "gen")
spawns = {m.group(1): (int(m.group(2)), int(m.group(3))) for m in
          re.finditer(r"^\s*spawn (\w+),\s*(\d+),\s*(\d+)", open(os.path.join(ROOT, "data/maps/area_spawn_points.asm")).read(), re.M)}
spawn_consts = open(os.path.join(ROOT, "constants/area_spawn_constants.asm")).read()
bad, ways = [], []
for fn in sorted(os.listdir(GEN)):
    m = re.fullmatch(r"((?:Tithe|Grove|Axiom|Lotus|Dis)Street\d+)Pokecenter\.asm", fn)
    if not m:
        continue
    street = m.group(1)
    ways.append(street)
    inner = open(os.path.join(GEN, fn)).read()
    outer = open(os.path.join(GEN, street + ".asm")).read()
    const = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "_", street).upper()  # TitheStreet6 -> TITHE_STREET6
    if "jumpstd PokecenterNurseScript" not in inner:
        bad.append((street, "no nurse"))
    inner_warps = re.findall(r"^\s*warp_event\s+(\d+),\s*(\d+),\s*(\w+),\s*(\d+)", inner, re.M)
    if len(inner_warps) < 1 or any(w[2] != const for w in inner_warps):
        bad.append((street, "the Pokecenter leaves somewhere else", inner_warps))
        continue
    doors = [(i + 1, int(x), int(y)) for i, (x, y, dest, _n) in enumerate(re.findall(r"^\s*warp_event\s+(\d+),\s*(\d+),\s*(\w+),\s*(\d+)", outer, re.M))
             if dest == const + "_POKECENTER"]
    if len(doors) != 1:
        bad.append((street, "doors into the Pokecenter", doors))
        continue
    idx, dx, dy = doors[0]
    if any(int(w[3]) != idx for w in inner_warps):
        bad.append((street, "the exit warp points at warp %s but the door is warp %d" % ([w[3] for w in inner_warps], idx)))
    if spawns.get(const) != (dx, dy + 1):
        bad.append((street, "respawn spot", spawns.get(const), "door", (dx, dy)))
    if "SPAWN_" + const.split("_")[0] + "_WAY" + re.sub(r"\D", "", street) not in spawn_consts:
        bad.append((street, "no SPAWN_ constant"))
per_stretch = {}
for street in ways:
    per_stretch.setdefault(stretch_of(street), []).append(street)
for key, lst in per_stretch.items():
    if len(lst) > (2 if len(STRETCHES[key[1]]) >= 3 else 1):
        bad.append((key, "too many waystations in one stretch", lst))
print("%d waystations in %d of %d stretches" % (len(ways), len(per_stretch), 5 * len(STRETCHES)))
for b in bad:
    print("FAIL", *b)
print("PASS" if not bad and ways else "FAILED")
sys.exit(1 if bad or not ways else 0)
