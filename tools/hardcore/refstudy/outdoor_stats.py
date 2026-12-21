"""Part of reference study 2 (docs/REFERENCE_STUDY_2.md).
Usage: python3 tools/hardcore/refstudy/outdoor_stats.py   (needs a read only clone of pret/pokecrystal, path in VANILLA_MAPS or /home/claude/scratch/pret-vanilla/maps)
Finds every Crystal-format map in vanilla, Ambrosia, crystal16-bit and Digimon Crystal by structure (mapscan.py), marks the ones whose block layout is not in vanilla,
and prints per environment counts, outdoor map shape (size, exits), population (objects, trainers, talkers, movement), scripted trigger tiles and trainer sight range.
Validated on vanilla: 386 of 388 maps found, every record's blocks equal a vanilla map file, zero false hits. Object and warp coordinates are tiles (2 per block)."""
import glob, os, statistics as st
from collections import Counter
from mapscan import parse, events
from maprender import find_headers
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
VAN = os.environ.get("VANILLA_MAPS", "/home/claude/scratch/pret-vanilla/maps")
BLK = [open(p, "rb").read() for p in glob.glob(VAN + "/*.blk")]
ENV = {1: "town", 2: "route", 3: "indoor", 4: "cave", 5: "env5", 6: "gate", 7: "dungeon"}
ROMS = [("vanilla", "Pokemon - Crystal Version (USA, Europe) (Rev 1).gbc"), ("ambrosia", "research/roms/ambrosia-v3.2.0.gbc"),
        ("c16", "crystal16-bit.gbc"), ("digicrys", "research/roms/digicrys_11-2-2024.gbc")]
def maps(path):
    rom = open(os.path.join(ROOT, path), "rb").read(); recs = list(parse(rom).values()); hdr = find_headers(rom, recs)
    for m in recs:
        m["env"] = hdr[m["addr"]][0]["env"]; m["new"] = rom[m["blk"]:m["blk"] + m["h"] * m["w"]] not in BLK
    return rom, recs
def outdoor(rom, ms):
    rows = []
    for m in ms:
        warps, objs = events(rom, m); t = Counter(o[7] & 15 for o in objs); mv = Counter(o[3] for o in objs)
        rows.append(dict(m=m, n=len(objs), tr=t[2], item=t[1], talk=t[0], still=sum(v for k, v in mv.items() if k == 1 or 6 <= k <= 9),
                         move=sum(v for k, v in mv.items() if k in (2, 3, 4, 5, 10)), beyond=sum(v for k, v in mv.items() if k > 36),
                         sprites=len({o[0] for o in objs}), sight=[o[8] for o in objs if o[7] & 15 == 2]))
    return rows
for name, path in ROMS:
    rom, recs = maps(path)
    print(f"== {name}: {len(recs)} maps found, {sum(m['new'] for m in recs)} layouts not in vanilla, blocks {sum(m['h'] * m['w'] for m in recs)}")
    print("   by environment (count, new):", {ENV.get(e, e): (sum(1 for m in recs if m['env'] == e), sum(1 for m in recs if m['env'] == e and m['new'])) for e in sorted({m['env'] for m in recs})})
    for env, tag in ((1, "towns"), (2, "routes")):
        ms = [m for m in recs if m["env"] == env and (m["new"] or name == "vanilla")]
        if not ms: continue
        rows = outdoor(rom, ms); a = [r["m"]["h"] * r["m"]["w"] for r in rows]; n = sum(r["n"] for r in rows); N = len(rows)
        ew = sum(1 for r in rows if r["m"]["cf"] & 3); ns = sum(1 for r in rows if r["m"]["cf"] & 12); x3 = sum(1 for r in rows if bin(r["m"]["cf"]).count("1") >= 3)
        sight = [s for r in rows for s in r["sight"]]; trig = [r["m"]["coords"] for r in rows]
        print(f"   {tag}: {N} maps, median {st.median(a):.0f} blocks, E/W exit {100 * ew // N}%, N/S exit {100 * ns // N}%, 3+ exits {x3}; objects {n / N:.1f} per map ({100 * n / sum(a):.1f} per 100 blocks), trainers {sum(r['tr'] for r in rows) / N:.1f}, talkers {sum(r['talk'] for r in rows) / N:.1f}, item balls {sum(r['item'] for r in rows) / N:.1f}")
        print(f"      standing {100 * sum(r['still'] for r in rows) // max(n, 1)}%, moving {100 * sum(r['move'] for r in rows) // max(n, 1)}%, movement codes beyond vanilla's 36 {100 * sum(r['beyond'] for r in rows) // max(n, 1)}%; distinct sprites per map {sum(r['sprites'] for r in rows) / N:.1f}; scripted trigger tiles {sum(trig) / N:.2f} per map, maps with one {100 * sum(1 for x in trig if x) // N}%; trainer sight range mean {sum(sight) / max(len(sight), 1):.1f}")
