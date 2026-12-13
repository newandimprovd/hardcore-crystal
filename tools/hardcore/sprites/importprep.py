#!/usr/bin/env python3
"""Prepares a picture sent by the author for imports/: removes a near white background (flood filled from the edges, so white highlights inside the creature
stay) and saves an RGBA PNG.  usage: importprep.py SOURCE NAME [POCKET_PIXELS]   (writes imports/<name>.png, name in lower case, add _back for a back picture)"""
import os
import sys
from collections import deque

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))


def prep(src, name, tol=38, pocket=0, thin=0):
    im = Image.open(src).convert("RGBA")
    a = np.array(im).astype(int)
    h, w, _ = a.shape
    if (a[..., 3] < 128).mean() > 0.2:  # already transparent
        out = a.astype(np.uint8)
    else:
        near = (255 - a[..., :3]).max(2) <= tol
        bg = np.zeros((h, w), bool)
        q = deque()
        for x in range(w):
            for y in (0, h - 1):
                if near[y, x] and not bg[y, x]:
                    bg[y, x] = True
                    q.append((y, x))
        for y in range(h):
            for x in (0, w - 1):
                if near[y, x] and not bg[y, x]:
                    bg[y, x] = True
                    q.append((y, x))
        while q:
            y, x = q.popleft()
            for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                yy, xx = y + dy, x + dx
                if 0 <= yy < h and 0 <= xx < w and near[yy, xx] and not bg[yy, xx]:
                    bg[yy, xx] = True
                    q.append((yy, xx))
        if pocket:
            # background seen through a gap between limbs is enclosed, so the flood fill from the edges never reaches it: clear every near white
            # region of at least `pocket` pixels as well (small white highlights inside the creature stay)
            seen = bg.copy()
            for y0 in range(h):
                for x0 in range(w):
                    if near[y0, x0] and not seen[y0, x0]:
                        comp = [(y0, x0)]
                        seen[y0, x0] = True
                        i = 0
                        while i < len(comp):
                            y, x = comp[i]
                            i += 1
                            for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                                yy, xx = y + dy, x + dx
                                if 0 <= yy < h and 0 <= xx < w and near[yy, xx] and not seen[yy, xx]:
                                    seen[yy, xx] = True
                                    comp.append((yy, xx))
                        if len(comp) >= pocket:
                            for y, x in comp:
                                bg[y, x] = True
        out = np.dstack([a[..., :3].astype(np.uint8), np.where(bg, 0, 255).astype(np.uint8)])
    if thin:
        # sparks and lightning thinner than `thin` pixels turn to noise at 56 pixels: an opening of the opaque mask (shrink, then grow) removes them
        from PIL import ImageFilter
        al = Image.fromarray(out[..., 3], "L")
        k = thin | 1
        al = al.filter(ImageFilter.MinFilter(k)).filter(ImageFilter.MaxFilter(k))
        keep = np.array(al) > 128
        out = out.copy()
        out[..., 3] = np.where(keep & (out[..., 3] > 128), 255, 0).astype(np.uint8)
    dst = os.path.join(HERE, "imports", name + ".png")
    Image.fromarray(out, "RGBA").save(dst)
    return dst


if __name__ == "__main__":
    # usage: importprep.py SOURCE NAME [POCKET_PIXELS [THIN_PIXELS]]   (the optional numbers also clear enclosed white gaps of at least that many pixels and sparks thinner than THIN_PIXELS)
    print(prep(sys.argv[1], sys.argv[2], pocket=int(sys.argv[3]) if len(sys.argv) > 3 else 0, thin=int(sys.argv[4]) if len(sys.argv) > 4 else 0))
