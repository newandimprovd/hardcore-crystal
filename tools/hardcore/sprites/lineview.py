#!/usr/bin/env python3
"""Shows evolution lines as rows of their four stages at their real relative sizes (every picture on a 56 pixel cell, ground line aligned).

usage: lineview.py OUT.png LINE [LINE ...] [--scale N] [--live]
LINE is a roster line name (MEOWTH, EKANS ...).  Vanilla stages come from the repo pictures, new stages from the repo pictures too, or with --live
rendered now from the recipes or the hand drawn module (so a change can be judged before the whole set is rebuilt); with --live the vanilla stages
come from the untouched pret checkout at their true size, not from the repo pictures the size ladder may have shrunk."""
import json
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))


def first_frame(path):
    im = Image.open(path)
    w = im.size[0]
    c = im.crop((0, 0, w, w)).convert("RGBA")
    pal = im.getpalette()
    idx = np.array(im.crop((0, 0, w, w)).convert("P"))
    out = np.zeros((56, 56, 4), np.uint8)
    off = (56 - w) // 2
    for y in range(w):
        for x in range(w):
            i = idx[y, x]
            out[y + (56 - w), x + off] = (*pal[i * 3:i * 3 + 3], 255)
    return out, int((idx != 0).sum())


def live_frame(name):
    import gen
    import handart
    handart.load_all()
    gen.load_sizes = lambda: {}
    rec = gen.RECIPES[name]
    if handart.is_hand(name):
        img = gen.render(name)[0][0]
    else:
        img = gen.make_rig(rec, name).render("front")
    pal = gen.palette(rec, name=name)
    out = np.zeros((56, 56, 4), np.uint8)
    for y in range(56):
        for x in range(56):
            out[y, x] = (*pal[img[y, x]], 255)
    return out, int((img != 0).sum())


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    scale = 3
    if "--scale" in sys.argv:
        scale = int(sys.argv[sys.argv.index("--scale") + 1])
        args = [a for a in args if a != str(scale)]
    live = "--live" in sys.argv
    out_path, names = args[0], [a.upper() for a in args[1:]]
    roster = json.load(open(os.path.join(ROOT, "tools/hardcore/roster/roster_out.json")))
    by = {}
    for x in roster:
        by.setdefault(x["line"], []).append(x)
    cell = 56 * scale
    sheet = Image.new("RGBA", (4 * cell + 10, len(names) * (cell + 14) + 4), (60, 90, 130, 255))
    d = ImageDraw.Draw(sheet)
    for r, ln in enumerate(names):
        ms = sorted(by[ln], key=lambda m: m["stage"])
        areas = []
        for c, m in enumerate(ms[:4]):
            if m["new"] and live:
                arr, a = live_frame(m["const"])
            else:
                base = os.path.join(os.path.abspath("/home/claude/pret_ref") if (live and not m["new"]) else ROOT, "gfx", "pokemon", m["const"].lower(), "front.png")
                arr, a = first_frame(base)
            areas.append(a)
            im = Image.fromarray(arr, "RGBA").resize((cell, cell), Image.NEAREST)
            bg = Image.new("RGBA", (cell, cell), (255, 255, 255, 255))
            bg.alpha_composite(im)
            sheet.paste(bg, (5 + c * cell, 2 + r * (cell + 14)))
        d.text((8, 2 + r * (cell + 14) + cell + 1), ln + "  " + " ".join(str(a) for a in areas), fill=(255, 255, 255, 255))
    sheet.convert("RGB").save(out_path)
    print("wrote", out_path)


if __name__ == "__main__":
    main()
