#!/usr/bin/env python3
"""Viability fixes for the fourth stages (run once after audit_viability.py; safe to re-run, it only adds what is still missing).

1. Stat tweaks for the forms the audit flagged for a BST under 590 or for being slow and frail, and for Dandelion, whose two attacking
   stats were both 66.  Edited directly in data/pokemon/base_stats/*.asm and tools/hardcore/roster/roster_out.json (gen_roster.py is not rerun).
2. Coverage: every fourth stage gets level-up moves of enough off-STAB types in the category of its better attacking stat so that it has
   three coverage types (power 60 or more, accuracy 85 or more).  The moves are inserted at levels 70 to 74, before the level 75 signature
   moves, so a trainer's default moveset (the last four moves it has learned) keeps the signature moves and only loses the oldest one.
   Both data/pokemon/evos_attacks.asm and roster_out.json are updated.

usage: fix_viability.py            writes the changes and prints what it did
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import audit_viability as A  # noqa: E402

STATS = {  # const: new stats (hp atk def spd sat sdf), every total 600
    "HEADSMAN": [105, 204, 100, 71, 35, 85],
    "HOSPICE": [255, 6, 45, 18, 68, 208],
    "ALGORITHM": [123, 66, 93, 72, 148, 98],
    "SKYSCRAPER": [115, 79, 255, 14, 50, 87],
    "WEBWEAVER": [134, 159, 99, 66, 58, 84],
    "CARCINIZE": [99, 152, 174, 60, 39, 76],
    "DANDELION": [116, 56, 72, 150, 132, 74],
    "TITANFIST": [132, 175, 86, 66, 49, 92],
}
# which coverage types are worth the most, best first (what the type chart of this game rewards)
TYPE_ORDER = ["ICE", "GROUND", "FIGHTING", "FIRE", "ELECTRIC", "ROCK", "DARK", "FAIRY", "PSYCHIC_TYPE", "GHOST", "FLYING", "WATER", "GRASS",
              "STEEL", "DRAGON", "POISON", "BUG", "NORMAL"]
BAD_EFFECT = ("RECOIL", "CHARGE", "FLY", "DIG", "SKULL_BASH", "RAMPAGE", "SOLARBEAM", "HYPER_BEAM", "FUTURE_SIGHT", "FOCUS", "SELFDESTRUCT",
              "SUPER_FANG", "PETAL", "THRASH", "OUTRAGE", "TRAP", "DREAM_EATER")


def rd(p):
    return open(os.path.join(ROOT, p)).read()


def wr(p, s):
    open(os.path.join(ROOT, p), "w").write(s)


def slug_of(r):
    return r.get("slug") or re.sub(r"_", "", r["const"]).lower()


def label_of(const):
    return "".join(w.title() for w in const.split("_")) + "EvosAttacks"


def set_stats(roster, const, stats):
    r = next(x for x in roster if x["const"] == const)
    if r["stats"] == stats:
        return False
    old = r["stats"]
    path = f"data/pokemon/base_stats/{slug_of(r)}.asm"
    t = rd(path)
    line = "db " + ", ".join(f"{v:3d}" for v in old)
    new = "db " + ", ".join(f"{v:3d}" for v in stats)
    assert line in t, (const, line)
    wr(path, t.replace(line, new, 1))
    r["stats"] = list(stats)
    return True


def pick_moves(r, mv, special, known, need):
    """Best move of each of `need` new coverage types, as (level, name)."""
    hp, at, df, sp, sa, sd = r["stats"]
    side_special = sa > at
    have = {m["type"] for m in mv.values() if m["name"] in known and m["power"] >= 60 and m["acc"] >= 85
            and (m["name"] in special) == side_special}
    out = []
    for t in TYPE_ORDER:
        if len(out) >= need:
            break
        if t in r["types"] or t in have:
            continue
        cands = [m for m in mv.values() if m["type"] == t and m["power"] >= 60 and m["acc"] >= 85 and (m["name"] in special) == side_special
                 and m["name"] not in A.CHARGE_OR_DRAWBACK and m["name"] not in known and not any(b in m["effect"] for b in BAD_EFFECT)]
        if not cands:
            continue
        best = max(cands, key=lambda m: (m["power"] * min(100, m["acc"]), m["pp"]))
        out.append(best["name"])
    return out


def main():
    ids = A.move_ids()
    mv = A.move_table(ids)
    special = A.special_set(ids)
    rp = os.path.join(HERE, "roster/roster_out.json")
    roster = json.load(open(rp))
    changed_stats = [c for c, s in STATS.items() if set_stats(roster, c, s)]
    print("stat edits:", ", ".join(changed_stats) or "none")
    ev = rd("data/pokemon/evos_attacks.asm")
    added_total = 0
    for r in roster:
        if r["stage"] != 4:
            continue
        try:
            tms = A.tm_moves(slug_of(r))
        except FileNotFoundError:
            tms = []
        known = {m for _, m in r["learnset"]} | set(tms)
        hp, at, df, sp, sa, sd = r["stats"]
        side_special = sa > at
        main_moves = [m for m in known if m in mv and mv[m]["power"] > 1 and m not in A.CHARGE_OR_DRAWBACK and (m in special) == side_special]
        cover = {mv[m]["type"] for m in main_moves if mv[m]["type"] not in r["types"] and mv[m]["power"] >= 60 and mv[m]["acc"] >= 85}
        need = 3 - len(cover)
        if need <= 0:
            continue
        add = pick_moves(r, mv, special, known, need)
        if not add:
            print("no candidates for", r["const"])
            continue
        # insert at levels 70.. before the 75 moves, keeping the list sorted
        ls = [list(x) for x in r["learnset"]]
        lvl = 70
        for name in add:
            ls.append([lvl, name])
            lvl += 1
        ls.sort(key=lambda x: x[0])  # stable: new moves follow existing moves of the same level
        label = label_of(r["const"])
        m = re.search(rf"^{label}:\n(.*?)\tdb 0 ; no more level-up moves\n", ev, re.S | re.M)
        assert m, label
        block = m[1]
        evo = re.match(r"((?:\tdb EVOLVE_[^\n]*\n)*\tdb 0 ; no more evolutions\n)", block)
        assert evo, label
        body = evo[1] + "".join(f"\tdb {l}, {n}\n" for l, n in ls)
        ev = ev[:m.start(1)] + body + ev[m.end(1):]
        r["learnset"] = ls
        added_total += len(add)
        print(f"{r['const']:12s} {'special' if side_special else 'physical'} +{', '.join(add)}")
    wr("data/pokemon/evos_attacks.asm", ev)
    json.dump(roster, open(rp, "w"), indent=1, ensure_ascii=False)
    print("added", added_total, "moves")


if __name__ == "__main__":
    main()
