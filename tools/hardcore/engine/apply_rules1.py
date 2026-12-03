#!/usr/bin/env python3
"""Battle engine pass 1: modern (Gen 8) rules for the existing mechanics.  Idempotent: every edit is skipped if its marker is already in the file.
Each edit asserts that its anchor occurs exactly once, so a changed source fails loudly instead of being patched wrongly.

 1 crit: stage 0/1/2/3+ = 1/24, 1/8, 1/2, always; Focus Energy +2, high-crit moves +1; damage x1.5 applied after the +2; the attacker's drops and the
   defender's boosts are ignored on a crit (each side on its own), screens are ignored
 2 secondary effects with 100 percent chance never fail (the 1 in 256 cartridge bug)
 3 burn 1/16 per turn, sandstorm 1/16, paralysis speed x0.5
 4 sleep lasts 1 to 3 lost turns (counter 2 to 4), confusion hits itself 33 percent of the time,
   a frozen Pokemon thaws 20 percent of the time at the start of its own turn and then acts
 5 Protect: success chance 1/3 for each consecutive use
 6 type boosting items +20 percent (data/items/attributes.asm)
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
MARK = "HC-ENGINE"


def rd(p):
    return open(os.path.join(ROOT, p)).read()


def wr(p, s):
    open(os.path.join(ROOT, p), "w").write(s)


def sub(s, old, new, count=1):
    assert s.count(old) == count, (s.count(old), old[:70])
    return s.replace(old, new)


def effect_commands():
    p = "engine/battle/effect_commands.asm"
    s = rd(p)
    # ---- crit stages
    s = sub(s, "; +1 critical level\n\tinc c\n\n.CheckCritical:",
            f"; +2 critical level (Gen 8 Focus Energy) ; {MARK}\n\tinc c\n\tinc c\n\n.CheckCritical:")
    s = sub(s, "; +2 critical level\n\tinc c\n\tinc c\n\n.ScopeLens:",
            f"; +1 critical level (Gen 8 high critical ratio moves) ; {MARK}\n\tinc c\n\n.ScopeLens:")
    s = sub(s, "\tld hl, CriticalHitChances\n\tld b, 0\n\tadd hl, bc\n\tcall Random\n\tcp [hl]\n\tret nc\n",
            f"\tld hl, CriticalHitChances\n\tld b, 0\n\tadd hl, bc\n\tld a, [hl] ; {MARK}: stage 3 and up always crits (255 is never rolled against)\n"
            "\tinc a\n\tjr z, .always_crit\n\tcall Random\n\tcp [hl]\n\tret nc\n.always_crit\n")
    # ---- crit damage x1.5 after the +2 (the order of the Gen 8 formula: base + 2, then crit, then random, STAB, type)
    s = sub(s, "; Critical hits\n\tcall .CriticalMultiplier\n\n", f"; Critical hits are applied after the +2 below ; {MARK}\n\n")
    s = sub(s, "; Returns nz and nc.\n\tld a, 1\n\tand a\n\tret\n\n.CriticalMultiplier:\n\tld a, [wCriticalHit]\n\tand a\n\tret z\n\n; x2\n"
            "\tldh a, [hQuotient + 3]\n\tadd a\n\tldh [hQuotient + 3], a\n\n\tldh a, [hQuotient + 2]\n\trl a\n\tldh [hQuotient + 2], a\n\n; Cap at $ffff.\n\tret nc\n\n"
            "\tld a, $ff\n\tldh [hQuotient + 2], a\n\tldh [hQuotient + 3], a\n\n\tret\n",
            f"; Critical hit: x1.5 (rounded down) of base damage + 2 ; {MARK}\n\tld a, [wCriticalHit]\n\tand a\n\tjr z, .done_crit\n"
            "\tld hl, wCurDamage\n\tld a, [hli]\n\tld b, a\n\tld c, [hl]\n\tld h, b\n\tld l, c\n\tsrl b\n\trr c\n\tadd hl, bc\n"
            "\tld a, h\n\tcp HIGH(MAX_DAMAGE + 1)\n\tjr c, .store_crit\n\tjr nz, .cap_crit\n\tld a, l\n\tcp LOW(MAX_DAMAGE + 1)\n\tjr c, .store_crit\n"
            ".cap_crit\n\tld hl, MAX_DAMAGE\n.store_crit\n\tld a, h\n\tld [wCurDamage], a\n\tld a, l\n\tld [wCurDamage + 1], a\n.done_crit\n\n"
            "; Returns nz and nc.\n\tld a, 1\n\tand a\n\tret\n")
    # ---- crit stat stages: each side on its own, screens ignored
    def crit_block(tag, def_mon, def_raw, def_lvl, atk_mon, atk_raw, atk_lvl, dest):
        return (f"\t; {MARK}: Gen 8 critical hit. Ignore the defender's boosts and the screen, ignore the attacker's drops, each side on its own.\n"
                f"\tld hl, {def_mon}\n\tld a, [{def_lvl}]\n\tcp BASE_STAT_LEVEL + 1\n\tjr c, .{tag}_crit_def\n\tld hl, {def_raw}\n.{tag}_crit_def\n"
                f"\tld a, [hli]\n\tld b, a\n\tld c, [hl]\n\tld a, [{atk_lvl}]\n\tcp BASE_STAT_LEVEL\n\tld hl, {atk_mon}\n"
                f"\tjr nc, {dest}\n\tld hl, {atk_raw}\n\tjr {dest}\n")
    sites = [
        ("\tld hl, wBattleMonAttack\n\tcall CheckDamageStatsCritical\n\tjr c, .thickclub\n\n\tld hl, wEnemyDefense\n\tld a, [hli]\n\tld b, a\n\tld c, [hl]\n\tld hl, wPlayerAttack\n\tjr .thickclub\n",
         "wBattleMonAttack", crit_block("pp", "wEnemyMonDefense", "wEnemyDefense", "wEnemyDefLevel", "wBattleMonAttack", "wPlayerAttack", "wPlayerAtkLevel", ".thickclub")),
        ("\tld hl, wBattleMonSpclAtk\n\tcall CheckDamageStatsCritical\n\tjr c, .lightball\n\n\tld hl, wEnemySpDef\n\tld a, [hli]\n\tld b, a\n\tld c, [hl]\n\tld hl, wPlayerSpAtk\n",
         "wBattleMonSpclAtk", crit_block("ps", "wEnemyMonSpclDef", "wEnemySpDef", "wEnemySDefLevel", "wBattleMonSpclAtk", "wPlayerSpAtk", "wPlayerSAtkLevel", ".lightball")),
        ("\tld hl, wEnemyMonAttack\n\tcall CheckDamageStatsCritical\n\tjr c, .thickclub\n\n\tld hl, wPlayerDefense\n\tld a, [hli]\n\tld b, a\n\tld c, [hl]\n\tld hl, wEnemyAttack\n\tjr .thickclub\n",
         "wEnemyMonAttack", crit_block("ep", "wBattleMonDefense", "wPlayerDefense", "wPlayerDefLevel", "wEnemyMonAttack", "wEnemyAttack", "wEnemyAtkLevel", ".thickclub")),
        ("\tld hl, wEnemyMonSpclAtk\n\tcall CheckDamageStatsCritical\n\tjr c, .lightball\n\tld hl, wPlayerSpDef\n\tld a, [hli]\n\tld b, a\n\tld c, [hl]\n\tld hl, wEnemySpAtk\n",
         "wEnemyMonSpclAtk", crit_block("es", "wBattleMonSpclDef", "wPlayerSpDef", "wPlayerSDefLevel", "wEnemyMonSpclAtk", "wEnemySpAtk", "wEnemySAtkLevel", ".lightball")),
    ]
    for old, atk_mon, block in sites:
        head, tail = old.split("\tcall CheckDamageStatsCritical\n\tjr c, ")
        dest = tail.split("\n")[0]
        new = f"\tld a, [wCriticalHit]\n\tand a\n\tjr z, {dest}\n\tld hl, {atk_mon} ; placeholder, replaced below\n" if False else None
        # not a crit: staged stats as before.  A crit: the block below.
        repl = (f"\tld hl, {atk_mon}\n\tld a, [wCriticalHit]\n\tand a\n\tjr z, {dest}\n\n" + block)
        s = sub(s, old, repl)
    # ---- secondary effects with 100 percent never fail
    s = sub(s, "; BUG: Moves with a 100% secondary effect chance will not trigger it in 1/256 uses (see docs/bugs_and_glitches.md)\n\tcall Random\n\tcp [hl]\n\tpop hl\n\tret c\n",
            f"\tld a, [hl] ; {MARK}: a 100 percent chance never fails (fixes the 1 in 256 cartridge bug)\n\tinc a\n\tjr nz, .roll_chance\n\tpop hl\n\tscf\n\tret\n"
            ".roll_chance\n\tcall Random\n\tcp [hl]\n\tpop hl\n\tret c\n")
    # ---- sleep: 1 to 3 lost turns
    s = sub(s, "\tld b, SLP_MASK\n.random_loop\n\tcall Random\n\tand b\n\tjr z, .random_loop\n\tcp SLP_MASK\n\tjr z, .random_loop\n\tinc a\n\tld [de], a\n",
            f"\t; {MARK}: Gen 8 sleep, 1 to 3 lost turns (the counter is the lost turns plus one)\n.random_loop\n\tcall Random\n\tand %11\n\tcp 3\n\tjr nc, .random_loop\n\tadd 2\n\tld [de], a\n")
    # ---- confusion: 33 percent
    s = sub(s, "\t; 50% chance of hitting itself\n\tcall Random\n\tcp 50 percent + 1\n",
            f"\t; 33% chance of hitting itself ({MARK}, Gen 7 and later)\n\tcall Random\n\tcp 33 percent + 1\n", count=2)
    # ---- freeze: 20 percent thaw at the start of the frozen Pokemon's turn, which then acts
    for who, mv in (("Player", "wCurPlayerMove"), ("Enemy", "wCurEnemyMove")):
        tag = who[0].lower()
        old = (f"\tld a, [{mv}]\n\tcp FLAME_WHEEL\n\tjr z, .not_frozen\n\tcp SACRED_FIRE\n\tjr z, .not_frozen\n\n\tld hl, FrozenSolidText\n")
        new = (f"\tld a, [{mv}]\n\tcp FLAME_WHEEL\n\tjr z, .not_frozen\n\tcp SACRED_FIRE\n\tjr z, .not_frozen\n\n"
               f"\t; {MARK}: 20% chance to thaw at the start of the turn, and the thawed Pokemon acts\n\tcall Random\n\tcp 20 percent\n\tjr nc, .{tag}_still_frozen\n"
               f"\tcall BattleCommand_Defrost\n\tjr .not_frozen\n.{tag}_still_frozen\n\tld hl, FrozenSolidText\n")
        s = sub(s, old, new)
    return p, s


def core():
    p = "engine/battle/core.asm"
    s = rd(p)
    if MARK in s:
        return
    # burn 1/16
    s = sub(s, "\tcall Call_PlayBattleAnim_OnlyIfVisible\n\tcall GetEighthMaxHP\n\tld de, wPlayerToxicCount\n",
            f"\tcall Call_PlayBattleAnim_OnlyIfVisible\n\tld a, BATTLE_VARS_STATUS ; {MARK}: burn takes 1/16, poison 1/8\n\tcall GetBattleVar\n\tbit BRN, a\n"
            "\tjr z, .eighth_hp\n\tcall GetSixteenthMaxHP\n\tjr .got_hp_fraction\n.eighth_hp\n\tcall GetEighthMaxHP\n.got_hp_fraction\n\tld de, wPlayerToxicCount\n")
    # sandstorm 1/16
    s = sub(s, "\tcall SwitchTurnCore\n\tcall GetEighthMaxHP\n\tcall SubtractHPFromUser\n\n\tld hl, SandstormHitsText\n",
            f"\tcall SwitchTurnCore\n\tcall GetSixteenthMaxHP ; {MARK}: sandstorm takes 1/16\n\tcall SubtractHPFromUser\n\n\tld hl, SandstormHitsText\n")
    # paralysis speed x0.5: drop the second shift of both copies
    old = "\tsrl a\n\trr b\n\tsrl a\n\trr b\n\tld [hli], a\n\tor b\n"
    assert s.count(old) == 2, s.count(old)
    s = s.replace(old, f"\tsrl a ; {MARK}: paralysis halves speed (Gen 7 and later)\n\trr b\n\tld [hli], a\n\tor b\n")
    # no thaw between turns any more (CheckPlayerTurn and CheckEnemyTurn roll it)
    s = sub(s, "HandleDefrost:\n", f"HandleDefrost:\n\tret ; {MARK}: thawing is rolled at the start of the frozen Pokemon's own turn (effect_commands.asm)\n\n")
    wr(p, s)


def protect():
    p = "engine/battle/move_effects/protect.asm"
    s = rd(p)
    if MARK in s:
        return
    old = ("; Halve the chance of a successful Protect for each consecutive use.\n\n\tld b, $ff\n\tld a, [de]\n\tld c, a\n.loop\n\tld a, c\n\tand a\n\tjr z, .done\n\tdec c\n\n"
           "\tsrl b\n\tld a, b\n\tand a\n\tjr nz, .loop\n\tjr .failed\n.done\n")
    new = (f"; {MARK}: the chance of a successful Protect is divided by three for each consecutive use (Gen 8).\n\n\tld b, $ff\n\tld a, [de]\n\tld c, a\n.loop\n\tld a, c\n\tand a\n\tjr z, .done\n\tdec c\n\n"
           "\tpush bc\n\tld a, b\n\tld b, 0\n.div3\n\tsub 3\n\tjr c, .div3_done\n\tinc b\n\tjr .div3\n.div3_done\n\tld a, b\n\tpop bc\n\tld b, a\n"
           "\tand a\n\tjr nz, .loop\n\tjr .failed\n.done\n")
    s = sub(s, old, new)
    wr(p, s)


def items():
    p = "data/items/attributes.asm"
    s = rd(p)
    n = len(re.findall(r"HELD_\w+_BOOST, 10,", s))
    if n == 0:
        return
    s = re.sub(r"(HELD_\w+_BOOST), 10,", r"\1, 20,", s)
    wr(p, s)
    print("type boosting items +20 percent:", n)


def rules1b():
    """Second batch: Rock types in a sandstorm, Gen 8 priority order, fixed Hidden Power, Waterfall flinch."""
    p = "engine/battle/effect_commands.asm"
    s = rd(p)
    if "HC_SandstormSpDefBoostEnemy" not in s:
        tail = "\tld a, [hli]\n\tld b, a\n\tld c, [hl]\n"
        s = sub(s, ".special\n\tld hl, wEnemyMonSpclDef\n" + tail + "\n\tld a, [wEnemyScreens]\n",
                ".special\n\tld hl, wEnemyMonSpclDef\n" + tail + "\tcall HC_SandstormSpDefBoostEnemy ; HC-ENGINE\n\n\tld a, [wEnemyScreens]\n")
        s = sub(s, ".ps_crit_def\n" + tail, ".ps_crit_def\n" + tail + "\tcall HC_SandstormSpDefBoostEnemy ; HC-ENGINE\n")
        s = sub(s, ".special\n\tld hl, wBattleMonSpclDef\n" + tail + "\n\tld a, [wPlayerScreens]\n",
                ".special\n\tld hl, wBattleMonSpclDef\n" + tail + "\tcall HC_SandstormSpDefBoostPlayer ; HC-ENGINE\n\n\tld a, [wPlayerScreens]\n")
        s = sub(s, ".es_crit_def\n" + tail, ".es_crit_def\n" + tail + "\tcall HC_SandstormSpDefBoostPlayer ; HC-ENGINE\n")
        helpers = (
            "; HC-ENGINE: in a sandstorm the Special Defense of Rock types is x1.5 (Gen 4 and later). bc = special defence, hl is kept.\n"
            "HC_SandstormSpDefBoostEnemy:\n\tld a, [wBattleWeather]\n\tcp WEATHER_SANDSTORM\n\tret nz\n\tld a, [wEnemyMonType1]\n\tcp ROCK\n\tjr z, HC_BoostBC\n"
            "\tld a, [wEnemyMonType2]\n\tcp ROCK\n\tret nz\n\tjr HC_BoostBC\n\n"
            "HC_SandstormSpDefBoostPlayer:\n\tld a, [wBattleWeather]\n\tcp WEATHER_SANDSTORM\n\tret nz\n\tld a, [wBattleMonType1]\n\tcp ROCK\n\tjr z, HC_BoostBC\n"
            "\tld a, [wBattleMonType2]\n\tcp ROCK\n\tret nz\n\nHC_BoostBC:\n\tpush hl\n\tld h, b\n\tld l, c\n\tsrl b\n\trr c\n\tadd hl, bc\n\tld b, h\n\tld c, l\n\tpop hl\n\tret\n\n")
        s = sub(s, "TruncateHL_BC:\n", helpers + "TruncateHL_BC:\n")
        wr(p, s)
    # priorities: Roar and Whirlwind -6, Counter and Mirror Coat -5, Vital Throw -1, normal 0, priority moves +1, Extreme Speed +2, Protect and Endure +4
    p = "engine/battle/core.asm"
    s = rd(p)
    if "Extreme Speed" not in s:
        s = sub(s, "; Return the priority (0-3) of move a.\n\n\tld b, a\n\n\t; Vital Throw goes last.\n\tcp VITAL_THROW\n\tld a, 0\n\tret z\n",
                f"; Return the priority (0-7) of move a. {MARK}: Roar and Whirlwind 0, Counter and Mirror Coat 1, Vital Throw 2, normal moves 3,\n; priority moves 4, Extreme Speed 5, Protect and Endure 7 (Gen 8: -6, -5, -1, 0, +1, +2, +4).\n\n\tld b, a\n\n"
                "\tcp VITAL_THROW\n\tld a, 2\n\tret z\n\tld a, b\n\tcp EXTREMESPEED ; Extreme Speed is +2\n\tld a, 5\n\tret z\n")
        wr(p, s)
    p = "constants/battle_constants.asm"
    s = rd(p)
    if "DEF BASE_PRIORITY EQU 1" in s:
        wr(p, s.replace("DEF BASE_PRIORITY EQU 1", "DEF BASE_PRIORITY EQU 3 ; HC-ENGINE: see GetMovePriority"))
    p = "data/moves/effects_priorities.asm"
    s = rd(p)
    if MARK not in s:
        wr(p, "MoveEffectPriorities: ; HC-ENGINE: Gen 8 order, see GetMovePriority\n\tdb EFFECT_PROTECT,      7\n\tdb EFFECT_ENDURE,       7\n\tdb EFFECT_PRIORITY_HIT, 4\n"
               "\tdb EFFECT_FORCE_SWITCH, 0\n\tdb EFFECT_COUNTER,      1\n\tdb EFFECT_MIRROR_COAT,  1\n\tdb -1\n")
    # Hidden Power: fixed power 60 (Gen 6 and later), the type still comes from the DVs
    p = "engine/battle/hidden_power.asm"
    s = rd(p)
    if MARK not in s:
        s = sub(s, "; Divide by 2 and add 30 + 1\n\tsrl a\n\tadd 30\n\tinc a\n", f"; {MARK}: fixed power 60 (Gen 6 and later)\n\tld a, 60\n")
        wr(p, s)
    # Waterfall: 20 percent flinch
    p = "data/moves/moves.asm"
    s = rd(p)
    m = re.search(r"^\tmove WATERFALL,\s*EFFECT_NORMAL_HIT,\s*80, WATER,\s*100, 15,\s*0$", s, re.M)
    if m:
        s = s.replace(m[0], re.sub(r"EFFECT_NORMAL_HIT,   ?", "EFFECT_FLINCH_HIT,    ", m[0])[:-1] + "20")
        wr(p, s)


def main():
    if MARK not in rd("engine/battle/effect_commands.asm"):
        p, s = effect_commands()
        wr(p, s)
        print("effect_commands: crit, 100 percent secondaries, sleep, confusion, freeze")
    core()
    protect()
    items()
    rules1b()


if __name__ == "__main__":
    main()
