#!/usr/bin/env python3
"""Looks at hand drawn species (handart.py).  usage: handview.py OUT.png NAME [NAME ...] [--scale N] [--anim]
Each species gets a row: front frame 0, back, and with --anim the other three front frames.  The numbers printed are the filled area of the front picture
(stage 3 should land near 1300 to 1500, stage 4 near 1700 to 2000) and the tiles the animation changes (the budget is 49)."""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen  # noqa: E402
import handart  # noqa: E402

gen.load_sizes = lambda: {}  # a hand picture is judged at its drawn size, whatever scale the ladder has for it


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    scale = 5
    if "--scale" in sys.argv:
        scale = int(sys.argv[sys.argv.index("--scale") + 1])
        args = [a for a in args if a != str(scale)]
    anim = "--anim" in sys.argv
    out, names = args[0], [a.upper() for a in args[1:]]
    handart.load_all()
    cols = 5 if anim else 2
    cell = 56 * scale
    sheet = Image.new("RGB", (cols * (cell + 6) + 6, len(names) * (cell + 22) + 6), (60, 90, 130))
    d = ImageDraw.Draw(sheet)
    for r, nm in enumerate(names):
        rec = gen.RECIPES[nm]
        pal = gen.palette(rec, name=nm)
        frames, back, used = gen.render(nm)
        area = int((frames[0] != 0).sum())
        imgs = [frames[0], back] + (frames[1:] if anim else [])
        for c, a in enumerate(imgs):
            n = a.shape[0]
            im = Image.new("RGB", (n, n))
            im.putdata([tuple(pal[int(v)]) for v in a.ravel()])
            im = im.resize((n * scale, n * scale), Image.NEAREST)
            sheet.paste(im, (6 + c * (cell + 6), 4 + r * (cell + 22) + (cell - n * scale)))
        d.text((8, 4 + r * (cell + 22) + cell + 3), f"{nm}  area {area}  tiles changed {used}  back area {int((back != 0).sum())}", fill=(255, 255, 255))
        print(nm, "area", area, "tiles", used, "back", int((back != 0).sum()))
    sheet.save(out)
    print("wrote", out)


if __name__ == "__main__":
    main()
