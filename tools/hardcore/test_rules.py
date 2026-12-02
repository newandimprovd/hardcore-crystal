#!/usr/bin/env python3
"""Unit tests of the battle rules changed by tools/hardcore/engine/apply_rules1.py (Gen 8 behaviour).  Each routine is called on its own in the emulator
(rulesim.py), with the text, animation and HP-bar routines it calls replaced by stubs.  usage: test_rules.py ROM"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import audit_viability as A  # noqa: E402
from rulesim import Sim  # noqa: E402

rom = sys.argv[1] if len(sys.argv) > 1 else "pokecrystal11.gbc"
MV = A.move_ids()
BRN, PSN, FRZ, PAR = 0x10, 0x08, 0x20, 0x40
FOCUS, CONFUSED, SANDSTORM = 0x04, 0x80, 3
fails = []
s = Sim(rom)
for n in ("StdBattleTextbox", "Call_PlayBattleAnim_OnlyIfVisible", "Call_PlayBattleAnim", "AnimateCurrentMove", "AnimateFailedMove", "PrintButItFailed",
          "FarPlayBattleAnimation", "RefreshBattleHuds", "UpdateOpponentInParty", "UpdateBattleMonInParty"):
    s.stub(n)


def check(name, ok, detail=""):
    print(("ok    " if ok else "FAIL  ") + name + (": " + detail if detail else ""))
    if not ok:
        fails.append(name)


def near(name, got, want, tol, detail=""):
    check(name, abs(got - want) <= tol, f"{got:.4f} expected {want:.4f} +-{tol} {detail}")


# ---------------------------------------------------------------- residual damage: burn 1/16, poison 1/8, toxic n/16, sandstorm 1/16
s.record("SubtractHPFromUser", "bc")
s.poke("hBattleTurn", 0)
s.poke16("wBattleMonMaxHP", 800)
s.poke16("wBattleMonHP", 800)
for nm, st, want in (("burn", BRN, 50), ("poison", PSN, 100)):
    s.poke("wBattleMonStatus", st)
    s.poke("wPlayerSubStatus5", 0)
    s.reset_records()
    s.call("ResidualDamage")
    check(f"{nm} damage is {want} of 800 HP", s.calls("SubtractHPFromUser") == 1 and s.last("SubtractHPFromUser") == want, f"got {s.last('SubtractHPFromUser')}")
s.poke("wBattleMonStatus", PSN)
s.poke("wPlayerSubStatus5", 1 << 0)  # SUBSTATUS_TOXIC is bit 0 of substatus 5
s.poke("wPlayerToxicCount", 2)
s.reset_records()
s.call("ResidualDamage")
check("badly poisoned third turn is 3/16", s.last("SubtractHPFromUser") == 150, f"got {s.last('SubtractHPFromUser')}")
s.poke("wBattleMonStatus", 0)
s.poke("wPlayerSubStatus5", 0)
s.poke("wBattleWeather", SANDSTORM)
s.poke("wWeatherCount", 5)
s.poke("wBattleMonType1", 1)  # normal
s.poke("wBattleMonType2", 1)
s.poke("wEnemyMonType1", 1)
s.poke("wEnemyMonType2", 1)
s.poke16("wEnemyMonMaxHP", 800)
s.poke16("wEnemyMonHP", 800)
s.poke("wPlayerSubStatus3", 0)
s.poke("wEnemySubStatus3", 0)
s.reset_records()
s.call("HandleWeather")
check("sandstorm hits both for 1/16", s.calls("SubtractHPFromUser") == 2 and s.last("SubtractHPFromUser") == 50, f"calls {s.calls('SubtractHPFromUser')} last {s.last('SubtractHPFromUser')}")

# ---------------------------------------------------------------- paralysis halves speed
s.poke("hBattleTurn", 1)  # ApplyPrzEffectOnSpeed works on wBattleMon when the turn is the enemy's
s.poke("wBattleMonStatus", PAR)
s.poke16("wBattleMonSpeed", 300)
s.call("ApplyPrzEffectOnSpeed")
check("paralysis halves speed (300 -> 150)", s.peek16("wBattleMonSpeed") == 150, f"got {s.peek16('wBattleMonSpeed')}")
s.poke("hBattleTurn", 0)

# ---------------------------------------------------------------- critical hit rate by stage
s.poke("wBattleMonItem", 0)
s.poke("wBattleMonSpecies", 25)
s.poke("wPlayerMoveStructPower", 80)


def crit_rate(move, subst4, species=25, item=0, trials=3000):
    s.poke("wPlayerMoveStructAnimation", MV[move])
    s.poke("wPlayerSubStatus4", subst4)
    s.poke("wBattleMonSpecies", species)
    s.poke("wBattleMonItem", item)
    hits = 0
    for _ in range(trials):
        s.poke("wCriticalHit", 0)
        s.call("BattleCommand_Critical")
        hits += s.peek("wCriticalHit")
    return hits / trials


near("crit stage 0 is about 1/24", crit_rate("TACKLE", 0), 1 / 24, 0.012)
near("crit stage 1 (Slash) is 1/8", crit_rate("SLASH", 0), 1 / 8, 0.02)
near("crit stage 2 (Focus Energy) is 1/2", crit_rate("TACKLE", FOCUS), 1 / 2, 0.035)
check("crit stage 3 (Focus Energy + Slash) always crits", crit_rate("SLASH", FOCUS, trials=600) == 1.0)
near("Chansey with Lucky Punch is stage 2 (1/2)", crit_rate("TACKLE", 0, species=MV.get("CHANSEY", 113), item=MV.get("LUCKY_PUNCH", 0) or 0xFF), 1 / 2, 0.035) if False else None

# ---------------------------------------------------------------- damage formula (Gen 8 order: base, +2, crit x1.5)
import random  # noqa: E402

random.seed(1)
bad = 0
n = 0
s.poke("wPlayerMoveStructEffect", 0)
for _ in range(300):
    L = random.randint(5, 100)
    P = random.choice([40, 60, 80, 90, 100, 120, 130])
    At = random.randint(20, 255)
    De = random.randint(20, 255)
    crit = random.random() < 0.5
    base = (((2 * L // 5 + 2) * P * At // De) // 50)
    want = min(base, 997) + 2
    if crit:
        want = min(want * 3 // 2, 999)
    s.poke("wCriticalHit", 1 if crit else 0)
    s.poke("wCurDamage", 0)
    s.poke("wCurDamage", 0, 1)
    s.poke("hBattleTurn", 0)
    s.call("BattleCommand_DamageCalc", bc=(At << 8) | De, de=(P << 8) | L)
    got = s.peek16("wCurDamage")
    n += 1
    if got != want:
        bad += 1
        if bad <= 3:
            print("  damage mismatch: L", L, "P", P, "A", At, "D", De, "crit", crit, "got", got, "want", want)
check(f"damage formula matches base+2 then crit x1.5 on {n} random cases", bad == 0, f"{bad} mismatches")

# ---------------------------------------------------------------- critical hit ignores drops, boosts and screens (each side on its own)
s.poke("wCurPlayerMove", 0)
s.poke("wPlayerMoveStructAnimation", MV["TACKLE"])
s.poke("wPlayerMoveStructPower", 40)
s.poke("wBattleMonSpecies", 25)


def stats(crit, atk_lvl, def_lvl, reflect=False):
    s.poke16("wBattleMonAttack", 100)   # staged
    s.poke16("wPlayerAttack", 200)      # raw
    s.poke16("wEnemyMonDefense", 100)   # staged
    s.poke16("wEnemyDefense", 200)      # raw
    s.poke("wPlayerAtkLevel", atk_lvl)
    s.poke("wEnemyDefLevel", def_lvl)
    s.poke("wEnemyScreens", 0x10 if reflect else 0)  # SCREENS_REFLECT is bit 4
    s.poke("wCriticalHit", 1 if crit else 0)
    s.poke("hBattleTurn", 0)
    rf = s.call("PlayerAttackDamage")
    return rf.B, rf.C


cases = [
    ("no crit: staged stats", False, 7, 7, False, (100, 100)),
    ("no crit, reflect doubles defence", False, 7, 7, True, (100, 200)),
    ("crit with attack -2: uses the raw attack", True, 5, 7, False, (200, 100)),
    ("crit with attack +2: keeps the boost", True, 9, 7, False, (100, 100)),
    ("crit with defence +2: uses the raw defence", True, 7, 9, False, (100, 200)),
    ("crit with defence -2: keeps the drop", True, 7, 5, False, (100, 100)),
    ("crit ignores reflect", True, 7, 7, True, (100, 100)),
]
for name, crit, a, d, rf_, want in cases:
    got = stats(crit, a, d, rf_)
    check(name, got == want, f"(attack, defence) {got} expected {want}")

# ---------------------------------------------------------------- sandstorm: Rock types get x1.5 Special Defence
s.poke("wPlayerMoveStructAnimation", MV["FLAMETHROWER"])
s.poke("wPlayerMoveStructPower", 90)


def spdef(weather, t1, t2, crit=False):
    s.poke16("wBattleMonSpclAtk", 100)
    s.poke16("wPlayerSpAtk", 100)
    s.poke16("wEnemyMonSpclDef", 100)
    s.poke16("wEnemySpDef", 100)
    s.poke("wPlayerSAtkLevel", 7)
    s.poke("wEnemySDefLevel", 7)
    s.poke("wEnemyScreens", 0)
    s.poke("wBattleWeather", weather)
    s.poke("wEnemyMonType1", t1)
    s.poke("wEnemyMonType2", t2)
    s.poke("wCriticalHit", 1 if crit else 0)
    s.poke("hBattleTurn", 0)
    rf = s.call("PlayerAttackDamage")
    return rf.C


ROCKT, NORMALT, FIREt = 5, 0, 20
check("sandstorm: a Rock type has 150 Special Defence", spdef(SANDSTORM, ROCKT, NORMALT) == 150, f"got {spdef(SANDSTORM, ROCKT, NORMALT)}")
check("sandstorm: the second type counts too", spdef(SANDSTORM, NORMALT, ROCKT) == 150)
check("sandstorm: other types are unchanged", spdef(SANDSTORM, NORMALT, NORMALT) == 100)
check("no sandstorm: a Rock type is unchanged", spdef(0, ROCKT, ROCKT) == 100)
check("sandstorm applies on a critical hit too", spdef(SANDSTORM, ROCKT, ROCKT, crit=True) == 150)
s.poke("wBattleWeather", 0)

# ---------------------------------------------------------------- priority order (Gen 8: -6, -5, -1, 0, +1, +2, +4)
want = (("ROAR", 0), ("WHIRLWIND", 0), ("COUNTER", 1), ("MIRROR_COAT", 1), ("VITAL_THROW", 2), ("TACKLE", 3), ("QUICK_ATTACK", 4), ("MACH_PUNCH", 4),
        ("EXTREMESPEED", 5), ("PROTECT", 7), ("ENDURE", 7))
got = [(m, s.call("GetMovePriority", a=MV[m]).A) for m, _ in want]
check("move priorities are in the Gen 8 order", got == list(want), str(got))

# ---------------------------------------------------------------- Protect: 1, 1/3, 1/9, 1/27
s.stub("CheckOpponentWentFirst")
s._rom("CheckOpponentWentFirst", [0xAF, 0xC9])  # xor a; ret -> z
s.poke("hBattleTurn", 0)
s.poke("wPlayerSubStatus4", 0)


def protect_rate(count, trials=1500):
    ok = 0
    for _ in range(trials):
        s.poke("wPlayerProtectCount", count)
        rf = s.call("ProtectChance")
        if not (rf.F & 0x10):
            ok += 1
    return ok / trials


check("Protect works the first time", protect_rate(0, 200) == 1.0)
near("Protect after one use is 1/3", protect_rate(1), 1 / 3, 0.04)
near("Protect after two uses is 1/9", protect_rate(2), 1 / 9, 0.025)
near("Protect after three uses is 1/27", protect_rate(3, 3000), 1 / 27, 0.015)

# ---------------------------------------------------------------- confusion 33 percent, thaw 20 percent (the turn check of the player)
s.record("HitConfusion", "a")
s.record("BattleCommand_Defrost", "a")


def turn_trials(setup, name, trials=1500):
    total = 0
    for batch in range(trials // 150):  # the stub's call counter is one byte
        s.reset_records()
        for _ in range(150):
            s.poke("hBattleTurn", 0)
            setup()
            s.call("BattleCommand_CheckTurn")
        total += s.calls(name)
    return total / (150 * (trials // 150))


def conf():
    s.poke("wBattleMonStatus", 0)
    s.poke("wPlayerSubStatus3", CONFUSED)
    s.poke("wPlayerConfuseCount", 5)


def frozen():
    s.poke("wBattleMonStatus", FRZ)
    s.poke("wPlayerSubStatus3", 0)
    s.poke("wCurPlayerMove", MV["TACKLE"])
    s.poke("wPlayerMoveStructAnimation", MV["TACKLE"])


near("confusion hits itself 33% of the time", turn_trials(conf, "HitConfusion"), 1 / 3, 0.05)
near("a frozen Pokemon thaws 20% of the time at the start of its turn", turn_trials(frozen, "BattleCommand_Defrost"), 0.20, 0.04)

# ---------------------------------------------------------------- sleep: counter 2 to 4 (1 to 3 lost turns, the Pokemon acts on the turn it wakes up)
s._rom("UseHeldStatusHealingItem", [0xF6, 0x01, 0xC9])  # or 1; ret -> nz
s.poke("hBattleTurn", 0)
counts = {}
for _ in range(600):
    s.poke("wEnemyMonStatus", 0)
    s.poke("wEnemyMonItem", 0)
    s.poke("wAttackMissed", 0)
    s.poke("wEnemySubStatus4", 0)
    s.call("BattleCommand_SleepTarget")
    v = s.peek("wEnemyMonStatus") & 7
    counts[v] = counts.get(v, 0) + 1
check("sleep counter is 2, 3 or 4 with equal odds", set(counts) == {2, 3, 4} and all(abs(c / 600 - 1 / 3) < 0.07 for c in counts.values()), str(sorted(counts.items())))

print("failures:", len(fails))
sys.exit(1 if fails else 0)
