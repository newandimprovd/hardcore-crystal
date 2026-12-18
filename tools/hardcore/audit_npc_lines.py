#!/usr/bin/env python3
"""Audit of what the talkable people and signs of the generated maps say: how many there are, how many different lines, which lines are spoken by more than
one object, and (by a word list of the naturalized world of each area) how many mention the area's own world.
usage: audit_npc_lines.py [--dups N]   (prints the N most repeated lines)"""
import collections
import glob
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
AREAS = ("Tithe", "Grove", "Axiom", "Lotus", "Dis", "Purg")
WORLD = {
    "Tithe": r"zone|lowtown|midtown|parish|overlap|from before|from after|the glass|turn\b|old build|cathar|luther|hours",
    "Grove": r"valley|valleys|wheel|long dusk|first fire|late fire|sitter|tithe folk|stone|season|commune",
    "Axiom": r"union time|skew|legacy|prospective|grade [abcd]|the farm|disposition|mayor|ticket|state",
    "Lotus": r"season|long weekend|wing|baths|grand hotel|marina|check(ed|ing)? out|forgotten|villa|ferry",
    "Dis": r"stillness|queue|registry|the ice|sleeper|treachery|3 ?pm|three o.clock|ledger",
    "Purg": r"stair|terrace|climb|cornice|ledge|shade",
}


def texts(path):
    """label -> the text of one text block ("text/line/para/cont/done" strings joined)."""
    out = {}
    cur = None
    for line in open(path, errors="ignore"):
        m = re.match(r"^(\w+)::?\s*$", line)
        if m:
            cur = m[1]
            out.setdefault(cur, [])
            continue
        if cur is not None:
            m = re.match(r'^\s+(?:text|line|para|cont|next|page)\s+"(.*)"', line)
            if m:
                out[cur].append(m[1])
    return {k: " ".join(v) for k, v in out.items() if v}


def scripts(path):
    """label -> text labels it shows."""
    out = {}
    cur = None
    for line in open(path, errors="ignore"):
        m = re.match(r"^(\w+)::?\s*$", line)
        if m:
            cur = m[1]
            out[cur] = []
            continue
        if cur is not None:
            m = re.match(r"^\s+(?:writetext|jumptext|jumptextfaceplayer|jumpopenedtext)\s+(\w+)", line)
            if m:
                out[cur].append(m[1])
    return out


def main():
    dups = 10
    if "--dups" in sys.argv:
        dups = int(sys.argv[sys.argv.index("--dups") + 1])
    per = collections.defaultdict(lambda: {"talk": 0, "sign": 0, "lines": collections.Counter(), "world": 0, "objs": []})
    for path in sorted(glob.glob(os.path.join(ROOT, "maps/gen/*.asm"))):
        name = os.path.basename(path)[:-4]
        area = next((a for a in AREAS if name.startswith(a)), None)
        if not area:
            continue
        tx = texts(path)
        sc = scripts(path)
        src = open(path, errors="ignore").read()
        for m in re.finditer(r"object_event\s+[^\n]*OBJECTTYPE_SCRIPT,\s*\d+,\s*(\w+),", src):
            lab = m[1]
            ts = [tx[t] for t in sc.get(lab, []) if t in tx]
            if not ts:
                continue
            per[area]["talk"] += 1
            for t in ts:
                per[area]["lines"][t] += 1
            if any(re.search(WORLD[area], t, re.I) for t in ts):
                per[area]["world"] += 1
        for m in re.finditer(r"bg_event\s+\d+,\s*\d+,\s*BGEVENT_READ,\s*(\w+)", src):
            lab = m[1]
            ts = [tx[t] for t in sc.get(lab, []) if t in tx]
            if not ts:
                continue
            per[area]["sign"] += 1
            for t in ts:
                per[area]["lines"][t] += 1
    tot = collections.Counter()
    for a in AREAS:
        d = per[a]
        n = d["talk"] + d["sign"]
        distinct = len(d["lines"])
        repeated = sum(c for c in d["lines"].values() if c > 1)
        print(f"{a:6} talkers {d['talk']:4}  signs {d['sign']:4}  distinct texts {distinct:4}  texts used more than once: {repeated:4}  people mentioning their world: {d['world']}")
        tot.update({"talk": d["talk"], "sign": d["sign"], "distinct": distinct, "repeated": repeated, "world": d["world"]})
    print("TOTAL", dict(tot))
    # the kill-tier boxes (areas/world.py): every script that calls HC_WorldTier says one more thing at 50 kills and after the tidal wave
    tiered = sum(open(f).read().count("callasm HC_WorldTier") for f in glob.glob(os.path.join(ROOT, "maps/gen/*.asm")))
    print(f"scripts with a kill-tier second box: {tiered}")
    allc = collections.Counter()
    for a in AREAS:
        allc.update(per[a]["lines"])
    for t, c in allc.most_common(dups):
        if c > 1:
            print(c, "x", t[:110])


if __name__ == "__main__":
    main()
