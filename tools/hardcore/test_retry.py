#!/usr/bin/env python3
"""Lose a story fight on purpose, come back and check it is still there (beta 1 review: some mandatory battles never happened again).
The squares picked are ones whose roads were turned on 31 December.

usage: test_retry.py ROM [case ...]
ROM: any test ROM with god mode items (testbuild.sh NAME TEST_MON=CTHULUDON TEST_LEVEL=100 TEST_REVEALED=1 TEST_ITEMS=1); its debug
spawn is repointed in a copy for each case.  Prints PASS or FAIL."""
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.environ["WALK_GOD"] = "1"
os.environ.setdefault("SHOTS", "/home/claude/scratch/retry")
from areamodel import World  # noqa: E402
from test_walk import ROOT, Walker, find_ids, give, heal  # noqa: E402

OUT = os.environ["SHOTS"]
# name: (square, its Pokecenter, flag that only a won duel sets, how the duel starts)
CASES = {
    "crowley": ("TithePlaza4", "TithePokecenter4", "EVENT_NAMED_CROWLEY_PAID", "road"),
    "rival": ("TithePlaza2", "TithePokecenter2", "EVENT_NAMED_RIVAL1_DONE", "road"),
    "steiner": ("GrovePlaza4", "GrovePokecenter4", "EVENT_NAMED_STEINER2_PAID", "talk"),
    "cioran": ("LotusPlaza4", "LotusPokecenter4", "EVENT_NAMED_CIORAN2_PAID", "talk"),
}


class Loser(Walker):
    """A walker that throws exactly one fight: the first one after `lose_next` is set."""

    def __init__(self, rom):
        self.seen_duels = []  # (trainer class, trainer id, thrown on purpose)
        self.thrown = False
        super().__init__(rom)

    def menu_hook(self, ctx):
        if self.die:
            self.thrown = True
        duel = (self.t.mem("wTempTrainerClass"), self.t.mem("wTempTrainerID"), self.die)
        if not self.seen_duels or self.seen_duels[-1] != duel:
            self.seen_duels.append(duel)
        super().menu_hook(ctx)

    def settle(self, limit=3000):
        r = super().settle(limit)
        if self.thrown and not self.t.mem("wBattleMode") and not self.t.mem("wScriptRunning"):
            self.die = False
        return r


def flag(wk, name):
    for ln in open(os.path.join(ROOT, "constants/area_event_flags.asm")):
        m = re.match(rf"DEF {name} EQU (\d+)", ln)
        if m:
            n = int(m[1])
            return bool(wk.t.mem("wEventFlags", n // 8) >> (n % 8) & 1)
    raise KeyError(name)


def repoint(rom, world, square, center):
    """Copy the ROM with its debug spawn just outside the square's Pokecenter."""
    ids = {v: k for k, v in find_ids(world).items()}
    sym = os.path.splitext(rom)[0] + ".sym"
    for ln in open(sym):
        p = ln.split()
        if len(p) == 2 and p[1] == "SpawnPoints":
            bank, addr = (int(v, 16) for v in p[0].split(":"))
    at = bank * 0x4000 + (addr & 0x3FFF) + 4  # SPAWN_DEBUG is the second entry
    mp = world.maps[square]
    x, y = next((x, y) for x, y, dest, _ in mp.warps if world.consts.get(dest) and world.consts[dest].name == center)
    data = bytearray(open(rom, "rb").read())
    data[at:at + 4] = bytes([*ids[square], x, y + 1])
    os.makedirs(OUT, exist_ok=True)
    path = f"{OUT}/case.gbc"
    open(path, "wb").write(data)
    shutil.copy(sym, f"{OUT}/case.sym")
    return path


def run(rom, name):
    square, center, paid, how = CASES[name]
    world = World()
    wk = Loser(repoint(rom, world, square, center))
    mp = wk.w.maps[square]
    # the road in and the road out, from the plan of the city: the square's neighbours, lower street number first
    ways = sorted((other for other, _ in mp.conns.values()), key=lambda n: (int(re.search(r"\d+$", n)[0]), "Street" in n))
    back, onward = ways[0], ways[-1]
    bad = []
    try:
        if not (wk.go(center) and heal(wk, center) and wk.go(square)):
            return ["could not set the respawn point"]
        wk.die = True
        if how == "road":
            wk.go(back)  # crossing the trigger row starts the fight, which is thrown; the way back across it must start it again
        else:
            give(wk, square, "")
        if not wk.thrown:
            bad.append("no fight happened")
        elif how == "talk":
            if flag(wk, paid):
                bad.append("the duel counts as won after losing it")
            wk.die = False
            give(wk, square, "")
        wk.die = False
        wk.settle()
        duels = [d for d in wk.seen_duels]
        lost = next((d for d in duels if d[2]), None)
        if lost and not any(d[:2] == lost[:2] and not d[2] for d in duels):
            bad.append("the same opponent never came back")
        if not flag(wk, paid):
            bad.append(f"{paid} not set after the second try")
        if not wk.go(onward):
            bad.append(f"the road on to {onward} stayed shut")
        wk.t.shot(f"{OUT}/{name}.png", 3)
        print(f"  {name}: duels (class, id, thrown) {duels}")
    finally:
        wk.t.stop()
    return bad


def main():
    rom = sys.argv[1]
    names = sys.argv[2:] or list(CASES)
    failed = False
    for name in names:
        bad = run(rom, name)
        print("RESULT", name, "ok" if not bad else "; ".join(bad), flush=True)
        failed = failed or bool(bad)
    print("FAIL" if failed else "PASS")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
