"""Clean an imported picture (RGBA png in imports/) before conversion: drop floating specks, pain lines and thin wisps that turn to noise at 56 px.
usage: cleanimport.py NAME [open_px] [min_frac]   open_px = size of the opening that removes thin strokes (0 = none), min_frac = smallest kept
component as a fraction of the largest."""
import sys

import numpy as np
from PIL import Image
from scipy import ndimage


def clean(name, open_px=0, min_frac=0.05):
    p = f"imports/{name}.png"
    im = np.array(Image.open(p).convert("RGBA"))
    solid = im[..., 3] > 0
    core = solid
    if open_px:
        core = ndimage.binary_opening(solid, structure=np.ones((open_px, open_px)))
    lab, n = ndimage.label(core)
    sizes = ndimage.sum(core, lab, range(1, n + 1))
    keep = [i + 1 for i, s in enumerate(sizes) if s >= sizes.max() * min_frac]
    m = np.isin(lab, keep)
    if open_px:
        m = ndimage.binary_dilation(m, iterations=max(1, open_px // 2)) & solid
    m = ndimage.binary_fill_holes(m)
    out = im.copy()
    out[..., 3] = np.where(m, 255, 0)
    Image.fromarray(out, "RGBA").save(p)
    print(name, "kept", len(keep), "of", n, "components")


if __name__ == "__main__":
    clean(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 0, float(sys.argv[3]) if len(sys.argv) > 3 else 0.05)
