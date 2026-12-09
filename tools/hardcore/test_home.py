#!/usr/bin/env python3
"""Roadside homes (alpha 3.4): stands in front of the door of a home in a glade of a street, walks in, talks to the resident (the first words of the generated
text must appear on the screen) and walks out again to the street.
usage: test_home.py ROM      ROM built like testbuild.sh home TEST_MAP=<const> TEST_X=<x> TEST_Y=<y> (tools/hardcore/home_spawn.py prints the three) TEST_MON=CTHULUDON TEST_LEVEL=100 TEST_REVEALED=1"""
import os
import re
import subprocess
import sys
import faulthandler

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
faulthandler.dump_traceback_later(400, exit=True)
from gbtest import T  # noqa: E402

const, x, y = subprocess.check_output([sys.executable, os.path.join(HERE, "home_spawn.py")], text=True).split()
street = "".join(w.capitalize() for w in re.split(r"_", const)).replace("Street", "Street")
fn = os.path.join(ROOT, "maps/gen", street + ".asm")
home = re.search(r"warp_event\s+%s,\s*%d,\s*(\w+_HOME\d*)," % (x, int(y) - 1), open(fn).read())[1]
home_label = "".join(w.capitalize() for w in home.split("_"))
asm = open(os.path.join(ROOT, "maps/gen", home_label + ".asm")).read()
first = re.search(r"%sNpc0Text:\n\ttext \"([^\"]+)\"" % home_label, asm)[1]
print("home", home_label, "first words:", first, flush=True)

CH = {0x7F: " ", 0xE8: ".", 0xE7: "!", 0xE6: "?", 0xF4: ",", 0xE0: "'"}
CH.update({0x80 + i: chr(65 + i) for i in range(26)})
CH.update({0xA0 + i: chr(97 + i) for i in range(26)})
t = T(sys.argv[1])
pb = t.pb
for i in range(600):
    pb.button("a" if i % 2 else "start", 4)
    t.tick(20)
    if t.mem("wMapGroup") and t.mem("wXCoord"):
        break
t.tick(200)


def screen():
    base = t.sym["wTilemap"][1]
    return "\n".join("".join(CH.get(pb.memory[base + r * 20 + c], "~") for c in range(20)).replace("~", " ").strip() for r in range(18))


bad = []
start = (t.mem("wMapGroup"), t.mem("wMapNumber"))
for _ in range(2):
    pb.button("up", 8)
    t.tick(40)
inside = (t.mem("wMapGroup"), t.mem("wMapNumber"))
print("inside", inside, flush=True)
if inside == start:
    bad.append("the door did not lead anywhere")
else:
    for _ in range(5):
        pb.button("up", 8)
        t.tick(30)
    pb.button("a", 4)
    t.tick(90)
    shown = screen()
    print(shown, flush=True)
    if first[:12] not in shown:
        bad.append("the resident did not speak: %r not on the screen" % first[:12])
    for _ in range(20):
        pb.button("b", 4)
        t.tick(40)
    for _ in range(6):
        pb.button("down", 24)
        t.tick(24)
    out = (t.mem("wMapGroup"), t.mem("wMapNumber"))
    print("after walking out", out, flush=True)
    if out != start:
        bad.append("the way out did not lead back to the street")
print("PASS" if not bad else f"FAIL {bad}")
sys.exit(0 if not bad else 1)
