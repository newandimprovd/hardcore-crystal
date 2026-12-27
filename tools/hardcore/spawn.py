#!/usr/bin/env python3
"""usage: spawn.py MapName [spawn|street|grass|door:Name]  ->  "MAP_CONST X Y" from spawns.json (written by gen_areas.py).
spawn is the cell below the Pokecenter door, street a floor cell of the main street, grass a cell in the middle of the tall grass, door:Name the cell below the door into the first map whose name has Name in it."""
import json
import os
import re
import sys

t = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "spawns.json")))
e = t[sys.argv[1]]
mode = sys.argv[2] if len(sys.argv) > 2 else "spawn"
if mode.startswith("door:"):
    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "maps", "gen", sys.argv[1] + ".asm")).read()
    x, y = next((int(a), int(b) + 1) for a, b, dest in re.findall(r"warp_event\s+(\d+),\s*(\d+),\s*(\w+),", src) if mode[5:].upper() in dest)
else:
    x, y = e["grass"][:2] if mode == "grass" else e["street" if mode == "street" else "spawn"]
print(e["const"], x, y)
