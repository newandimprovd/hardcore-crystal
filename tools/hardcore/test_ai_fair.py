#!/usr/bin/env python3
"""Tests that the enemy AI plays fair (engine/battle/ai/scoring.asm): it judges the player's Speed, Defence, Special Defence and HP from public information
(species, level, visible stat stages, paralysis, the 48 pixel HP bar), and never looks at the player's PP.  usage: test_ai_fair.py ROM"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import audit_viability as A  # noqa: E402
from rulesim import Sim  # noqa: E402

rom = sys.argv[1] if len(sys.argv) > 1 else "pokecrystal11.gbc"
fails = []
s = Sim(rom)
data = open(rom, "rb").read()
bank, addr = s.sym("BaseData")
BASE = bank * 0x4000 + (addr - 0x4000)
HP, ATK, DEF, SPD, SAT, SDF = 1, 2, 3, 4, 5, 6
MULT = [(25, 100), (28, 100), (33, 100), (40, 100), (50, 100), (66, 100), (1, 1), (15, 10), (2, 1), (25, 10), (3, 1), (35, 10), (4, 1)]
CARRY = 0x10


def check(name, ok, detail=""):
    print(("ok    " if ok else "FAIL  ") + name + (": " + detail if detail else ""))
    if not ok:
        fails.append(name)


def base(species, off):
    return data[BASE + (species - 1) * 32 + off]


def want_stat(species, level, off, stage):
    v = (2 * base(species, off) + 48) * level // 100 + 5
    n, d = MULT[stage - 1]
    return min(999, v * n // d)


def est(species, level, off, stage):
    s.poke("wBattleMonSpecies", species)
    s.poke("wBattleMonLevel", level)
    rf = s.call("AIEstimatePlayerStat", bc=(off << 8) | stage)
    return rf.D * 256 + rf.E


# ---- the stat estimate: exact against the formula, over species, levels and stages
bad = []
for sp in (3, 25, 129, 150, 143, 242, 113):
    for lv in (5, 30, 50, 75, 100):
        for off in (DEF, SPD, SDF):
            for st in (1, 4, 7, 10, 13):
                g, w = est(sp, lv, off, st), want_stat(sp, lv, off, st)
                if g != w:
                    bad.append((sp, lv, off, st, g, w))
check("stat estimate equals (2 * base + 48) * level / 100 + 5 with the stage applied (700 cases)", not bad, str(bad[:3]))

# ---- the HP estimate from the HP bar
bad = []
for sp in (3, 129, 150, 242):
    for lv in (20, 60, 100):
        for mx, hp in ((200, 200), (200, 100), (200, 50), (200, 1), (240, 120), (400, 400), (400, 200)):
            s.poke("wBattleMonSpecies", sp)
            s.poke("wBattleMonLevel", lv)
            s.poke16("wBattleMonMaxHP", mx)
            s.poke16("wBattleMonHP", hp)
            rf = s.call("AIEstimatePlayerHP")
            g = rf.D * 256 + rf.E
            raw = (2 * base(sp, HP) + 48) * lv // 100 + lv + 10
            px = max(1, hp * 48 // mx)
            w = raw if px >= 48 else max(1, raw * px // 48)
            if abs(g - w) > max(2, w // 40):  # the bar of a 400 HP Pokemon is rounded a little by the game's own routine
                bad.append((sp, lv, mx, hp, g, w))
check("HP estimate is the estimated maximum times the HP bar", not bad, str(bad[:3]))

# ---- speed comparison: from the estimate, never from the real Speed
s.poke("wBattleMonSpecies", 3)
s.poke("wBattleMonLevel", 50)
s.poke("wPlayerSpdLevel", 7)
s.poke("wBattleMonStatus", 0)
e = want_stat(3, 50, SPD, 7)


def faster(enemy, real=None, stage=7, status=0):
    s.poke("wPlayerSpdLevel", stage)
    s.poke("wBattleMonStatus", status)
    s.poke16("wEnemyMonSpeed", enemy)
    if real is not None:
        s.poke16("wBattleMonSpeed", real)
    return bool(s.call("AICompareSpeed").F & CARRY)


check("enemy one point above the estimate counts as faster", faster(e + 1))
check("enemy equal to the estimate does not count as faster", not faster(e))
check("enemy below the estimate does not count as faster", not faster(e - 1))
check("the player's real Speed is ignored", faster(e + 1, real=999) and faster(e + 1, real=1) and not faster(e - 1, real=1) and not faster(e - 1, real=999))
check("a visible +2 Speed stage raises the estimate", not faster(e + 1, stage=9) and faster(want_stat(3, 50, SPD, 9) + 1, stage=9))
check("visible paralysis halves the estimate", faster(e // 2 + 1, status=0x40) and not faster(e // 2, status=0x40))

# ---- Spite: the player's PP is never read
SC = s.sym("wEnemyAIMoveScores")[1]
MOVE = 33  # TACKLE
s.poke("wLastPlayerCounterMove", MOVE)
s.poke("wBattleMonMoves", MOVE)


def spite_stats(pp, n=600):
    up = down = 0
    for _ in range(n):
        s.poke("wBattleMonPP", pp)
        s.poke("wEnemyAIMoveScores", 20)
        s.call("AI_Smart_Spite", hl=SC)
        v = s.peek("wEnemyAIMoveScores")
        up += v > 20
        down += v < 20
    return up / n, down / n


lo, hi = spite_stats(1), spite_stats(40)
check("Spite never encourages on low player PP", lo[1] == 0 and hi[1] == 0, f"{lo} {hi}")
check("Spite is a coin flip whatever the player's PP", abs(lo[0] - 0.5) < 0.08 and abs(hi[0] - 0.5) < 0.08, f"{lo[0]:.2f} {hi[0]:.2f}")

# ---- damage: the AI sees estimated Defence and Special Defence, and the real ones are put back afterwards
for n in ("StdBattleTextbox",):
    s.stub(n)
s.poke("hBattleTurn", 1)
s.poke("wBattleMonSpecies", 3)
s.poke("wBattleMonLevel", 50)
s.poke("wEnemyMonLevel", 50)
s.poke16("wEnemyMonAttack", 150)
s.poke16("wEnemyMonSpclAtk", 150)
for t in ("wBattleMonType1", "wBattleMonType2", "wEnemyMonType1", "wEnemyMonType2"):
    s.poke(t, 0)
for k in ("wBattleMonItem", "wEnemyMonItem", "wPlayerScreens", "wEnemyScreens", "wBattleWeather", "wCriticalHit"):
    s.poke(k, 0)
for k in ("wPlayerDefLevel", "wPlayerSDefLevel", "wEnemyAtkLevel", "wEnemySAtkLevel"):
    s.poke(k, 7)
MS = "wEnemyMoveStruct"
MV = A.move_ids()
for kind, mv, type_, off in (("physical", "TACKLE", 0, DEF), ("special", "FLAMETHROWER", 20, SDF)):  # the category belongs to the move id
    ms = s.sym(MS)[1]
    s.pb.memory[ms] = MV[mv]
    s.pb.memory[ms + 1] = 0     # EFFECT_NORMAL_HIT
    s.pb.memory[ms + 2] = 80    # power
    s.pb.memory[ms + 3] = type_
    out = []
    for real in (5, 999, 300):
        s.poke16("wBattleMonDefense", real)
        s.poke16("wBattleMonSpclDef", real)
        s.call("AIDamageCalc")
        out.append(s.peek16("wCurDamage"))
        back = (s.peek16("wBattleMonDefense"), s.peek16("wBattleMonSpclDef"))
        check(f"real {kind} defence {real} is restored after the AI's damage calculation", back == (real, real), str(back))
    check(f"AI damage ({kind}) does not depend on the real defence", len(set(out)) == 1 and out[0] > 2, str(out))
    # same damage as the real routine gives when the stat really is the estimate
    e_def = want_stat(3, 50, off, 7)
    s.poke16("wBattleMonDefense", e_def)
    s.poke16("wBattleMonSpclDef", e_def)
    s.call("AIDamageCalcOnEstimates")
    check(f"AI damage ({kind}) equals the damage against the estimated stat", s.peek16("wCurDamage") == out[0], f"{s.peek16('wCurDamage')} vs {out[0]}")

print()
print("FAIL: " + ", ".join(fails) if fails else "PASS")
sys.exit(1 if fails else 0)
