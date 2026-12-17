#!/usr/bin/env python3
"""One-off generator for the recoloured battle animation objects (fangs in fire/lightning/ice colours, claws in dragon blue, a green X cut, and so on).
Appends rows to data/battle_anims/objects.asm and constants to constants/battle_anim_constants.asm; each new object is an existing one with another
PAL_BATTLE_OB_*.  Idempotent: does nothing when the first new constant is already there."""
import re
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OBJ = os.path.join(ROOT, "data/battle_anims/objects.asm")
CON = os.path.join(ROOT, "constants/battle_anim_constants.asm")

VARIANTS = [
    ("CUT_DOWN_LEFT", "RED BLUE GREEN"),
    ("CUT_DOWN_RIGHT", "RED BLUE GREEN"),
    ("CUT_UP_RIGHT", "RED BLUE GREEN"),
    ("CUT_LONG_DOWN_LEFT", "RED BLUE GREEN BROWN"),
    ("CUT_LONG_DOWN_RIGHT", "RED BLUE GREEN BROWN"),
    ("BITE", "RED YELLOW BLUE GREEN"),
    ("CROSS_CHOP1", "RED BLUE GREEN"),
    ("CROSS_CHOP2", "RED BLUE GREEN"),
    ("HIT_YFIX", "RED YELLOW BLUE GREEN"),
    ("HIT_BIG_YFIX", "RED YELLOW BLUE GREEN"),
    ("PUNCH", "RED BLUE YELLOW"),
    ("SHADOW_BALL", "GREEN RED YELLOW"),
]


def main():
    con = open(CON).read()
    first = f"BATTLE_ANIM_OBJ_{VARIANTS[0][0]}_{VARIANTS[0][1].split()[0]}"
    if first in con:
        print("already there")
        return
    rows = {}
    cur = None
    for line in open(OBJ):
        m = re.match(r"; BATTLE_ANIM_OBJ_(\w+)", line)
        if m:
            cur = m[1]
            continue
        if line.startswith("\tbattleanimobj") and cur:
            rows[cur] = line.rstrip("\n")
            cur = None
    new_rows = []
    new_consts = []
    n = 0xBC  # NUM_BATTLE_ANIM_OBJS before this change
    for base, pals in VARIANTS:
        for pal in pals.split():
            name = f"{base}_{pal}"
            row = re.sub(r"PAL_BATTLE_OB_\w+", f"PAL_BATTLE_OB_{pal}", rows[base])
            new_rows.append(f"; BATTLE_ANIM_OBJ_{name}\n{row}\n")
            new_consts.append(f"\tconst BATTLE_ANIM_OBJ_{name:<30}; {n:02x}\n")
            n += 1
    assert n <= 0xFF, n
    obj = open(OBJ).read()
    obj = obj.replace("\tassert_table_length NUM_BATTLE_ANIM_OBJS", "".join(new_rows) + "\tassert_table_length NUM_BATTLE_ANIM_OBJS")
    con = con.replace("DEF NUM_BATTLE_ANIM_OBJS EQU const_value", "".join(new_consts) + "DEF NUM_BATTLE_ANIM_OBJS EQU const_value")
    open(OBJ, "w").write(obj)
    open(CON, "w").write(con)
    print("added", len(new_rows), "objects, table now", n)


if __name__ == "__main__":
    main()
