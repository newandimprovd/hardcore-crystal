#!/usr/bin/env python3
"""What an artist needs to know before drawing a hand drawn species.  usage: handinfo.py NAME [NAME ...]
Prints the line, the stage, the types, the dex text, the earlier forms with the filled area of their pictures and the palette the line gives the picture."""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
import gen  # noqa: E402
import ladder  # noqa: E402

TARGET = {3: "1300 to 1500", 4: "1700 to 2000"}


def dex_text(name):
    txt = open(os.path.join(HERE, "..", "roster", "roster_data.py")).read()
    m = re.search(r'N\("%s",[^\n]*\n\s*"([^"]*)"' % name, txt)
    return m[1] if m else ""


def main():
    roster = json.load(open(os.path.join(ROOT, "tools/hardcore/roster/roster_out.json")))
    by = {}
    for x in roster:
        by.setdefault(x["line"], []).append(x)
    for nm in [a.upper() for a in sys.argv[1:]]:
        me = next(x for x in roster if x["const"] == nm)
        ln = sorted(by[me["line"]], key=lambda m: m["stage"])
        print("=" * 70)
        print(nm, "stage", me["stage"], "of the", me["line"], "line, types", "/".join(me["types"]))
        print("dex text:", dex_text(nm))
        print("target filled area of the front picture:", TARGET.get(me["stage"], "?"))
        for m in ln:
            p = os.path.join(ROOT, "gfx", "pokemon", m["const"].lower(), "front.png")
            print("  stage", m["stage"], m["const"].ljust(11), "new" if m["new"] else "vanilla", "area", ladder.area_of(os.path.join(ladder.REF, "gfx", "pokemon", m["const"].lower(), "front.png")) if not m["new"] else "(yours)",
                  "picture:", os.path.join(ladder.REF, "gfx", "pokemon", m["const"].lower(), "front.png") if not m["new"] else "")
        pal = gen.palette(gen.RECIPES[nm], name=nm)
        print("palette (index 1 body, 2 accent and shade):", pal[1], pal[2])


if __name__ == "__main__":
    main()
