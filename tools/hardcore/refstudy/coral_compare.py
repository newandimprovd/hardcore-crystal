"""Part of the Coral study (docs/CORAL_STUDY.md). Prints the numbers in that document: the same town and route measures for vanilla Crystal,
the Coral demo and Hardcore Crystal.

usage: python3 tools/hardcore/refstudy/coral_compare.py     (needs pokecrystal11.gbc built for the Hardcore Crystal column)
Vanilla and Hardcore maps are found by mapscan.py. Coral maps come from coral_maps.py and only those linked to the start are counted.
"Standing" means movement code 1 or 6 to 9, "moving" means every other code except the field objects 12, 18 and 19. "Trigger scripts" are the distinct scripts
behind a map's coord events. Exits are edge connections only, gates and doors are warps and are not counted."""
import os
import statistics as st
from collections import Counter

from coral_maps import ROM_PATH, blocks, lz_length, off, reachable, world
from maprender import find_headers
from mapscan import parse

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))


def crystal(path):
    rom = open(os.path.join(ROOT, path), "rb").read()
    recs = list(parse(rom).values())
    hdr = find_headers(rom, recs)
    out = []
    for m in recs:
        if m["addr"] not in hdr:
            continue
        p = m["ev"] + 2
        lists = {}
        for key, size in (("warps", 5), ("coords", 8), ("bgs", 5), ("objs", 13)):
            n = rom[p]
            p += 1
            lists[key] = [rom[p + size * i:p + size * (i + 1)] for i in range(n)]
            p += size * n
        out.append(dict(env=hdr[m["addr"]][0]["env"], h=m["h"], w=m["w"], cf=m["cf"], objs=lists["objs"], bgs=lists["bgs"], warps=lists["warps"],
                        scripts={bytes(c[4:6]) for c in lists["coords"]}))
    return out


def coral():
    maps = world()
    keep = reachable(maps)
    return [dict(env=h["env"], h=h["h"], w=h["w"], cf=h["cf"], objs=h["ev"]["objs"], bgs=h["ev"]["bgs"], warps=h["ev"]["warps"],
                 scripts={bytes(c[3:5]) for c in h["ev"]["coords"]}) for k, h in maps.items() if k in keep]


def measure(ms, env, trainer_types):
    ms = [m for m in ms if m["env"] == env]
    n = len(ms)
    objs = [o for m in ms for o in m["objs"]]
    kind = Counter(o[7] & 15 for o in objs)
    move = Counter(o[3] for o in objs)
    standing = sum(v for k, v in move.items() if k == 1 or 6 <= k <= 9)
    field = move[12] + move[18] + move[19]
    pct = lambda x: f"{100 * x // max(n, 1)}%"
    return [("maps", n), ("median size in blocks", f"{st.median(m['h'] * m['w'] for m in ms):.0f}"),
            ("with an east or west edge exit", pct(sum(1 for m in ms if m["cf"] & 3))),
            ("with a north or south edge exit", pct(sum(1 for m in ms if m["cf"] & 12))),
            ("with 3 or more edge exits", sum(1 for m in ms if bin(m["cf"] & 15).count("1") >= 3)),
            ("warps (doors, stairs, gates)", f"{sum(len(m['warps']) for m in ms) / n:.1f}"),
            ("objects per map", f"{len(objs) / n:.1f}"), ("talkers per map", f"{kind[0] / n:.1f}"),
            ("trainers per map", f"{sum(kind[t] for t in trainer_types) / n:.1f}"),
            ("signs and hidden items per map", f"{sum(len(m['bgs']) for m in ms) / n:.1f}"),
            ("objects standing still", f"{100 * standing // max(len(objs), 1)}%"),
            ("objects that move", f"{100 * (len(objs) - standing - field) // max(len(objs), 1)}%"),
            ("distinct sprites per map", f"{sum(len({o[0] for o in m['objs']}) for m in ms) / n:.1f}"),
            ("trigger scripts per map", f"{sum(len(m['scripts']) for m in ms) / n:.2f}")]


if __name__ == "__main__":
    games = [("vanilla", crystal("Pokemon - Crystal Version (USA, Europe) (Rev 1).gbc"), (2,)), ("coral", coral(), (2, 3))]
    if os.path.exists(os.path.join(ROOT, "pokecrystal11.gbc")):
        games.append(("hardcore", crystal("pokecrystal11.gbc"), (2,)))
    for env, title in ((1, "TOWNS"), (2, "ROUTES")):
        rows = [measure(ms, env, t) for _, ms, t in games]
        print(f"\n{title:34s}" + "".join(f"{g[0]:>12s}" for g in games))
        for i, (label, _) in enumerate(rows[0]):
            print(f"{label:34s}" + "".join(f"{str(r[i][1]):>12s}" for r in rows))
    maps = world()
    keep = reachable(maps)
    print(f"\nCoral: {len(maps)} maps, {len(keep)} linked to the start, {sum(len(h['ev']['objs']) for h in maps.values())} objects, "
          f"{sum(len(h['ev']['warps']) for h in maps.values())} warps, {sum(len(h['conns']) for h in maps.values())} connections")
    seen = set()
    raw = packed = 0
    for h in maps.values():
        a = off(h["bb"], h["bp"])
        if a not in seen:
            seen.add(a)
            raw += len(blocks(h))
            packed += lz_length(a)
    print(f"Coral block data: {raw} bytes unpacked, {packed} compressed ({100 * packed // raw}%)")
    same = {}
    for k, h in maps.items():
        same.setdefault((h["h"], h["w"], blocks(h)), []).append(h)
    for g in same.values():
        if len(g) > 1 and g[0]["env"] in (1, 2):
            print("outdoor layout shared by maps " + ", ".join(f"{h['g']},{h['m']} ({len(h['ev']['objs'])} objects)" for h in g))
