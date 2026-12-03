#!/usr/bin/env python3
"""Every move of data/moves/moves.asm against Showdown's Gen 8 data (tools/hardcore/engine/showdown_moves.json): power, accuracy, PP, type and the
physical/special category.  A few moves are exceptions on purpose (apply_gen8_moves.EXCEPTIONS).  No emulator needed.  usage: test_moves_gen8.py"""
import io
import json
import os
import sys
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "engine"))
import apply_gen8_moves as G  # noqa: E402
import audit_viability as A  # noqa: E402

with redirect_stdout(io.StringIO()) as buf:
    n_stat = G.main(False)
bad = [l for l in buf.getvalue().splitlines() if "->" in l]
d = G.showdown()
ids = A.move_ids()
mv = A.move_table(ids)
special = A.special_set(ids)
TYPES = {"PSYCHIC": "PSYCHIC_TYPE"}
for name, m in mv.items():
    sd = d[G.ALIAS.get(name, name.replace("_", "").lower())]
    t = TYPES.get(sd["type"].upper(), sd["type"].upper())
    if t != m["type"] and "type" not in G.EXCEPTIONS.get(name, ()):
        bad.append(f"{name}: type {m['type']} but Showdown {t}")
    if sd["cat"] != "Status" and (sd["cat"] == "Special") != (name in special):
        bad.append(f"{name}: category {'special' if name in special else 'physical'} but Showdown {sd['cat']}")
for b in bad:
    print("MISMATCH", b)
print(f"checked {len(mv)} moves against Showdown Gen 8, mismatches: {len(bad)}")
sys.exit(1 if bad else 0)
