#!/usr/bin/env python3
"""Unit tests of the Showdown fixes of the engine's known deviations (Spikes layers, Rapid Spin, recoil fractions and rounding, Flare Blitz and the Fangs).
Routines are called on their own in the emulator (rulesim.py) with text, animation and HP-bar routines stubbed; the move scripts are checked from the source.
usage: test_rules2.py ROM"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import audit_viability as A  # noqa: E402
from rulesim import Sim  # noqa: E402

rom = sys.argv[1] if len(sys.argv) > 1 else "pokecrystal11.gbc"
MV = A.move_ids()
fails = []
s = Sim(rom)
for n in ("StdBattleTextbox", "AnimateCurrentMove", "RefreshBattleHuds", "WaitBGMap", "UpdatePlayerHUD", "UpdateEnemyHUD", "Predef", "UpdateHPBar"):
    s.stub(n)


def check(name, ok, detail=""):
    print(("ok    " if ok else "FAIL  ") + name + (": " + detail if detail else ""))
    if not ok:
        fails.append(name)


# ---------------------------------------------------------------- max HP / 6 for every HP below 1024
s.poke("hBattleTurn", 0)
bad = []
for hp in list(range(1, 80)) + list(range(80, 1024, 7)) + [599, 600, 601, 1023]:
    s.poke16("wBattleMonMaxHP", hp)
    rf = s.call("GetSixthMaxHP")
    got = rf.B * 256 + rf.C
    if got != max(1, hp // 6):
        bad.append((hp, got, max(1, hp // 6)))
check("GetSixthMaxHP is max HP / 6 rounded down, at least 1", not bad, str(bad[:4]))

# ---------------------------------------------------------------- Spikes damage on switch-in: 1/8, 1/6, 1/4
s.record("SubtractHPFromTarget", "bc")
s.poke("hBattleTurn", 0)  # SpikesDamage works on the side whose turn it is
s.poke16("wBattleMonMaxHP", 800)
s.poke("wBattleMonType1", 0)
s.poke("wBattleMonType2", 0)
for layers, mask, want in ((1, 0x01, 100), (2, 0x03, 133), (3, 0x43, 200)):
    s.poke("wPlayerScreens", mask)
    s.reset_records()
    s.call("SpikesDamage")
    check(f"{layers} layer(s) of Spikes hurt an 800 HP Pokemon for {want}", s.calls("SubtractHPFromTarget") == 1 and s.last("SubtractHPFromTarget") == want,
          f"calls {s.calls('SubtractHPFromTarget')} damage {s.last('SubtractHPFromTarget')}")
s.poke16("wBattleMonMaxHP", 599)
s.poke("wPlayerScreens", 0x03)
s.reset_records()
s.call("SpikesDamage")
check("two layers on 599 HP round down to 99", s.last("SubtractHPFromTarget") == 99, f"got {s.last('SubtractHPFromTarget')}")
s.poke("wPlayerScreens", 0x04)  # Safeguard only
s.reset_records()
s.call("SpikesDamage")
check("other screens do not trigger Spikes", s.calls("SubtractHPFromTarget") == 0)
s.poke("wPlayerScreens", 0x43)
s.poke("wBattleMonType2", 2)  # FLYING
s.reset_records()
s.call("SpikesDamage")
check("Flying types ignore all three layers", s.calls("SubtractHPFromTarget") == 0)
s.poke("wBattleMonType2", 0)

# ---------------------------------------------------------------- laying Spikes: three layers, the fourth fails
s.record("FailMove", "bc")
s.poke("hBattleTurn", 0)  # the player's Spikes land on the enemy side
s.poke("wEnemyScreens", 0x04)
seen = []
for _ in range(4):
    s.reset_records()
    s.call("BattleCommand_Spikes")
    seen.append((s.peek("wEnemyScreens"), s.calls("FailMove")))
check("Spikes stack 1, 2, 3 layers and keep other screens, the fourth fails", seen == [(0x05, 0), (0x07, 0), (0x47, 0), (0x47, 1)], str(seen))

# ---------------------------------------------------------------- Rapid Spin clears every layer and leaves Safeguard
s.poke("hBattleTurn", 0)  # clears the user's own side
s.poke("wPlayerScreens", 0x47)
s.poke("wPlayerSubStatus4", 0)
s.poke("wPlayerWrapCount", 0)
s.call("BattleCommand_ClearHazards")
check("Rapid Spin removes three layers and keeps Safeguard", s.peek("wPlayerScreens") == 0x04, f"screens {s.peek('wPlayerScreens'):#04x}")

# ---------------------------------------------------------------- recoil: 1/3 for four moves, 1/4 for the rest, rounded to the nearest HP, at least 1
def recoil(move, damage):
    s.poke("hBattleTurn", 0)
    s.poke16("wBattleMonMaxHP", 800)
    s.poke16("wBattleMonHP", 800)
    s.poke("wPlayerMoveStructAnimation", MV[move])
    s.poke16("wCurDamage", damage)
    s.call("BattleCommand_Recoil")
    return 800 - s.peek16("wBattleMonHP")


def rnd(x):  # JavaScript Math.round
    return int(x + 0.5)


bad = []
for move, num, den in (("TAKE_DOWN", 1, 4), ("SUBMISSION", 1, 4), ("WILD_CHARGE", 1, 4), ("DOUBLE_EDGE", 1, 3), ("BRAVE_BIRD", 1, 3), ("WOOD_HAMMER", 1, 3),
                       ("FLARE_BLITZ", 1, 3)):
    for dmg in (1, 2, 3, 4, 5, 6, 7, 10, 11, 37, 100, 101, 250, 998, 999):
        want = max(1, rnd(dmg * num / den))
        got = recoil(move, dmg)
        if got != want:
            bad.append((move, dmg, got, want))
check("recoil is 1/4 or 1/3 of the damage, rounded to the nearest HP", not bad, str(bad[:5]))

# ---------------------------------------------------------------- trapping moves: 1/8 of max HP for four or five turns
s.record("SubtractHPFromUser", "bc")
s.poke("hBattleTurn", 0)
s.poke16("wBattleMonMaxHP", 800)
s.poke16("wEnemyMonMaxHP", 800)
s.poke("wPlayerSubStatus4", 0)
s.poke("wEnemySubStatus4", 0)
s.poke("wPlayerSubStatus3", 0)
s.poke("wEnemySubStatus3", 0)
s.poke("wPlayerWrapCount", 5)
s.poke("wEnemyWrapCount", 0)
s.poke("wPlayerTrappingMove", MV["WRAP"])
dmg = []
for _ in range(5):
    s.reset_records()
    s.call("HandleWrap")
    dmg.append((s.peek("wPlayerWrapCount"), s.calls("SubtractHPFromUser"), s.last("SubtractHPFromUser")))
check("a trapped Pokemon takes 100 (1/8 of 800) on four turns, then is released", dmg == [(4, 1, 100), (3, 1, 100), (2, 1, 100), (1, 1, 100), (0, 0, 0)], str(dmg))
s.poke("wPlayerMoveStructAnimation", MV["WRAP"])
s.poke("wAttackMissed", 0)
counts = {}
for _ in range(400):
    s.poke("wEnemyWrapCount", 0)
    s.poke("hBattleTurn", 0)
    s.call("BattleCommand_TrapTarget")
    v = s.peek("wEnemyWrapCount")
    counts[v] = counts.get(v, 0) + 1
check("a new trap lasts 4 or 5 damaging turns with equal odds", set(counts) == {5, 6} and all(abs(c / 400 - 0.5) < 0.1 for c in counts.values()), str(sorted(counts.items())))

# ---------------------------------------------------------------- move scripts (source)
src = open(os.path.join(ROOT, "data/moves/effects.asm")).read()


def script(name):
    m = re.search(r"^%s:\n((?:\t.*\n)+)" % name, src, re.M)
    return [l.strip() for l in m.group(1).splitlines()] if m else []


for name, status in (("FireFang", "burntarget"), ("ThunderFang", "paralyzetarget"), ("IceFang", "freezetarget")):
    sc = script(name)
    ok = (sc.count("effectchance") == 2 and status in sc and "flinchtarget" in sc and sc.index("effectchance") < sc.index("moveanim")
          and sc.index(status) < sc.index("flinchtarget") and sc.index("effectchance", sc.index(status)) < sc.index("flinchtarget") and sc[-1] == "endmove")
    check(f"{name} rolls its status and the flinch separately", ok, " ".join(sc))
sc = script("FlareBlitz")
check("Flare Blitz has recoil and a burn chance", "recoil" in sc and "burntarget" in sc and "effectchance" in sc and sc.index("recoil") < sc.index("burntarget"), " ".join(sc))
sc = script("RapidSpin")
check("Rapid Spin raises Speed after the hit", "clearhazards" in sc and "speedup" in sc and "statupmessage" in sc and "effectchance" in sc and sc.index("effectchance") < sc.index("moveanim")
      and sc.index("clearhazards") < sc.index("speedup"), " ".join(sc))
mv = open(os.path.join(ROOT, "data/moves/moves.asm")).read()
for name, eff, chance in (("FIRE_FANG", "FIRE_FANG", 10), ("THUNDER_FANG", "THUNDER_FANG", 10), ("ICE_FANG", "ICE_FANG", 10), ("FLARE_BLITZ", "FLARE_BLITZ", 10), ("RAPID_SPIN", "RAPID_SPIN", 100)):
    m = re.search(r"move %s,\s*EFFECT_(\w+),\s*(\d+),\s*(\w+),\s*(\d+),\s*(\d+),\s*(\d+)" % name, mv)
    check(f"{name} data: effect {eff}, chance {chance}", bool(m) and m.group(1) == eff and int(m.group(6)) == chance, m.group(0) if m else "not found")

print("failures:", len(fails))
sys.exit(1 if fails else 0)
