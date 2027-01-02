#!/usr/bin/env python3
"""The move tutor of the healing centres (beta 1 review 13): relearn over a forgotten move, learn into an empty slot, back out at every
step, and a Pokemon with nothing to remember.  After each the script must be over, the player back in the room and the moves as expected.

usage: test_reminder.py ROM
ROM: any test ROM with CTHULUDON at level 100 (testbuild.sh NAME TEST_MON=CTHULUDON TEST_LEVEL=100 TEST_REVEALED=1 TEST_ITEMS=1); its
debug spawn is repointed into a healing centre in a copy.  Prints PASS or FAIL."""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.environ.setdefault("SHOTS", "/home/claude/scratch/reminder_test")
from areamodel import World  # noqa: E402
from test_walk import Walker, find_ids  # noqa: E402

OUT = os.environ["SHOTS"]
CENTRE, SPOT = "TithePokecenter1", (7, 5)  # the tutor stands at (7, 2)
LIGATURES = {0xd0: "'d", 0xd1: "'l", 0xd2: "'m", 0xd3: "'r", 0xd4: "'s", 0xd5: "'t", 0xd6: "'v", 0x7f: " ", 0xe0: "'", 0xe6: "?", 0xe8: "."}
MOVES_AT = 2  # offsets into the party struct
LEVEL_AT = 31


def repoint(rom, world):
    """Copy the ROM with its debug spawn inside the healing centre."""
    ids = {v: k for k, v in find_ids(world).items()}
    sym = os.path.splitext(rom)[0] + ".sym"
    for ln in open(sym):
        p = ln.split()
        if len(p) == 2 and p[1] == "SpawnPoints":
            bank, addr = (int(v, 16) for v in p[0].split(":"))
    at = bank * 0x4000 + (addr & 0x3FFF) + 4  # SPAWN_DEBUG is the second entry
    data = bytearray(open(rom, "rb").read())
    data[at:at + 4] = bytes([*ids[CENTRE], *SPOT])
    os.makedirs(OUT, exist_ok=True)
    path = f"{OUT}/case.gbc"
    open(path, "wb").write(data)
    shutil.copy(sym, f"{OUT}/case.sym")
    return path


class Tutor:
    def __init__(self, rom):
        self.wk = Walker(rom)
        self.t = self.wk.t
        self.t.tick(100)
        self.wk.press_dir("up")
        self.wk.press_dir("up")

    def mon(self, off):
        bank = max(self.t.sym["wPartyMon1"][0], 1)
        return bank, self.t.addr("wPartyMon1") + off

    def moves(self):
        return [self.t.pb.memory[self.mon(MOVES_AT + k)] for k in range(4)]

    def text(self):
        """The speech box, decoded from the tilemap."""
        rows = []
        for row in (14, 16):
            s = ""
            for col in range(1, 19):
                c = self.t.mem("wTilemap", row * 20 + col)
                if 0x80 <= c < 0x9a:
                    s += chr(ord("A") + c - 0x80)
                elif 0xa0 <= c < 0xba:
                    s += chr(ord("a") + c - 0xa0)
                else:
                    s += LIGATURES.get(c, "~")
            rows.append(s.strip(" ~"))
        return " ".join(rows).strip()

    def press(self, key, wait=90):
        self.t.press(key, 4, wait)

    def talk(self):
        """Talk to the tutor up to the yes or no."""
        for _ in range(3):
            self.press("a")

    def to_list(self):
        self.talk()
        self.press("a")  # yes
        self.press("a", 140)  # the first Pokemon

    def run_to_end(self, limit=16):
        """Press A until the script is over; returns what the boxes said."""
        said = []
        for _ in range(limit):
            if not self.t.mem("wScriptRunning"):
                break
            s = self.text()
            if s and (not said or said[-1] != s):
                said.append(s)
            self.press("a", 120)
        self.t.tick(60)
        return " / ".join(said)


def main():
    world = World()
    tu = Tutor(repoint(sys.argv[1], world))
    t = tu.t
    failed = []

    def check(name, said, moves, words):
        bad = []
        if t.mem("wScriptRunning"):
            bad.append("the script never ended")
        if tu.wk.state()[1:] != (7, 3):
            bad.append(f"the player is at {tu.wk.state()[1:]}")
        if tu.moves() != moves:
            bad.append(f"moves {tu.moves()}, expected {moves}")
        if words not in said:
            bad.append(f"did not say {words!r}: {said}")
        t.shot(f"{OUT}/{name.replace(' ', '_')}.png", 2)
        print(("ok   " if not bad else "FAIL ") + name + ("" if not bad else ": " + "; ".join(bad)), flush=True)
        failed.extend(bad)

    before = tu.moves()
    later = "Come back"

    tu.talk()
    tu.press("a")
    tu.press("b", 140)
    check("back out of the party screen", tu.run_to_end(), before, later)

    tu.to_list()
    tu.press("b", 140)
    check("back out of the list", tu.run_to_end(), before, later)

    tu.to_list()
    for _ in range(30):
        t.press("down", 4, 14)
    tu.press("a", 140)
    check("the CANCEL row", tu.run_to_end(), before, later)

    tu.talk()
    tu.press("b", 60)
    check("no to the offer", tu.run_to_end(), before, later)

    tu.to_list()
    tu.press("a")
    for _ in range(12):
        if "room for" in tu.text():  # the page with the yes or no on it
            break
        tu.press("a", 120)
    tu.press("b", 120)  # no, keep all four
    check("refuse to forget", tu.run_to_end(), before, later)

    tu.to_list()
    tu.press("a")  # the first move on the list
    said = tu.run_to_end(30)
    taught = tu.moves()[0]
    check("relearn over the first move", said, [taught] + before[1:], "never left")
    if taught == before[0]:
        failed.append("the first move did not change")
        print("FAIL the first move did not change")

    now = tu.moves()
    t.pb.memory[tu.mon(MOVES_AT + 3)] = 0
    tu.to_list()
    tu.press("a")
    said = tu.run_to_end()
    filled = tu.moves()[3]
    check("learn into an empty slot", said, now[:3] + [filled], "never left")
    if not filled:
        failed.append("the empty slot stayed empty")
        print("FAIL the empty slot stayed empty")

    now = tu.moves()
    t.pb.memory[tu.mon(LEVEL_AT)] = 0
    tu.talk()
    tu.press("a")
    tu.press("a", 140)
    check("nothing to remember", tu.run_to_end(), now, "forgotten")

    t.stop()
    print("FAIL" if failed else "PASS")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
