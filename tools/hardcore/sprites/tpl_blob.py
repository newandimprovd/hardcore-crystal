"""Template for creatures that are not built on legs: sludge, gas bags, magnets, machines, stars and clams.  `form` picks the construction."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bodies import G, M, N, P, curve, ell, eye, loop, poly, register, scaled, shapes, spikes, stripes, template  # noqa: E402
from handart import Canvas  # noqa: E402

DEF = dict(form="sludge", mood="angry", crown=0, drips=3, arms=2, faces=1, balls=None, magnets=2, rings=5, points=5, shell="clam", spikes=0, barrels=0, sc=1.0,
           lights=6, eyes=2, scar=False)


def pp(p):
    q = dict(DEF)
    q.update(p)
    return scaled(q, ("r", "w", "h"))


def mouth(cv, x, y, w, open_, teeth=True, deep=2):
    if open_:
        cv.rect(x, y, x + w, y + 3 + deep, 3)
        cv.rect(x + 1, y + 2, x + w - 1, y + 2 + deep, 2)
    else:
        cv.line(x, y + 1, x + w // 2, y, 3)
        cv.line(x + w // 2, y, x + w, y + 1, 3)
    if teeth:
        for k in range(1, w, 3):
            cv.rect(x + k, y + (0 if open_ else 1), x + k, y + (1 if open_ else 2), 0)


def two_eyes(cv, x, y, gap, mood, glow):
    eye(cv, x - gap - 3, y, mood, glow=glow)
    eye(cv, x + gap - 2, y, mood, flip=True, glow=glow)


# ------------------------------------------------------------------------------------------ forms
def f_sludge(cv, p, ph, glow, open_):
    cx, w, h = 36, p["w"], p["h"]
    base = G - 1
    sw = math.sin(ph * 1.7) * 1.5 if ph else 0
    # arms hanging off the sides
    for sx in (-1, 1):
        if p["arms"]:
            P(cv, curve([(cx + sx * w * 0.45, base - h * 0.6), (cx + sx * (w * 0.62), base - h * 0.3), (cx + sx * (w * 0.6 + 2), base - 2 + sw * sx)], 8, 6), depth=2, hi=False)
    top = base - h
    pts = [(cx - w / 2, base - 3), (cx - w * 0.5, base - h * 0.5), (cx - w * 0.3, top + 3), (cx, top), (cx + w * 0.3, top + 3), (cx + w * 0.5, base - h * 0.5), (cx + w / 2, base - 3),
           (cx + w * 0.25, base + 1), (cx, base - 1), (cx - w * 0.25, base + 1)]
    bb = P(cv, shapes(pts), depth=3)
    # lumps and drips
    for i in range(p["drips"]):
        x = cx - w * 0.4 + i * (w * 0.8 / max(p["drips"] - 1, 1))
        P(cv, curve([(x, base - 4), (x, base + 1 + (i % 2) * 2 + (1 if open_ else 0))], 4, 3), depth=2, hi=False)
    for i in range(3):
        cv.dot(int(cx - w * 0.3 + i * w * 0.3), int(top + h * 0.35 + (i % 2) * 5), 2)
        cv.dot(int(cx - w * 0.3 + i * w * 0.3) + 1, int(top + h * 0.35 + (i % 2) * 5), 2)
    # crown of refuse
    if p["crown"]:
        n = p["crown"]
        for i in range(n):
            x = cx - w * 0.3 + i * (w * 0.6 / max(n - 1, 1))
            hh = 8 + (i % 2) * 4
            P(cv, poly((x - 3, top + 4), (x, top - hh), (x + 3, top + 4)), depth=2, hi=False, fill=2, shade=3)
    for i in range(p["barrels"]):
        bx = cx + (-1 if i % 2 else 1) * w * 0.28
        P(cv, loop((bx - 5, top + h * 0.2), (bx + 5, top + h * 0.2), (bx + 5, top + h * 0.2 + 9), (bx - 5, top + h * 0.2 + 9)), depth=2, hi=False, fill=2, shade=3)
        cv.rect(int(bx - 3), int(top + h * 0.2 + 4), int(bx + 3), int(top + h * 0.2 + 5), 3)
    ey = int(top + h * 0.32)
    for k in range(p["faces"]):
        two_eyes(cv, int(cx + (k - (p["faces"] - 1) / 2) * 16), ey + k * 2, 5, p["mood"], glow)
    mouth(cv, int(cx - w * 0.22), int(top + h * 0.62), int(w * 0.44), open_)


def f_gas(cv, p, ph, glow, open_):
    cx, r = 36, p["r"]
    sw = math.sin(ph * 1.7) * 1.5 if ph else 0
    balls = p["balls"] or []
    cy = G - r - 2
    # smoke on top
    for i, (dx, dy, rr) in enumerate([(-4, -r - 3, 5), (4, -r - 7, 4), (-1, -r - 12 + sw, 3)]):
        P(cv, ell(cx + dx, cy + dy, rr, rr), depth=1, hi=False, fill=0, shade=2)
    for dx, dy, rr in balls:
        P(cv, ell(cx + dx, cy + dy, rr, rr), depth=3, hi=True)
        ex = int(cx + dx)
        ey = int(cy + dy - rr * 0.2)
        two_eyes(cv, ex, ey, max(2, int(rr * 0.35)), p["mood"], glow)
        mouth(cv, ex - int(rr * 0.4), int(cy + dy + rr * 0.35), int(rr * 0.8), False)
    P(cv, ell(cx, cy, r, r), depth=4, hi=True)
    # craters
    for i, (dx, dy, rr) in enumerate([(-r * 0.55, -r * 0.45, 3), (r * 0.55, r * 0.35, 3), (r * 0.5, -r * 0.6, 2), (-r * 0.5, r * 0.5, 2)]):
        P(cv, ell(cx + dx, cy + dy, rr, rr), depth=1, hi=False, fill=2, shade=2)
    two_eyes(cv, cx, int(cy - r * 0.3), int(r * 0.32), p["mood"], glow)
    mouth(cv, int(cx - r * 0.4), int(cy + r * 0.3), int(r * 0.8), open_)
    # skull mark
    cv.rect(cx - 1, int(cy + r * 0.62), cx + 1, int(cy + r * 0.62) + 1, 0)
    if p["spikes"]:
        for a in range(p["spikes"]):
            ang = a * 2 * math.pi / p["spikes"] + 0.3
            x, y = cx + math.cos(ang) * r, cy + math.sin(ang) * r
            P(cv, poly((x - 2, y - 2), (x + math.cos(ang) * 7, y + math.sin(ang) * 7), (x + 2, y + 2)), depth=1, hi=False, fill=2, shade=3)


def f_magnet(cv, p, ph, glow, open_):
    cx, r = 36, p["r"]
    cy = G - r - 16
    sw = math.sin(ph * 1.7) * 1.5 if ph else 0
    if p["magnet_kind"] == "coil":
        n = p["rings"]
        h = n * 5
        for i in range(n):
            y = G - 6 - i * 5
            P(cv, ell(cx, y, r * 1.1 - i * 0.6, 3.6), depth=1, hi=False, fill=2 if i % 2 else 1, shade=3)
        cy = G - 6 - n * 5 - r * 0.4
        for a in range(4):
            x = cx + (a - 1.5) * r * 0.9
            y = cy - r * 0.8
            P(cv, curve([(x, y), (x + 3 + sw, y - 6), (x - 2, y - 10), (x + 3 - sw, y - 15)], 2.5, 1), depth=1, hi=False, fill=0, shade=0)
        P(cv, ell(cx, cy, r * 0.9, r * 0.85), depth=3, hi=True)
        P(cv, ell(cx, cy, r * 0.5, r * 0.5), depth=1, hi=False, fill=0, shade=0)
        P(cv, ell(cx + (1 if glow else 0), cy, 2.4, 2.8), depth=1, hi=False, fill=2 if glow else 3, shade=3)
        return
    for sx in (-1, 1):
        for k in range(p["magnets"] // 2 if p["magnets"] > 1 else 1):
            ang = -0.5 + k * 1.0
            x = cx + sx * (r + 10)
            y = cy + k * 10 - 3 + sw * sx
            P(cv, loop((x - 5, y - 8), (x + 5, y - 8), (x + 5, y + 8), (x - 5, y + 8)), depth=2, hi=False, fill=2 if sx > 0 else 1, shade=3)
            P(cv, poly((x - 5, y - 8), (x + 5, y - 8), (x + 5, y - 3), (x - 5, y - 3)), depth=1, hi=False, fill=0, shade=0)
    if p["magnets"] % 2:
        P(cv, loop((cx - 6, cy - r - 12), (cx + 6, cy - r - 12), (cx + 6, cy - r - 2), (cx - 6, cy - r - 2)), depth=2, hi=False, fill=2, shade=3)
    P(cv, ell(cx, cy, r, r), depth=4, hi=True)
    P(cv, ell(cx, cy, r * 0.62, r * 0.55), depth=1, hi=False, fill=0, shade=0)
    P(cv, ell(cx + (-2 if not glow else 2), cy, r * 0.28, r * 0.34), depth=1, hi=False, fill=2 if glow else 3, shade=3)
    cv.line(int(cx - r * 0.6), int(cy - r * 0.45), int(cx + r * 0.1), int(cy - r * 0.62), 3) if p["mood"] in ("angry", "mad") else None
    for a in range(3):
        ang = a * 2.1 + 0.6
        cv.dot(int(cx + math.cos(ang) * r * 0.85), int(cy + math.sin(ang) * r * 0.85), 3)
    # feet bolts
    for sx in (-1, 1):
        P(cv, poly((cx + sx * 6 - 2, cy + r - 1), (cx + sx * 6, cy + r + 8), (cx + sx * 6 + 2, cy + r - 1)), depth=1, hi=False, fill=2, shade=3)


def f_box(cv, p, ph, glow, open_):
    cx, w, h = 36, p["w"], p["h"]
    sw = math.sin(ph * 1.7) * 1.5 if ph else 0
    top = G - h - 6
    if p["box_kind"] == "rack":
        P(cv, poly((cx - w / 2, top), (cx + w / 2, top), (cx + w / 2, G - 3), (cx - w / 2, G - 3)), depth=3, hi=True)
        for sx in (-1, 1):
            P(cv, poly((cx + sx * (w / 2 + 1), top + 6), (cx + sx * (w / 2 + 8), top + 8), (cx + sx * (w / 2 + 8), top + 22 + sw * sx), (cx + sx * (w / 2 + 1), top + 20)), depth=2, hi=False)
            P(cv, poly((cx + sx * w * 0.3 - 4, G - 3), (cx + sx * w * 0.3 + 4, G - 3), (cx + sx * w * 0.3 + 5, G + 1), (cx + sx * w * 0.3 - 5, G + 1)), depth=1, hi=False)
        # screen face
        P(cv, poly((cx - w * 0.4, top + 3), (cx + w * 0.4, top + 3), (cx + w * 0.4, top + h * 0.45), (cx - w * 0.4, top + h * 0.45)), depth=1, hi=False, fill=0, shade=0)
        two_eyes(cv, cx, int(top + h * 0.12), int(w * 0.14), p["mood"], glow)
        mouth(cv, int(cx - w * 0.2), int(top + h * 0.33), int(w * 0.4), open_, teeth=False, deep=1)
        for i in range(p["lights"]):
            x = int(cx - w * 0.38 + (i % 3) * 5)
            y = int(top + h * 0.55 + (i // 3) * 5)
            cv.rect(x, y, x + 2, y + 1, 2 if (i + int(glow)) % 2 else 0)
            cv.rect(x + int(w * 0.4), y, x + int(w * 0.4) + 6, y, 3)
        # antenna
        cv.line(cx, top, cx, top - 6, 3)
        P(cv, ell(cx, top - 7, 2.5, 2.5), depth=1, hi=False, fill=2 if glow else 0)
    else:  # algorithm: diamond head, blocky chest, wing panels
        for sx in (-1, 1):
            P(cv, poly((cx + sx * 6, top + 16), (cx + sx * (w / 2 + 14), top + 2 + sw * sx), (cx + sx * (w / 2 + 14), top + 24), (cx + sx * 8, top + 30)), depth=2, hi=True, fill=2, shade=3)
            for i in range(3):
                cv.line(int(cx + sx * (w / 2 + 3)), int(top + 8 + i * 5), int(cx + sx * (w / 2 + 12)), int(top + 5 + i * 5 + sw * sx), 3)
        P(cv, poly((cx - w / 2, top + 16), (cx + w / 2, top + 16), (cx + w * 0.4, G - 6), (cx - w * 0.4, G - 6)), depth=3, hi=True)
        for sx in (-1, 1):
            P(cv, poly((cx + sx * w * 0.3 - 5, G - 6), (cx + sx * w * 0.3 + 5, G - 6), (cx + sx * w * 0.3 + 6, G), (cx + sx * w * 0.3 - 6, G)), depth=1, hi=False, fill=2, shade=3)
        P(cv, poly((cx, top - 2), (cx + w * 0.42, top + 8), (cx, top + 20), (cx - w * 0.42, top + 8)), depth=3, hi=True)
        two_eyes(cv, cx, int(top + 5), int(w * 0.14), p["mood"], glow)
        mouth(cv, int(cx - w * 0.14), int(top + 12), int(w * 0.28), open_, teeth=True, deep=1)
        for i in range(p["lights"]):
            cv.rect(int(cx - w * 0.3 + (i % 3) * 6), int(top + 22 + (i // 3) * 5), int(cx - w * 0.3 + (i % 3) * 6) + 2, int(top + 23 + (i // 3) * 5), 2 if (i + int(glow)) % 2 else 0)


def f_star(cv, p, ph, glow, open_):
    cx, r = 36, p["r"]
    n = p["points"]
    cy = G - r - 3
    sw = math.sin(ph * 1.7) * 1.2 if ph else 0
    pts = []
    for i in range(n * 2):
        ang = -math.pi / 2 + i * math.pi / n
        rad = r if i % 2 == 0 else r * 0.46
        pts.append((cx + math.cos(ang) * rad, cy + math.sin(ang) * rad))
    if p["spikes"]:
        for i in range(p["spikes"]):
            ang = i * 2 * math.pi / p["spikes"] + 0.35
            x, y = cx + math.cos(ang) * r * 0.9, cy + math.sin(ang) * r * 0.9
            P(cv, poly((x - 3, y - 3), (x + math.cos(ang) * 11 + sw, y + math.sin(ang) * 11), (x + 3, y + 3)), depth=1, hi=False, fill=2, shade=3)
    P(cv, poly(*pts), depth=3, hi=True)
    P(cv, ell(cx, cy, r * 0.42, r * 0.42), depth=1, hi=False, fill=2, shade=3)
    P(cv, ell(cx, cy, r * 0.28, r * 0.28), depth=1, hi=False, fill=0, shade=0)
    P(cv, ell(cx + (1 if glow else 0), cy, 2.2, 2.6), depth=1, hi=False, fill=2 if glow else 3, shade=3)
    if p["mood"] in ("angry", "mad"):
        cv.line(int(cx - r * 0.4), int(cy - r * 0.3), int(cx - 1), int(cy - r * 0.18), 3)
        cv.line(int(cx + r * 0.4), int(cy - r * 0.3), int(cx + 1), int(cy - r * 0.18), 3)
    if open_:
        cv.rect(int(cx - 3), int(cy + r * 0.28), int(cx + 3), int(cy + r * 0.28) + 3, 3)


def f_clam(cv, p, ph, glow, open_):
    cx, r = 36, p["r"]
    gap = 7 + (4 if open_ else 0)
    cy = G - r - 2
    sw = math.sin(ph * 1.7) * 1.2 if ph else 0
    # lower shell
    P(cv, loop((cx - r, cy + 2), (cx - r * 0.7, cy + r * 0.8), (cx, cy + r * 1.05), (cx + r * 0.7, cy + r * 0.8), (cx + r, cy + 2), (cx + r * 0.5, cy + 5), (cx - r * 0.5, cy + 5)), depth=3, hi=False)
    # inside: mouth, tongue, teeth, eye
    P(cv, loop((cx - r * 0.85, cy + 3), (cx + r * 0.85, cy + 3), (cx + r * 0.7, cy - gap * 0.6), (cx - r * 0.7, cy - gap * 0.6)), depth=2, hi=False, fill=3, shade=3, edge=None)
    P(cv, ell(cx, cy + 1, r * 0.5, 3.2), depth=1, hi=False, fill=2, shade=2, edge=None)
    P(cv, ell(cx, cy - 1, 5, 5), depth=1, hi=False, fill=0, shade=0)
    cv.dot(cx + (-1 if not glow else 1), cy - 1, 2 if glow else 3)
    cv.dot(cx + (-1 if not glow else 1), cy, 2 if glow else 3)
    for i in range(int(r * 0.9 / 2)):
        x = cx - r * 0.7 + i * 3
        cv.rect(int(x), int(cy + 2), int(x), int(cy - 1), 0)
        cv.rect(int(x + 1), int(cy - gap * 0.6), int(x + 1), int(cy - gap * 0.6 + 2), 0)
    # upper shell, ridged
    ub = P(cv, loop((cx - r, cy - gap), (cx - r * 0.8, cy - gap - r * 0.8), (cx, cy - gap - r * 1.1), (cx + r * 0.8, cy - gap - r * 0.8), (cx + r, cy - gap), (cx + r * 0.5, cy - gap * 0.4), (cx - r * 0.5, cy - gap * 0.4)), depth=3, hi=True)
    for i in range(-2, 3):
        cv.line(int(cx + i * r * 0.28), int(cy - gap - 1), int(cx + i * r * 0.15), int(cy - gap - r * 0.9), 2)
    if p["mood"] in ("angry", "mad"):
        cv.line(cx - 6, cy - gap * 0.6 - 2, cx - 1, cy - gap * 0.6 + 1, 3)
        cv.line(cx + 6, cy - gap * 0.6 - 2, cx + 1, cy - gap * 0.6 + 1, 3)
    if p["spikes"]:
        n = p["spikes"]
        spikes(cv, [(cx - r * 0.7 + i * (r * 1.4 / max(n - 1, 1)), cy - gap - r * 0.7 - 2 * (i % 2)) for i in range(n)], h=7, w=2.6)
    if p["barrels"]:  # a lure like an anglerfish
        P(cv, curve([(cx, cy - gap - r), (cx - 6, cy - gap - r - 8), (cx - 14 + sw, cy - gap - r - 5)], 2, 1.5), depth=1, hi=False)
        P(cv, ell(cx - 15 + sw, cy - gap - r - 4, 3, 3), depth=1, hi=False, fill=0 if glow else 2, shade=2)


FORMS = {"sludge": f_sludge, "gas": f_gas, "magnet": f_magnet, "box": f_box, "star": f_star, "clam": f_clam}


@template("blob")
class Blob:
    @staticmethod
    def front(p, ph, glow, open_):
        p = pp(p)
        cv = Canvas(N)
        FORMS[p["form"]](cv, p, ph, glow, open_)
        return cv

    @staticmethod
    def back(p):
        # the same construction without the face: the mass seen from behind, which for these creatures is the same silhouette
        p = pp(p)
        cv = Canvas(N)
        q = dict(p)
        FORMS[q["form"]](cv, q, 0.0, 0, 0)
        # wipe the face features by overpainting the eye and mouth colours with the body colour is not possible generically, so the back keeps the front face
        # for the machines and clams (which have a front only) and loses nothing for the others.
        return cv
