#!/usr/bin/env python3
"""The CORKBOARD as a Fame Checker (beta 1 review 5): the list of people with unknown ones hidden, one person's six pins, a quote read to its
end, a locked pin, and back out to the map with control returned.  Then an ordinary talker whose line is a pin: hearing him sets it and says
so, once.  Also review 1: the map screen must be handed back whole.

usage: test_cork.py TESTROM   (any test ROM, e.g. testbuild.sh cork with the default spawn)"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
OUT = os.environ.setdefault("SHOTS", "/home/claude/scratch/cork_test")
os.makedirs(OUT, exist_ok=True)
import test_walk  # noqa: E402
import test_purg as P  # noqa: E402
import test_reminder as R  # noqa: E402
from areamodel import World  # noqa: E402

TALKER, STAND, PIN = "TitheStreet5Pokecenter", (1, 7), "EVENT_CORK_1"  # the patient at (1, 6) talks about a blessed sock
bad = []


def check(label, ok, info=""):
    print(("ok   " if ok else "FAIL ") + label, "" if ok else info, flush=True)
    if not ok:
        bad.append(label)


def row(t, r, a=1, b=19):
    out = ""
    for c in range(a, b):
        v = t.mem("wTilemap", r * 20 + c)
        if 0x80 <= v < 0x9a:
            out += chr(65 + v - 0x80)
        elif 0xa0 <= v < 0xba:
            out += chr(97 + v - 0xa0)
        elif v >= 0xf6:
            out += str(v - 0xf6)
        else:
            out += {0x7f: " ", 0xf3: "/", 0xe6: "?", 0xe8: ".", 0xed: ">", 0xea: "é"}.get(v, "~")
    return out.strip(" ~")


def box(t):
    return row(t, 14) + " | " + row(t, 16)


def main():
    R.CENTRE, R.SPOT, R.OUT = TALKER, STAND, OUT + "/case"
    wk = test_walk.Walker(R.repoint(sys.argv[1], World()))
    t = wk.t
    t.tick(100)

    def key(k, wait=60):
        t.pb.button(k, 4)
        t.tick(wait)

    # ---- the talker: pin him with the board in the bag
    item = test_walk.const_table("constants/item_constants.asm")["CORKBOARD"]
    n = t.mem("wNumKeyItems")
    t.poke("wKeyItems", item, n)
    t.poke("wKeyItems", 0xFF, n + 1)
    t.poke("wNumKeyItems", n + 1)
    wk.press_dir("up")

    def talk():
        key("a", 120)
        said = []
        for _ in range(12):
            if not t.mem("wScriptRunning"):
                break
            said.append(box(t))
            key("a", 100)
        return " ".join(said)

    before = P.flag_get(t, PIN)
    said = talk()
    check("hearing him pins it and says so", not before and P.flag_get(t, PIN) and "Pinned to the" in said, said)
    said = talk()
    check("the second time says nothing of it", "sock" in said and "Pinned" not in said, said)

    # ---- the board itself, opened the way the item does it (a queued script)
    for f in ("EVENT_LORE_STEINER", "EVENT_LORE_STEINER3"):
        P.flag_set(t, f)
    armed = [True]

    def fake_start_menu(ctx):
        if not armed[0]:
            return
        armed[0] = False
        bank, addr = t.sym["CorkboardScript"]
        t.poke("wQueuedScriptBank", bank)
        t.poke("wQueuedScriptAddr", addr & 0xFF)
        t.poke("wQueuedScriptAddr", addr >> 8, 1)
        t.poke("hMenuReturn", 0x80)
        rf = t.pb.register_file
        sp = rf.SP
        rf.PC = t.pb.memory[sp] | (t.pb.memory[sp + 1] << 8)  # a ret
        rf.SP = sp + 2

    t.hook("StartMenu", fake_start_menu)
    key("start", 150)
    names = [row(t, 4 + 2 * k, 9, 19) for k in range(6)]
    check("the list: the title and the count", "CORKBOARD" in row(t, 1) and "3/72" in row(t, 1), row(t, 1))
    check("the list: known people named, unknown ones hidden", names[0] == "MR POKéMON" and names[1] == "??????" and names[2] == "STEINER", names)
    t.shot(f"{OUT}/list.png", 3)
    key("down", 60)
    key("a", 90)
    check("a person nobody has mentioned does not open", "CORKBOARD" in row(t, 1), row(t, 1))
    key("down", 60)
    key("a", 100)
    title = row(t, 14)
    check("STEINER opens on his first pin", row(t, 1, 8, 19) == "STEINER" and title == "WARM AND COLD" and row(t, 16) == "Tithe City", box(t))
    t.shot(f"{OUT}/person.png", 3)
    key("a", 100)
    pages = []
    for _ in range(20):
        if row(t, 14) == title:
            break
        pages.append(box(t))
        key("a", 90)
    check("the quote reads to its end and comes back", "Lucifer" in " ".join(pages) and "West" in " ".join(pages), pages)
    key("right", 40)
    check("a pin not heard yet says so", row(t, 14) == "NOT PINNED YET", box(t))
    key("a", 60)
    check("and A does nothing on it", row(t, 14) == "NOT PINNED YET", box(t))
    key("b", 100)
    check("B goes back to the list", "CORKBOARD" in row(t, 1), row(t, 1))
    key("b", 150)
    wk.settle()
    check("B leaves for the map", not wk.busy(), t.mem("wScriptRunning"))
    # Beta 1 review 1: the script once ended with the screen still in text mode, and the next steps drew letters over the town
    check("the map screen is handed back", not t.mem("wStateFlags") & 0x40, hex(t.mem("wStateFlags")))
    at = wk.state()
    wk.press_dir("down")
    wk.press_dir("right")
    check("and the player can walk", wk.state() != at, str(wk.state()))
    t.shot(f"{OUT}/after.png", 3)
    t.stop()
    print("PASS" if not bad else "FAIL: " + ", ".join(bad))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
