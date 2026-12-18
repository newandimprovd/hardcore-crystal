#!/usr/bin/env python3
"""The second box of the plain talkers (areas/world.py): the tier from HC_WorldTier decides whether an NPC says one more thing, and what.

usage: test_world_remarks.py ROM FACING   ROM built with testbuild.sh TEST_MAP=<a map with a plain talker> TEST_X/TEST_Y=<the cell next to him>,
LATE_ONLY=1 for Dis (only the late tier shows).  FACING is the direction the talker is in (up, down, left, right).  For each of the three tiers (early: 0 kills; mid: 60 kills; late: tidal wave flag)
the player talks to him and every text page is saved as a picture in SHOTS (default /home/claude/scratch/wrem).  Checks that early has the fewest
pages, mid and late each have more pages than early and differ from each other, and the game is free to move again afterwards."""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gbtest import T  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(HERE))
rom, facing = sys.argv[1], sys.argv[2]
shots = os.environ.get("SHOTS", "/home/claude/scratch/wrem")
os.makedirs(shots, exist_ok=True)
t = T(rom)
pb = t.pb


def flag_number(name):
    from test_walk import const_table
    return const_table("constants/event_flags.asm")[name]


def set_flag(name, on):
    n = flag_number(name)
    cur = t.mem("wEventFlags", n // 8)
    cur = (cur | (1 << (n % 8))) if on else (cur & ~(1 << (n % 8)))
    t.poke("wEventFlags", cur, n // 8)


for i in range(600):
    pb.button("a" if i % 2 else "start", 4)
    t.tick(20)
    if t.mem("wMapGroup") and t.mem("wXCoord"):
        break
t.tick(200)
print("start", t.where(), flush=True)
bad = []


CH = {0x7F: " ", 0xE8: ".", 0xF4: ",", 0xE0: "'", 0xE7: "!", 0xE6: "?", 0xE3: "-"}
for i in range(26):
    CH[0x80 + i] = chr(65 + i)
    CH[0xA0 + i] = chr(97 + i)


def read_box():
    rows = []
    for r in (14, 16):
        raw = t.mem("wTilemap", r * 20 + 1, 18)
        rows.append("".join(CH.get(b, "#") for b in raw).rstrip())
    return " / ".join(rows)


def talk(tag):
    """Talks once and presses A until the script has ended.  Returns the distinct text pages in order."""
    pb.button(facing, 4)
    t.tick(20)
    pages = []
    pb.button("a", 4)
    t.tick(30)
    for step in range(80):
        for _ in range(8):  # the script needs a moment to end after the last A: do not press again while it still might
            t.tick(10)
            if not t.mem("wScriptRunning"):
                break
        if not t.mem("wScriptRunning"):
            break
        box = read_box()
        if box.strip(" /") and (not pages or pages[-1] != box):
            pages.append(box)
            t.shot(f"{shots}/{tag}_{len(pages):02d}.png", 3)
        pb.button("a", 4)
    t.tick(30)
    if t.mem("wScriptRunning"):
        bad.append(f"{tag}: the script never ended")
    return pages


k0 = t.mem("wHCKillCount", 0, 2)
res = {}
for tag, kills, tide in (("early", 0, False), ("mid", 60, False), ("late", 60, True)):
    t.poke("wHCKillCount", kills & 255, 0)
    t.poke("wHCKillCount", kills >> 8, 1)
    set_flag("EVENT_HC_TIDAL_WAVE", tide)
    res[tag] = talk(tag)
    print(tag, "pages", len(res[tag]), flush=True)
    for pg in res[tag]:
        print("   ", pg, flush=True)
if os.environ.get("LATE_ONLY"):  # Dis and the other areas only reached after the tidal wave: the mid tier must add nothing
    if not len(res["mid"]) < len(res["late"]):  # a giver's first talk (the gift) makes early longer than mid, so compare with late
        bad.append("mid tier should add nothing in a late only area")
elif not len(res["mid"]) > len(res["early"]):
    bad.append("mid tier added no pages")
if not os.environ.get("LATE_ONLY") and not len(res["late"]) > len(res["early"]):
    bad.append("late tier added no pages")
if not os.environ.get("LATE_ONLY") and res["mid"] == res["late"]:
    bad.append("mid and late show the same text")
print("PASS" if not bad else f"FAIL {bad}")
sys.exit(0 if not bad else 1)
