"""Upright template: rodents, birds, apes, psychics, ghosts of children, ice queens, nurses.  Front facing, symmetric, standing on two feet."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bodies import G, M, N, P, curve, ell, eye, loop, poly, register, scaled, shapes, spikes, stripes, template  # noqa: E402
from handart import Canvas  # noqa: E402

DEF = dict(head="round", hs=1.0, bw=20, bh=21, leg=9, lw=7, arm=14, aw=6, pose="down", mood="angry", tail=None, belly=True, spikes=0, horns=0, wings=None, crown=False,
           cape=False, hold=None, scar=False, fangs=True, brow=True, claws=3, hair=None, hat=None, stripes=False, ears=None, lean=0, tint=2, mark=None)


def pp(p):
    q = dict(DEF)
    q.update(p)
    return scaled(q, ("bw", "bh", "leg", "lw", "arm", "aw", "hs"))


def tail_of(cv, p, cx, hipy, ph):
    k = p["tail"]
    sw = math.sin(ph * 1.7) * 2 if ph else 0
    if k == "rat":
        P(cv, curve([(cx + 6, hipy), (cx + 16, hipy + 2), (cx + 20 + sw, hipy - 8), (cx + 17 + sw * 1.5, hipy - 18)], 4, 2), depth=2, hi=False)
    elif k == "long":
        P(cv, curve([(cx + 6, hipy), (cx + 17, hipy + 3), (cx + 22 + sw, hipy - 6), (cx + 18 + sw * 1.5, hipy - 16), (cx + 22 + sw * 2, hipy - 22)], 5, 2.5), depth=2, hi=False)
    elif k == "club":
        P(cv, curve([(cx + 6, hipy), (cx + 14, hipy + 3), (cx + 19, hipy + 2)], 5, 4), depth=2, hi=False)
        P(cv, ell(cx + 21, hipy + 1, 5, 5), depth=2, hi=True, fill=2)
    elif k == "feather":
        for i, a in enumerate((-0.5, 0.0, 0.5)):
            P(cv, curve([(cx, hipy + 2), (cx + math.sin(a) * 12, hipy + 6 + math.cos(a) * 9 + sw * 0.3)], 5, 2), depth=2, hi=False, fill=2 if i == 1 else 1)
    elif k == "fire":
        P(cv, curve([(cx + 5, hipy), (cx + 14, hipy - 3), (cx + 17 + sw, hipy - 14), (cx + 13 + sw, hipy - 22)], 7, 1.5), depth=2, hi=False, fill=2, shade=2)


def wings_of(cv, p, cx, shy, ph):
    k = p["wings"]
    if not k:
        return
    sw = math.sin(ph * 1.7) * 2 if ph else 0
    for sx in (-1, 1):
        if k == "spread":
            P(cv, loop((cx + sx * 8, shy + 2), (cx + sx * 20, shy - 8 + sw), (cx + sx * 30, shy - 6 + sw), (cx + sx * 28, shy + 6), (cx + sx * 22, shy + 14), (cx + sx * 17, shy + 20), (cx + sx * 8, shy + 16)), depth=3, hi=True, fill=2, shade=3)
            for i in range(3):
                cv.line(int(cx + sx * (12 + i * 5)), int(shy + 2 + i), int(cx + sx * (20 + i * 3)), int(shy + 10 + i * 3), 3)
        elif k == "folded":
            P(cv, loop((cx + sx * 9, shy - 2), (cx + sx * 15, shy + 6), (cx + sx * 15, shy + 20), (cx + sx * 9, shy + 27), (cx + sx * 7, shy + 14)), depth=3, hi=False, fill=2, shade=3)


# ------------------------------------------------------------------------------------------------ heads
def head(cv, p, hx, hy, ph, glow, open_):
    s = p["hs"]
    k = p["head"]

    def t(x, y):
        return (hx + x * s, hy + y * s)

    mood = p["mood"]
    ex = 5.0
    ey = -2
    mouth_y = 6
    if k == "rat":
        for sx in (-1, 1):
            P(cv, ell(*t(sx * 9, -9), 5.5 * s, 5.5 * s), depth=2, hi=False)
            P(cv, ell(*t(sx * 9, -9), 3 * s, 3 * s), depth=1, hi=False, fill=2, shade=2)
        P(cv, loop(t(-10, -1), t(-7, -8), t(0, -10), t(7, -8), t(10, -1), t(9, 6), t(4, 11), t(-4, 11), t(-9, 6)))
        cv.rect(int(t(-1, 4)[0]), int(t(0, 4)[1]), int(t(1, 4)[0]), int(t(0, 5)[1]), 3)
        w = 0 if not open_ else 3
        cv.rect(int(t(-2, 8)[0]), int(t(0, 7)[1]), int(t(1, 8)[0]), int(t(0, 10 + w)[1]), 0)
        cv.line(int(t(0, 7)[0]), int(t(0, 7)[1]), int(t(0, 7)[0]), int(t(0, 11 + w)[1]), 3)
        for dy in (0, 2):
            cv.line(int(t(-9, 4 + dy)[0]), int(t(0, 4 + dy)[1]), int(t(-16, 2 + dy * 2)[0]), int(t(0, 2 + dy * 2)[1]), 3)
            cv.line(int(t(9, 4 + dy)[0]), int(t(0, 4 + dy)[1]), int(t(16, 2 + dy * 2)[0]), int(t(0, 2 + dy * 2)[1]), 3)
    elif k == "owl":
        for sx in (-1, 1):
            P(cv, poly(t(sx * 12, -4), t(sx * 11, -15), t(sx * 4, -8)), depth=2, hi=False)
        P(cv, loop(t(-13, -2), t(-9, -9), t(0, -11), t(9, -9), t(13, -2), t(12, 6), t(6, 11), t(-6, 11), t(-12, 6)))
        for sx in (-1, 1):
            P(cv, ell(*t(sx * 6, -1), 5.5 * s, 5.5 * s), depth=2, hi=False, fill=0, shade=0)
            P(cv, ell(*t(sx * 6, -1), 2.2 * s, 2.5 * s), depth=1, hi=False, fill=2 if glow else 3, shade=2 if glow else 3)
        P(cv, poly(t(-2, 3), t(0, 8), t(2, 3)), depth=1, hi=False, fill=2, shade=2)
        if mood in ("angry", "mad"):
            cv.line(*(int(v) for v in (t(-12, -6) + t(-2, -2))), 3)
            cv.line(*(int(v) for v in (t(12, -6) + t(2, -2))), 3)
        return t
    elif k == "hawk":
        for sx in (-1, 1):
            P(cv, poly(t(sx * 3, -9), t(sx * 8, -19), t(sx * 8, -8)), depth=1, hi=False, fill=2, shade=3)
        P(cv, poly(t(-1, -9), t(0, -21), t(2, -9)), depth=1, hi=False, fill=2, shade=3)
        P(cv, loop(t(-10, -1), t(-7, -8), t(0, -10), t(7, -8), t(10, -1), t(9, 5), t(4, 9), t(-4, 9), t(-9, 5)))
        for sx in (-1, 1):
            P(cv, poly(t(sx * 9, 3), t(sx * 13, 9), t(sx * 6, 8)), depth=1, hi=False)
        eye(cv, int(round(t(-8, -4)[0])), int(round(t(0, -4)[1])), mood, glow=glow)
        eye(cv, int(round(t(2, -4)[0])), int(round(t(0, -4)[1])), mood, flip=True, glow=glow)
        bo = 3 if open_ else 0
        P(cv, loop(t(-3, 0), t(3, 0), t(4, 6), t(0, 12 + bo), t(-1, 8), t(-4, 5)), depth=2, hi=True, fill=2, shade=3)
        if open_:
            cv.rect(*(int(v) for v in (t(-3, 9) + t(3, 12))), 3)
        return t
    elif k == "duck":
        P(cv, curve([t(6, -9), t(11, -14), t(8, -18)], 3, 2), depth=1, hi=False)
        P(cv, loop(t(-10, -1), t(-7, -8), t(0, -10), t(7, -8), t(10, -1), t(9, 6), t(4, 10), t(-4, 10), t(-9, 6)))
        bw = 3 if open_ else 0
        P(cv, loop(t(-9, 3), t(-1, 1), t(11, 3), t(13, 7 + bw), t(0, 10 + bw), t(-12, 7 + bw)), depth=2, hi=True, fill=2, shade=3)
        cv.line(*(int(v) for v in (t(-11, 6) + t(11, 6))), 3)
    elif k == "ape":
        P(cv, ell(*t(-11, 0), 2.8, 3.6), depth=1, hi=False)
        P(cv, ell(*t(11, 0), 2.8, 3.6), depth=1, hi=False)
        P(cv, loop(t(-10, -3), t(-6, -9), t(0, -10), t(6, -9), t(10, -3), t(10, 4), t(7, 10), t(0, 12), t(-7, 10), t(-10, 4)))
        P(cv, loop(t(-6, 3), t(0, 1), t(6, 3), t(8, 8), t(0, 11), t(-8, 8)), depth=2, hi=False, fill=0, shade=2)
        cv.line(*(int(v) for v in (t(-9, -3) + t(9, -3))), 3)
        cv.rect(*(int(v) for v in (t(-2, 4) + t(-1, 5))), 3)
        cv.rect(*(int(v) for v in (t(2, 4) + t(3, 5))), 3)
        w = 3 if open_ else 0
        cv.rect(*(int(v) for v in (t(-5, 8) + t(5, 9 + w))), 3)
        if open_:
            cv.rect(*(int(v) for v in (t(-4, 9) + t(4, 10 + w))), 2)
        for x in (-4, 4):
            cv.rect(int(t(x, 8)[0]), int(t(0, 8)[1]), int(t(x, 8)[0]), int(t(0, 10)[1]), 0)
    elif k == "skull":
        P(cv, loop(t(-10, -1), t(-7, -9), t(0, -11), t(7, -9), t(10, -1), t(9, 7), t(5, 11), t(-5, 11), t(-9, 7)), depth=3, hi=True, fill=0, shade=2)
        for sx in (-1, 1):
            P(cv, ell(*t(sx * 5, -1), 3.4 * s, 3.8 * s), depth=1, hi=False, fill=3, shade=3)
            cv.dot(int(t(sx * 5, -1)[0]), int(t(0, -1)[1]), 2 if glow else 0)
        cv.rect(*(int(v) for v in (t(-1, 3) + t(0, 5))), 3)
        for x in (-4, -2, 0, 2, 4):
            cv.line(int(t(x, 8)[0]), int(t(0, 8)[1]), int(t(x, 8)[0]), int(t(0, 11 + (2 if open_ else 0))[1]), 3)
        return t
    elif k == "tapir":
        P(cv, loop(t(-10, -1), t(-7, -9), t(0, -11), t(7, -9), t(10, -1), t(9, 7), t(4, 11), t(-4, 11), t(-9, 7)))
        P(cv, curve([t(0, 2), t(0, 9 + (2 if open_ else 0)), t(2, 15)], 8 * s, 5 * s), depth=2, hi=False)
        for sx in (-1, 1):
            P(cv, poly(t(sx * 9, -6), t(sx * 14, -12), t(sx * 11, -2)), depth=1, hi=False)
    else:  # round
        if p["ears"] == "round":
            for sx in (-1, 1):
                P(cv, ell(*t(sx * 9, -8), 3.6 * s, 3.8 * s), depth=1, hi=False)
        elif p["ears"] == "point":
            for sx in (-1, 1):
                P(cv, poly(t(sx * 9, -4), t(sx * 10, -15), t(sx * 3, -9)), depth=2, hi=False)
        P(cv, loop(t(-10, -2), t(-7, -9), t(0, -11), t(7, -9), t(10, -2), t(10, 5), t(6, 10), t(0, 11), t(-6, 10), t(-10, 5)))
        w = 3 if open_ else 0
        cv.line(*(int(v) for v in (t(-5, 6) + t(5, 6))), 3)
        if open_:
            cv.rect(*(int(v) for v in (t(-4, 6) + t(4, 6 + w))), 3)
        elif p["fangs"]:
            cv.rect(*(int(v) for v in (t(-4, 7) + t(-4, 8))), 0)
            cv.rect(*(int(v) for v in (t(4, 7) + t(4, 8))), 0)
    # eyes for the heads without special ones
    ox, oy = (int(round(v)) for v in t(-ex - 2, ey))
    eye(cv, ox, oy, mood, glow=glow)
    ox, oy = (int(round(v)) for v in t(ex - 3, ey))
    eye(cv, ox, oy, mood, flip=True, glow=glow)
    return t


def extras(cv, p, t, hx, hy, ph):
    s = p["hs"]
    if p["horns"]:
        for sx in (-1, 1):
            P(cv, curve([(hx + sx * 7 * s, hy - 9 * s), (hx + sx * 11 * s, hy - 15 * s), (hx + sx * 9 * s, hy - 15 * s - p["horns"])], 4, 1.5), depth=1, hi=False, fill=0, shade=2)
    if p["crown"]:
        pts = [(hx - 8 * s, hy - 9 * s), (hx - 8 * s, hy - 16 * s), (hx - 4 * s, hy - 12 * s), (hx, hy - 17 * s), (hx + 4 * s, hy - 12 * s), (hx + 8 * s, hy - 16 * s), (hx + 8 * s, hy - 9 * s)]
        P(cv, poly(*pts), depth=2, hi=True, fill=2, shade=3)
    if p["hat"] == "cap":
        P(cv, loop((hx - 9 * s, hy - 7 * s), (hx - 5 * s, hy - 13 * s), (hx + 5 * s, hy - 13 * s), (hx + 9 * s, hy - 7 * s)), depth=2, hi=True, fill=0, shade=2)
        cv.rect(int(hx - 1), int(hy - 12 * s), int(hx + 1), int(hy - 9 * s), 2)
        cv.rect(int(hx - 3), int(hy - 11 * s), int(hx + 3), int(hy - 10 * s), 2)
    if p["hair"]:
        for sx in (-1, 1):
            P(cv, loop((hx + sx * 9 * s, hy - 6 * s), (hx + sx * 15 * s, hy), (hx + sx * 16 * s, hy + 12 * s), (hx + sx * 10 * s, hy + 6 * s)), depth=2, hi=True, fill=0, shade=2)
        P(cv, loop((hx - 10 * s, hy - 3 * s), (hx - 6 * s, hy - 12 * s), (hx + 6 * s, hy - 12 * s), (hx + 10 * s, hy - 3 * s), (hx, hy - 6 * s)), depth=2, hi=True, fill=0, shade=2)


@template("biped")
class Biped:
    @staticmethod
    def front(p, ph, glow, open_):
        p = pp(p)
        cv = Canvas(N)
        cx = 36
        legh, lw = p["leg"], p["lw"]
        hipy = G - legh - 1
        bh, bw = p["bh"], p["bw"]
        topy = hipy - bh
        shy = topy + 5
        hy = topy - 8 * p["hs"] + 2 + p["lean"]
        tail_of(cv, p, cx, hipy - 2, ph)
        if p["cape"]:
            P(cv, loop((cx - bw / 2 - 2, shy - 2), (cx + bw / 2 + 2, shy - 2), (cx + bw / 2 + 9, G - 4), (cx - bw / 2 - 9, G - 4)), depth=3, hi=False, fill=2, shade=3)
        wings_of(cv, p, cx, shy, ph)
        # legs and feet
        for sx in (-1, 1):
            P(cv, curve([(cx + sx * bw * 0.28, hipy - 2), (cx + sx * bw * 0.32, G - 4)], lw, lw * 0.9), depth=2, hi=False)
            P(cv, ell(cx + sx * (bw * 0.32 + 1), G - 2, lw * 0.85, 2.6), depth=2, hi=False)
            for k in (-1, 1):
                cv.dot(int(cx + sx * (bw * 0.32 + 1) + k * 2), G, 3)
        # torso
        body = shapes([(cx - bw * 0.42, shy), (cx - bw * 0.2, topy), (cx + bw * 0.2, topy), (cx + bw * 0.42, shy), (cx + bw * 0.5, hipy - bh * 0.3), (cx + bw * 0.38, hipy + 1),
                       (cx, hipy + 3), (cx - bw * 0.38, hipy + 1), (cx - bw * 0.5, hipy - bh * 0.3)])
        bb = P(cv, body, depth=3)
        if p["belly"]:
            P(cv, ell(cx, hipy - bh * 0.35, bw * 0.28, bh * 0.3), depth=2, hi=False, fill=0, shade=None, edge=None)
        if p["stripes"]:
            stripes(cv, bb, [[(cx - bw / 2, topy + 3 + i * 6), (cx + bw / 2, topy + 1 + i * 6), (cx + bw / 2, topy + 3 + i * 6), (cx - bw / 2, topy + 5 + i * 6)] for i in range(3)])
        if p["spikes"]:
            xs = [cx + (i - (p["spikes"] - 1) / 2) * (bw * 0.7 / max(p["spikes"] - 1, 1)) * 1.0 for i in range(p["spikes"])]
            spikes(cv, [(x, topy + 1) for x in xs], h=5)
        # arms
        al, aw = p["arm"], p["aw"]
        sw = math.sin(ph * 1.7) * 1.5 if ph else 0
        for sx in (-1, 1):
            pose = p["pose"]
            if pose == "down":
                pts = [(cx + sx * bw * 0.46, shy + 2), (cx + sx * (bw * 0.6 + 2), shy + al * 0.5), (cx + sx * (bw * 0.58 + 1), shy + al + sw * sx)]
            elif pose == "up":
                pts = [(cx + sx * bw * 0.46, shy + 2), (cx + sx * (bw * 0.7 + 4), shy - al * 0.2), (cx + sx * (bw * 0.6 + 4), shy - al * 0.9 + sw * sx)]
            elif pose == "wide":
                pts = [(cx + sx * bw * 0.46, shy + 2), (cx + sx * (bw * 0.8 + 6), shy + 2), (cx + sx * (bw * 0.9 + 12), shy - 4 + sw * sx)]
            else:  # crossed
                pts = [(cx + sx * bw * 0.46, shy + 2), (cx + sx * (bw * 0.3), shy + al * 0.5), (cx - sx * 2, shy + al * 0.6 + sw * sx)]
            P(cv, curve(pts, aw, aw * 0.85), depth=2, hi=False)
            hand = pts[-1]
            P(cv, ell(hand[0], hand[1], aw * 0.7, aw * 0.7), depth=2, hi=False)
            for k in range(p["claws"]):
                cv.dot(int(hand[0] + (k - (p["claws"] - 1) / 2) * 2), int(hand[1] + aw * 0.7 + 1), 3)
        if p["hold"] == "bone":
            hand = (cx + (bw * 0.58 + 1), shy + al)
            P(cv, curve([(hand[0] + 2, hand[1] + 6), (hand[0] + 2, hand[1] - 20)], 3, 3), depth=1, hi=False, fill=0, shade=2)
            P(cv, ell(hand[0] + 2, hand[1] - 22, 3.5, 3), depth=1, hi=False, fill=0, shade=2)
        # head
        hx = cx
        t = head(cv, p, hx, hy, ph, glow, open_)
        extras(cv, p, t, hx, hy, ph)
        if p["scar"]:
            cv.line(int(hx - 6 * p["hs"]), int(hy - 8 * p["hs"]), int(hx - 2 * p["hs"]), int(hy + 4 * p["hs"]), 3)
        return cv

    @staticmethod
    def back(p):
        p = pp(p)
        cv = Canvas(N)
        cx = 36
        bw, bh = p["bw"] * 1.2, p["bh"] * 1.2
        hipy = G - 9
        topy = hipy - bh
        if p["tail"]:
            tail_of(cv, p, cx, hipy - 2, 0.0)
        wings_of(cv, p, cx, topy + 6, 0.0)
        if p["cape"]:
            P(cv, loop((cx - bw / 2, topy), (cx + bw / 2, topy), (cx + bw / 2 + 8, G - 3), (cx - bw / 2 - 8, G - 3)), depth=3, hi=False, fill=2, shade=3)
        for sx in (-1, 1):
            P(cv, ell(cx + sx * bw * 0.28, G - 3, p["lw"], 3), depth=2, hi=False)
        body = shapes([(cx - bw * 0.42, topy + 6), (cx - bw * 0.2, topy), (cx + bw * 0.2, topy), (cx + bw * 0.42, topy + 6), (cx + bw * 0.52, hipy - 4), (cx + bw * 0.4, hipy + 4),
                       (cx, hipy + 6), (cx - bw * 0.4, hipy + 4), (cx - bw * 0.52, hipy - 4)])
        bb = P(cv, body, depth=3)
        if p["stripes"]:
            stripes(cv, bb, [[(cx - bw / 2, topy + 3 + i * 6), (cx + bw / 2, topy + 1 + i * 6), (cx + bw / 2, topy + 3 + i * 6), (cx - bw / 2, topy + 5 + i * 6)] for i in range(3)])
        if p["spikes"]:
            xs = [cx + (i - (p["spikes"] - 1) / 2) * 6 for i in range(p["spikes"])]
            spikes(cv, [(x, topy + 1) for x in xs], h=5)
        for sx in (-1, 1):
            P(cv, curve([(cx + sx * bw * 0.46, topy + 7), (cx + sx * (bw * 0.6 + 2), topy + 7 + p["arm"] * 0.6)], p["aw"], p["aw"] * 0.85), depth=2, hi=False)
        hy = topy - 6
        s = p["hs"]
        k = p["head"]
        if k == "rat":
            for sx in (-1, 1):
                P(cv, ell(cx + sx * 9 * s, hy - 7 * s, 5 * s, 5 * s), depth=2, hi=False)
        elif k in ("owl", "hawk"):
            for sx in (-1, 1):
                P(cv, poly((cx + sx * 11 * s, hy - 3), (cx + sx * 10 * s, hy - 13 * s), (cx + sx * 3, hy - 7)), depth=2, hi=False)
        elif k == "duck":
            P(cv, curve([(cx + 4, hy - 8), (cx + 9, hy - 13), (cx + 6, hy - 16)], 3, 2), depth=1, hi=False)
        elif k == "tapir":
            for sx in (-1, 1):
                P(cv, poly((cx + sx * 9 * s, hy - 5), (cx + sx * 13 * s, hy - 11), (cx + sx * 11 * s, hy)), depth=1, hi=False)
        hr = 11 * s
        P(cv, ell(cx, hy, hr * (1.2 if k == "owl" else 1.0), hr), depth=3, fill=0 if k == "skull" else 1)
        if p["horns"]:
            for sx in (-1, 1):
                P(cv, curve([(cx + sx * 7 * s, hy - 8 * s), (cx + sx * 11 * s, hy - 13 * s), (cx + sx * 9 * s, hy - 13 * s - p["horns"])], 4, 1.5), depth=1, hi=False, fill=0, shade=2)
        if p["crown"]:
            P(cv, poly((cx - 7, hy - 8), (cx - 7, hy - 14), (cx - 3, hy - 10), (cx, hy - 15), (cx + 3, hy - 10), (cx + 7, hy - 14), (cx + 7, hy - 8)), depth=2, hi=True, fill=2, shade=3)
        if p["hair"]:
            P(cv, loop((cx - 11 * s, hy), (cx - 8 * s, hy - 9 * s), (cx + 8 * s, hy - 9 * s), (cx + 11 * s, hy), (cx + 10 * s, hy + 14 * s), (cx - 10 * s, hy + 14 * s)), depth=2, hi=True, fill=0, shade=2)
        return cv
