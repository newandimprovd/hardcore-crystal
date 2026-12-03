#!/usr/bin/env python3
"""Parses Pokemon Showdown's data/moves.ts (plus the data/mods/gen8/moves.ts overrides) into engine/showdown_moves.json for every move.

The two source files are fetched from raw.githubusercontent.com/smogon/pokemon-showdown/master by `showdown_moves.py --fetch`
(cached in /home/claude/scratch/showdown).  The json is keyed by Showdown id (our move names map by lower-casing and removing underscores, because the 39 replaced moves reuse the slot numbers of
vanilla moves).  It holds only numbers: accuracy (0 = never misses), power, pp (the base pp the game shows, not the
8/5 rounded maximum), priority, type, category, the secondary effect chance (0 if none) and the Showdown id.  Showdown's data is MIT licensed.

usage: showdown_moves.py [--fetch]
"""
import json
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = "/home/claude/scratch/showdown"
BASE = "https://raw.githubusercontent.com/smogon/pokemon-showdown/master/"
FILES = {"base": "data/moves.ts", "gen8": "data/mods/gen8/moves.ts"}


def fetch():
    os.makedirs(CACHE, exist_ok=True)
    for k, f in FILES.items():
        with urllib.request.urlopen(BASE + f, timeout=60) as r:
            open(f"{CACHE}/{k}_moves.ts", "wb").write(r.read())


def blocks(text):
    """{id: {field: raw value}} for the top level fields (two tabs) and the chance of a secondary block."""
    out = {}
    cur = None
    sec = False
    for ln in text.splitlines():
        m = re.match(r"^\t(\w+): \{$", ln)
        if m:
            cur = out.setdefault(m[1], {})
            sec = False
            continue
        if cur is None:
            continue
        m = re.match(r"^\t\t(\w+): (.*?),?$", ln)
        if m and not ln.startswith("\t\t\t"):
            k, v = m[1], m[2]
            if k == "secondary":
                sec = v.endswith("{")
                if not sec:
                    cur["secondary"] = v
                else:
                    cur["secondary"] = "{"
                continue
            cur[k] = v
            sec = False
            continue
        m = re.match(r"^\t\t\tchance: (\d+),?$", ln)
        if m and cur.get("secondary") == "{":
            cur["chance"] = int(m[1])
    return out


def val(v):
    if v is None:
        return None
    v = v.strip().strip('"').strip("'")
    if v == "true":
        return 0
    try:
        return int(v)
    except ValueError:
        return v


def build():
    base = blocks(open(f"{CACHE}/base_moves.ts").read())
    gen8 = blocks(open(f"{CACHE}/gen8_moves.ts").read())
    out = {}
    for mid, b in base.items():
        b = dict(b)
        for k, v in gen8.get(mid, {}).items():
            b[k] = v
        num = val(b.get("num"))
        if not isinstance(num, int) or num < 1 or b.get("name") is None:
            continue
        chance = b.get("chance", 0)
        if b.get("secondary") in ("null", None):
            chance = 0
        out[mid] = dict(num=num, id=mid, name=val(b["name"]), acc=val(b["accuracy"]), power=val(b["basePower"]), pp=val(b["pp"]),
                        prio=val(b["priority"]), type=val(b["type"]), cat=val(b["category"]), chance=chance)
    return out


if __name__ == "__main__":
    if "--fetch" in sys.argv or not os.path.exists(f"{CACHE}/base_moves.ts"):
        fetch()
    d = build()
    json.dump({k: d[k] for k in sorted(d)}, open(os.path.join(HERE, "showdown_moves.json"), "w"), separators=(",", ":"))
    print("wrote", len(d), "moves")
