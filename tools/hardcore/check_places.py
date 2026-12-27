#!/usr/bin/env python3
"""No pointless places.  A generated map that leads nowhere else (every door goes back to the same map) has to be worth walking into:
somebody to fight, a shop, a nurse, a present, or a scene that changes the story.  A loose item or a person who only talks is not
enough.  The few rooms that are there to be read are named below, each with the number of things that must be readable in it.
Run after gen_areas.py."""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LORE_ROOMS = {"LotusBedroom": 5}  # where the game ends

JOBS = {
    "fight": r"OBJECTTYPE_TRAINER|\bloadtrainer\b|\bloadwildmon\b",
    "shop": r"\bpokemart\b",
    "heal": r"PokecenterNurseScript|\bHealParty\b",
    "gift": r"\bgiveitem\b|verbosegive|\bgivepoke\b|\bgiveegg\b|\bgivemoney\b",
    "scene": r"\bsetevent\b|\bsetflag\b|\bsetscene\b|\bspecial (?!FadeOut|FadeIn|WaitSFX|RestartMapMusic)",
}


def connections():
    """Roads that turn are stitched to their neighbours by map connections, not doors."""
    out, name = {}, None
    for line in open(os.path.join(ROOT, "data", "maps", "area_data.asm")):
        m = re.match(r"\s*map_attributes (\w+),", line)
        if m:
            name = m.group(1)
            continue
        m = re.match(r"\s*connection \w+, \w+, (\w+),", line)
        if m and name:
            out.setdefault(name, set()).add(m.group(1))
    return out


def places():
    links = connections()
    for path in sorted(glob.glob(os.path.join(ROOT, "maps", "gen", "*.asm"))):
        name = os.path.basename(path)[:-4]
        src = open(path).read()
        exits = set(re.findall(r"^\s*warp_event\s+\d+,\s*\d+,\s*(\w+),", src, re.M))
        exits |= set(re.findall(r"^\s*warp(?:facing [A-Z]+,)?\s+([A-Z]\w+),", src, re.M))
        exits |= links.get(name, set())
        jobs = sorted(j for j, rx in JOBS.items() if re.search(rx, src))
        reads = len(re.findall(r"^\s*bg_event\s+\d+,\s*\d+,\s*BGEVENT_(?!ITEM)", src, re.M))
        yield name, exits, jobs, reads


def main():
    bad, ends = [], 0
    for name, exits, jobs, reads in places():
        if len(exits) > 1:
            continue
        ends += 1
        if name in LORE_ROOMS:
            if reads < LORE_ROOMS[name]:
                bad.append(f"{name}: a room to read with only {reads} things to read")
        elif not jobs:
            bad.append(f"{name}: a dead end with nothing to do in it")
    for line in bad:
        print(line)
    print(f"{ends} dead ends, {len(bad)} of them pointless")
    print("FAIL" if bad else "PASS")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
