#!/usr/bin/env python3
"""Thickens the thin dark outline of a picture so it survives the reduction to 56 px.  Pale art whose lines are a fraction of a final pixel wide (the yellow
Vulpix forms) otherwise melts into one blob, because the body and the tails are the same colour and only the outline tells them apart.
usage: outlineboost.py NAME RADIUS [dark]   reads and rewrites imports/NAME.png (run it ONCE on a fresh importprep + cleanimport result, it is not idempotent).
RADIUS is in source pixels (about 28 source pixels become one sprite pixel for a 1500 px picture), dark is the brightest channel that still counts as outline."""
import sys

import numpy as np
from PIL import Image
from scipy import ndimage


def boost(name, radius, dark=120):
    p = f"imports/{name}.png"
    im = np.array(Image.open(p).convert("RGBA"))
    solid = im[..., 3] > 0
    line = solid & (im[..., :3].max(2) < dark)
    fat = ndimage.binary_dilation(line, structure=ndimage.generate_binary_structure(2, 1), iterations=radius) & solid
    ink = np.array([44, 30, 22], np.uint8)
    out = im.copy()
    out[fat, :3] = ink
    Image.fromarray(out, "RGBA").save(p)
    print(name, "outline pixels", int(line.sum()), "->", int(fat.sum()))


if __name__ == "__main__":
    boost(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 120)
