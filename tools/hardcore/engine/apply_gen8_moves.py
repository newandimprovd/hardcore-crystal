#!/usr/bin/env python3
"""Sets power, accuracy and PP of every move in data/moves/moves.asm to Showdown's Gen 8 values (engine/showdown_moves.json).

Left alone on purpose (EXCEPTIONS): moves whose power is computed by the engine (Beat Up, Hidden Power: the engine's own variable-power code stays until
its effect is rewritten) and Curse (its type is the ??? type).  The type, the category and the secondary effect chance are not touched here: the types and
categories of all moves already match Showdown (verified by test_moves_gen8.py), the chances of the few moves that differ need an effect change.
usage: apply_gen8_moves.py            rewrites data/moves/moves.asm and prints what changed
       apply_gen8_moves.py --check    prints the differences, writes nothing (used by test_moves_gen8.py)
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
ALIAS = {"PSYCHIC_M": "psychic", "HI_JUMP_KICK": "highjumpkick", "DAZZLE_GLEAM": "dazzlinggleam", "DRAIN_KISS": "drainingkiss", "FAINT_ATTACK": "feintattack"}
EXCEPTIONS = {"BEAT_UP": {"power"}, "HIDDEN_POWER": {"power"}, "CURSE": {"type"}}
ROW = re.compile(r"^(\tmove (\w+),\s*)(\w+)(,\s*)(\d+)(, )(\w+)(,\s*)(\d+)(,\s*)(\d+)(,\s*)(\d+)$")


def showdown():
    return json.load(open(os.path.join(HERE, "showdown_moves.json")))


def main(write):
    d = showdown()
    path = os.path.join(ROOT, "data/moves/moves.asm")
    out, diffs = [], []
    for ln in open(path).read().split("\n"):
        m = ROW.match(ln)
        if not m:
            out.append(ln)
            continue
        name = m[2]
        sd = d[ALIAS.get(name, name.replace("_", "").lower())]
        power, acc, pp = int(m[5]), int(m[9]), int(m[11])
        skip = EXCEPTIONS.get(name, set())
        new_power = power if "power" in skip or (power <= 1 and sd["power"] <= 1) else sd["power"]
        new_acc = 100 if sd["acc"] == 0 else sd["acc"]
        new_pp = sd["pp"]
        if (new_power, new_acc, new_pp) != (power, acc, pp):
            diffs.append((name, (power, acc, pp), (new_power, new_acc, new_pp)))
            ln = f"{m[1]}{m[3]}{m[4]}{new_power:>3}{m[6]}{m[7]}{m[8]}{new_acc:>3}{m[10]}{new_pp:>2}{m[12]}{m[13]}"
        out.append(ln)
    for n, a, b in diffs:
        print(f"{n:14s} power/acc/pp {a} -> {b}")
    print(len(diffs), "moves differ from Showdown Gen 8")
    if write:
        open(path, "w").write("\n".join(out))
    return len(diffs)


if __name__ == "__main__":
    n = main("--check" not in sys.argv)
