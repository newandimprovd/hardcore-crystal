"""Hand drawn forms of the Meowth line: ALLEYCAT (stage 3).  See handart.py for the kit."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from handart import Canvas, Mask, anim, back, erode, front, part, shape, tube  # noqa: E402

CAT_ANIM = """\tframe 1, 24
\tsetrepeat 2
\tframe 2, 14
\tframe 3, 14
\tdorepeat 2
\tendanim
"""


def stripes(cv, bits, bars, color=2):
    """Paints bars (polygons) in `color` on the inside pixels of a part (not its outline)."""
    inner = erode(bits)
    m = Mask(cv.n)
    for poly in bars:
        m.poly(poly)
    b = m.bits()
    for y in range(cv.n):
        for x in range(cv.n):
            if b[y][x] and inner[y][x] and cv.px[y][x] in (1, 2):
                cv.px[y][x] = color


def limb(cv, pts, w0, w1, paw, pawsize=(4.6, 2.4)):
    """A leg along pts with a paw ellipse at `paw`, painted as one part."""
    m = Mask(56).curve(lambda s: _sp(pts, s), w0, w1, n=50)
    m.ell(paw[0], paw[1], pawsize[0], pawsize[1])
    return part(cv, m, depth=2, hi=False)


def _sp(pts, s):
    from handart import spline
    return spline(pts, s)


def scruff(cv, bits, xs, h):
    """Ragged tufts standing up from the top of a part at the given columns."""
    n = len(bits)
    for x in xs:
        ys = [y for y in range(n) if bits[y][x]]
        if not ys:
            continue
        t = min(ys)
        for j in range(1, h + 1):
            for k in (-1, 0, 1):
                if abs(k) <= (h - j) // 2 + (1 if j == 1 else 0):
                    cv.dot(x + k + (j > 1) * (x > 30) , t - j, 3 if abs(k) == (h - j) // 2 + (1 if j == 1 else 0) or j == h else 1)
        cv.dot(x, t - h, 3)


def stamp_eye(cv, x0, y0, pup, glow, flip):
    """A 6 wide, 4 high angry eye: lid row sloping to the nose, white with a 1 pixel pupil.  The glow turns the pupil white and the white accent."""
    rows = ['33333.', '30003.', '30033.', '.3333.']
    if flip:
        rows = [r[::-1] for r in rows]
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch != '.':
                cv.dot(x0 + i, y0 + j, int(ch))
    px = x0 + (pup if not flip else 5 - pup)
    cv.dot(px, y0 + 1, 2 if glow else 3)
    cv.dot(px, y0 + 2, 2 if glow else 3)


def toes(cv, x, y, n=3, gap=2):
    """Black toe lines on the front of a paw."""
    for k in range(n - 1):
        cv.dot(int(x + (k - (n - 2) / 2) * gap), y, 3)


def alley_front(ph, glow, open_):
    cv = Canvas(56)
    lift = 0.0 if ph < 0.5 else (0.5 if ph < 2.0 else (1.0 if ph < 3.0 else 0.8))
    sway = math.sin(ph * 1.7) * 1.8 if ph else 0.0
    # tail: thick, ragged, raised, behind everything
    tail = [(46, 30), (50, 28), (51 + sway * 0.3, 21), (48 + sway * 0.8, 14), (43 + sway * 1.2, 12)]
    tb = limb_tail(cv, tail, 6.5, 3.6)
    stripes(cv, tb, [[(47, 25), (55, 22), (55, 25), (47, 28)], [(46, 17), (55, 14), (55, 17), (47, 20)], [(40, 10), (45, 9), (47, 15), (43, 14)]])
    # far legs
    limb(cv, [(33, 38), (35, 45), (33, 50)], 6, 5, (32, 51), (4.6, 2.2))
    limb(cv, [(19, 36), (18, 44), (16, 50)], 6, 5, (15, 51), (4.6, 2.2))
    # ragged spine spikes standing behind the back line
    for sx, top in ((27, 25), (32, 25), (37, 24), (42, 22)):
        part(cv, Mask(56).poly([(sx - 2.4, top + 3), (sx + 0.4, top - 5), (sx + 2.6, top + 3)]), depth=2, hi=False)
    # torso: arched back, tucked belly
    body = shape([(16, 32), (21, 27), (28, 25), (35, 25), (42, 22), (48, 26), (50, 33), (46, 40), (38, 42), (30, 39), (23, 41), (18, 39)])
    bb = part(cv, body, depth=3)
    stripes(cv, bb, [[(25, 26), (29, 25), (32, 34), (27, 35)], [(32, 25), (36, 24), (39, 33), (34, 34)], [(39, 23), (43, 22), (45, 31), (41, 32)]])
    for k in range(3):
        cv.line(24 + k * 3, 36, 26 + k * 3, 40, 2)
    # near hind leg: haunch, hock, foot pointing forward
    haunch = shape([(35, 29), (42, 26), (48, 31), (47, 39), (41, 43), (36, 40), (34, 34)])
    part(cv, haunch, depth=3)
    limb(cv, [(42, 41), (46, 45), (43, 49)], 6.5, 5, (40, 51), (5.4, 2.3))
    # near foreleg, raised by `lift`
    px, py = 28 - 4 * lift, 50 - 8 * lift
    limb(cv, [(27, 36), (28 - 1.5 * lift, 43 - 2 * lift), (px, py - 1)], 6.5, 5, (px, py), (4.8, 2.4))
    # chest fur
    chest = shape([(16, 35), (22, 34), (25, 38), (23, 46), (20, 42), (18, 47), (16, 41)])
    part(cv, chest, depth=2, hi=False)
    # head
    ears = shape([(4, 22), (3, 7), (14, 17)], [(14, 17), (22, 5), (25, 22)])
    part(cv, ears, depth=2, hi=False)
    cv.line(5, 18, 5, 12, 2)
    cv.line(6, 18, 6, 13, 2)
    cv.line(21, 16, 22, 10, 2)
    cv.line(20, 18, 21, 11, 2)
    for yy in range(6, 10):
        cv.dot(22 - (yy - 6) // 2, yy, 0)
    head = shape([(5, 25), (8, 20), (14, 18), (20, 20), (24, 25), (24, 31), (20, 36), (14, 37), (8, 36), (4, 31)])
    cheeks = shape([(5, 30), (0, 33), (5, 36)], [(23, 30), (28, 33), (22, 36)])
    part(cv, cheeks, depth=2, hi=False)
    hb = part(cv, head, depth=3)
    stripes(cv, hb, [[(10, 19), (12, 19), (12, 23), (10, 23)], [(14, 18), (16, 18), (16, 23), (14, 23)], [(18, 19), (20, 19), (19, 23), (17, 23)]])
    # angry eyes: a black almond with white and a pupil on the inner side, under a brow that slopes down to the nose
    for x0, pup, flip in ((5, 3, False), (18, 1, True)):
        stamp_eye(cv, x0, 25, pup, glow, flip)
    # scar across the left eye
    cv.line(6, 20, 8, 24, 3)
    cv.line(7, 20, 9, 24, 3)
    # nose and mouth
    cv.rect(13, 30, 15, 30, 3)
    cv.dot(14, 31, 3)
    if open_:
        cv.rect(9, 32, 20, 36, 3)
        cv.rect(11, 33, 18, 35, 2)
        for x in (10, 12, 17, 19):
            cv.rect(x, 32, x, 33, 0)
    else:
        cv.line(9, 33, 14, 32, 3)
        cv.line(14, 32, 19, 33, 3)
        for x in (10, 18):
            cv.rect(x, 33, x, 35, 0)
    # whiskers
    for k in range(3):
        cv.line(4, 30 + k * 2, 0, 28 + k * 3, 3)
    return cv


def limb_tail(cv, pts, w0, w1):
    m = Mask(56).curve(lambda s: _sp(pts, s), w0, w1, n=60)
    return part(cv, m, depth=2, hi=False)


def alley_back():
    """The cat from behind: hunched haunches, the raised tail, the torn ears over the shoulders, a shoulder blade ridge."""
    cv = Canvas(48)
    tail = [(33, 33), (40, 31), (43, 23), (39, 15), (33, 13)]
    tb = limb_tail48(cv, tail, 6.5, 3.6)
    stripes(cv, tb, [[(38, 26), (47, 23), (47, 26), (38, 29)], [(35, 17), (45, 14), (45, 17), (37, 20)]])
    for sx, top in ((14, 20), (20, 18), (27, 18), (33, 19)):
        part(cv, Mask(48).poly([(sx - 2.4, top + 3), (sx + 0.4, top - 4), (sx + 2.6, top + 3)]), depth=2, hi=False)
    # shoulders and back
    body = shape48([(8, 28), (13, 20), (24, 17), (35, 20), (41, 28), (43, 38), (36, 45), (24, 46), (12, 45), (6, 38)])
    bb = part(cv, body, depth=3)
    stripes(cv, bb, [[(12, 20), (17, 19), (18, 30), (12, 31)], [(20, 18), (25, 18), (25, 31), (19, 31)], [(28, 18), (33, 19), (34, 31), (28, 31)]])
    # haunches and feet
    for cx in (15, 33):
        h = shape48([(cx - 9, 34), (cx - 5, 28), (cx + 4, 28), (cx + 9, 34), (cx + 8, 42), (cx + 3, 47), (cx - 3, 47), (cx - 8, 42)])
        part(cv, h, depth=3)
    for cx in (14, 33):
        part(cv, Mask(48).ell(cx, 46, 6, 2.6), depth=2, hi=False)
        for k in (-2, 0, 2):
            cv.dot(cx + k, 47, 3)
    # head turned over the shoulder with the ears up
    ears = shape48([(10, 11), (9, 1), (18, 8)], [(24, 8), (31, 0), (34, 12)])
    part(cv, ears, depth=2, hi=False)
    for yy in range(1, 4):
        cv.dot(31 - (yy - 1) // 2, yy, 0)
    head = shape48([(11, 14), (15, 9), (22, 8), (30, 10), (34, 15), (33, 21), (26, 24), (18, 24), (12, 20)])
    hb = part(cv, head, depth=3)
    stripes(cv, hb, [[(17, 9), (19, 9), (19, 13), (17, 13)], [(22, 8), (24, 8), (24, 13), (22, 13)], [(27, 9), (29, 9), (28, 13), (26, 13)]])
    cv.line(10, 16, 16, 18, 3)
    cv.line(35, 16, 29, 18, 3)
    cv.rect(14, 19, 17, 19, 0)
    cv.rect(28, 19, 31, 19, 0)
    return cv


def limb_tail48(cv, pts, w0, w1):
    m = Mask(48).curve(lambda s: _sp(pts, s), w0, w1, n=60)
    return part(cv, m, depth=2, hi=False)


def shape48(*loops):
    from handart import smooth
    m = Mask(48)
    for lp in loops:
        m.poly(smooth(lp))
    return m


front("ALLEYCAT")(alley_front)
back("ALLEYCAT")(alley_back)
anim("ALLEYCAT", CAT_ANIM)
