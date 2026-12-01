#!/usr/bin/env python3
"""Prepares a picture sent by the author for imports/: removes a near white background (flood filled from the edges, so white highlights inside the creature
stay) and saves an RGBA PNG.  usage: importprep.py SOURCE NAME   (writes imports/<name>.png, name in lower case, add _back for a back picture)"""
import os
import sys
from collections import deque

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))


def prep(src, name, tol=38):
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
        out = np.dstack([a[..., :3].astype(np.uint8), np.where(bg, 0, 255).astype(np.uint8)])
    dst = os.path.join(HERE, "imports", name + ".png")
    Image.fromarray(out, "RGBA").save(dst)
    return dst


if __name__ == "__main__":
    print(prep(sys.argv[1], sys.argv[2]))
