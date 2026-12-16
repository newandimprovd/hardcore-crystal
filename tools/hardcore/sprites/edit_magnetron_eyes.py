"""Magnetron's front: replace the two small eyes of the author's picture with three large distinct eyes (triangle: two above, one below).
Run once on a fresh copy of imports/magnetron.png (git show d442240:tools/hardcore/sprites/imports/magnetron.png).  Each eye is a black ring,
a white eye, a red iris (the palette's accent colour) and a black pupil, big enough to survive the reduction to 56 pixels."""
import os, sys
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(HERE, "imports", "magnetron.png")
im = Image.open(path).convert("RGBA")
a = np.array(im)

# body colour: median of the sphere just above the old eyes
patch = a[19:24, 44:66, :3].reshape(-1, 3)
body = tuple(int(v) for v in np.median(patch, axis=0))

d = ImageDraw.Draw(im)
S = 8  # draw at 8x for round, hard edged discs, then shrink with nearest
big = im.resize((im.width * S, im.height * S), Image.NEAREST)
d = ImageDraw.Draw(big)

def disc(cx, cy, r, col):
    d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S - 1, (cy + r) * S - 1], fill=col + (255,))

# wipe the two old eyes and their rings
disc(47.5, 31, 8.2, body)
disc(61.5, 30.5, 8.2, body)
EYES = [(45.5, 28.5, 7.0), (63.5, 28.5, 7.0), (54.5, 41.5, 6.6)]
for cx, cy, r in EYES:
    disc(cx, cy, r, (10, 12, 18))          # ring
    disc(cx, cy, r - 2.0, (250, 250, 248))  # eye
    disc(cx, cy, r - 3.4, (204, 44, 52))    # iris
    disc(cx, cy, r - 5.0, (10, 12, 18))     # pupil
out = big.resize(im.size, Image.NEAREST)
out.save(path)
print("body colour", body, "eyes", EYES)
