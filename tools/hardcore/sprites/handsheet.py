#!/usr/bin/env python3
"""Contact sheet of hand drawn species: front and back side by side in a grid.  usage: handsheet.py OUT.png NAME [NAME ...] [--scale N] [--cols N]"""
import os
import sys

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen  # noqa: E402
import handart  # noqa: E402

gen.load_sizes = lambda: {}


def main():
    a = sys.argv[1:]
    scale, cols = 2, 4
    if "--scale" in a:
        scale = int(a[a.index("--scale") + 1])
        del a[a.index("--scale"):a.index("--scale") + 2]
    if "--cols" in a:
        cols = int(a[a.index("--cols") + 1])
        del a[a.index("--cols"):a.index("--cols") + 2]
    out, names = a[0], [n.upper() for n in a[1:]]
    handart.load_all()
    cw, ch = (56 + 48) * scale + 12, 56 * scale + 16
    rows = (len(names) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * cw + 4, rows * ch + 4), (60, 90, 130))
    d = ImageDraw.Draw(sheet)
    for i, nm in enumerate(names):
        pal = gen.palette(gen.RECIPES[nm], name=nm)
        frames, back, used = gen.render(nm)
        x0, y0 = 4 + (i % cols) * cw, 4 + (i // cols) * ch
        for k, arr in enumerate((frames[0], back)):
            n = arr.shape[0]
            im = Image.new("RGB", (n, n))
            im.putdata([tuple(pal[int(v)]) for v in arr.ravel()])
            sheet.paste(im.resize((n * scale, n * scale), Image.NEAREST), (x0 + (0 if k == 0 else 56 * scale + 4), y0 + (56 - n) * scale))
        d.text((x0 + 2, y0 + 56 * scale + 2), f"{nm} {int((frames[0] != 0).sum())} t{used}", fill=(255, 255, 255))
    sheet.save(out)
    print("wrote", out)


if __name__ == "__main__":
    main()
