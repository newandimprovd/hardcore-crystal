"""Four legged template (cats, foxes, hounds, horses, rhinos, mammoths).  The creature faces left in a three quarter view with its weight on four legs."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bodies import G, M, N, P, brow, curve, ell, eye, loop, poly, register, scaled, shapes, spikes, stripes, template  # noqa: E402
from handart import Canvas, spline  # noqa: E402

DEF = dict(length=34, height=15, leg=11, thick=6.5, arch=3, head="cat", hs=1.0, hx=-8, hy=-2, tail="curl", mane=None, horn=None, stripes=False, ribs=False,
           mood="angry", scar=False, lift=False, armor=False, spine=0, tip=None, ntail=3, collar=False, plates=0, tusks=False)


def pp(p):
    q = dict(DEF)
    q.update(p)
    return scaled(q, ("length", "height", "leg", "thick", "hs"))


def T(hx, hy, s):
    return lambda x, y: (hx + x * s, hy + y * s)


def limb(cv, pts, w0, w1, paw, ps, claws=True):
    m = curve(pts, w0, w1)
    m.ell(paw[0], paw[1], ps[0], ps[1])
    b = P(cv, m, depth=2, hi=False)
    if claws:
        for k in (-1, 0, 1):
            cv.dot(int(paw[0] - ps[0] * 0.8 + k * 2), int(paw[1] + ps[1]) , 3)
    return b


# ------------------------------------------------------------------------------------------------ heads
def head_cat(cv, p, hx, hy, s, ph, glow, open_):
    t = T(hx, hy, s)
    ears = shapes([t(-9, -5), t(-10, -20), t(1, -10)], [t(1, -10), t(9, -22), t(12, -5)])
    P(cv, ears, depth=2, hi=False)
    cheeks = shapes([t(-8, 3), t(-14, 6), t(-8, 9)], [t(10, 3), t(15, 6), t(9, 9)])
    P(cv, cheeks, depth=2, hi=False)
    hb = P(cv, loop(t(-8, -2), t(-5, -7), t(1, -9), t(7, -7), t(11, -2), t(11, 4), t(7, 9), t(1, 10), t(-5, 9), t(-9, 4)))
    return dict(bits=hb, eyes=((t(-8, -2), False), (t(5, -2), True)), mouth=t(-1, 6), nose=t(-1, 3), mw=9)


def head_fox(cv, p, hx, hy, s, ph, glow, open_):
    t = T(hx, hy, s)
    P(cv, shapes([t(-3, -8), t(-4, -21), t(3, -9)]), depth=2, hi=False)
    P(cv, shapes([t(3, -8), t(6, -23), t(11, -6)]), depth=2, hi=False)
    cv_ear = shapes([t(5, -9), t(7, -19), t(9, -8)])
    ruff = shapes([t(8, 1), t(14, 6), t(9, 9)], [t(6, 7), t(8, 14), t(2, 10)])
    P(cv, ruff, depth=2, hi=False)
    hb = P(cv, loop(t(9, -4), t(4, -9), t(-3, -8), t(-9, -4), t(-17, 2), t(-17, 5), t(-10, 7), t(-3, 9), t(4, 10), t(10, 5)))
    return dict(bits=hb, eyes=((t(-8, -5), False),), mouth=t(-10, 6), nose=t(-17, 2), mw=10, side=True)


def head_hound(cv, p, hx, hy, s, ph, glow, open_):
    t = T(hx, hy, s)
    hb = P(cv, loop(t(8, -5), t(2, -9), t(-5, -7), t(-10, -3), t(-15, 0), t(-15, 6), t(-8, 9), t(0, 10), t(8, 7), t(11, 0)))
    P(cv, loop(t(3, -8), t(10, -9), t(13, 0), t(9, 8), t(5, 2)), depth=2, hi=False, fill=2, shade=3)
    return dict(bits=hb, eyes=((t(-8, -4), False),), mouth=t(-12, 6), nose=t(-15, 1), mw=10, side=True)


def head_horse(cv, p, hx, hy, s, ph, glow, open_):
    t = T(hx, hy, s)
    P(cv, shapes([t(3, -11), t(3, -20), t(8, -10)]), depth=2, hi=False)
    hb = P(cv, loop(t(6, -10), t(0, -12), t(-4, -8), t(-10, 2), t(-15, 10), t(-12, 13), t(-6, 12), t(2, 6), t(8, -2)))
    return dict(bits=hb, eyes=((t(-3, -5), False),), mouth=t(-12, 12), nose=t(-14, 9), mw=7, side=True)


def head_rhino(cv, p, hx, hy, s, ph, glow, open_):
    t = T(hx, hy, s)
    P(cv, shapes([t(4, -8), t(6, -15), t(10, -8)]), depth=2, hi=False)
    hb = P(cv, loop(t(10, -6), t(2, -9), t(-6, -6), t(-14, -1), t(-17, 5), t(-10, 9), t(0, 10), t(9, 7), t(12, 0)))
    P(cv, poly(t(-13, -3), t(-19, -19), t(-6, -7)), depth=2, hi=True, fill=0, shade=2)
    P(cv, poly(t(-5, -7), t(-8, -15), t(-1, -8)), depth=2, hi=False, fill=0, shade=2)
    return dict(bits=hb, eyes=((t(-4, -3), False),), mouth=t(-14, 7), nose=t(-16, 3), mw=9, side=True, small=True)


def head_mammoth(cv, p, hx, hy, s, ph, glow, open_):
    t = T(hx, hy, s)
    hb = P(cv, loop(t(10, -12), t(2, -16), t(-8, -13), t(-13, -5), t(-13, 5), t(-8, 11), t(2, 12), t(11, 6), t(14, -3)))
    ear = loop(t(5, -10), t(15, -6), t(17, 6), t(8, 10))
    P(cv, ear, depth=3, hi=False)
    tip = 3 if open_ else 0
    trunk = [t(-10, 2), t(-15, 10), t(-13, 20 - tip), t(-7, 25 - tip * 2)]
    P(cv, curve(trunk, 8 * s, 4 * s), depth=2, hi=False)
    for k, y in enumerate((8, 13, 18)):
        cv.line(int(t(-13 - k * 0.5, y)[0]), int(t(0, y)[1]), int(t(-9 + k * 0.5, y)[0]), int(t(0, y)[1]), 2)
    P(cv, curve([t(-8, 7), t(-18, 10), t(-21, 19), t(-16, 26)], 4 * s, 2 * s), depth=2, hi=False, fill=0, shade=2)
    return dict(bits=hb, eyes=((t(-5, -4), False),), mouth=None, nose=None, mw=0, side=True, small=True)


HEADS = {"cat": head_cat, "fox": head_fox, "hound": head_hound, "horse": head_horse, "rhino": head_rhino, "mammoth": head_mammoth}


def face(cv, p, info, glow, open_):
    mood = p["mood"]
    for (x, y), fl in info["eyes"]:
        eye(cv, int(round(x)), int(round(y)), mood, flip=fl, glow=glow)
        if mood in ("angry", "mad"):
            bx, by = int(round(x)), int(round(y))
            brow(cv, bx - 1 if not fl else bx + 1, by - 1, bx + 5 if not fl else bx + 6, by + 1) if False else None
    if info.get("mouth") is not None:
        mx, my = info["mouth"]
        mx, my = int(round(mx)), int(round(my))
        w = info["mw"]
        if open_:
            cv.rect(mx - 1, my, mx + w, my + 3, 3)
            cv.rect(mx + 1, my + 1, mx + w - 2, my + 2, 2)
            for x in (mx, mx + w - 1):
                cv.rect(x, my, x, my + 1, 0)
        else:
            cv.line(mx, my, mx + w // 2, my - 1, 3)
            cv.line(mx + w // 2, my - 1, mx + w, my, 3)
            cv.rect(mx + 1, my, mx + 1, my + 2, 0)
            cv.rect(mx + w - 2, my, mx + w - 2, my + 2, 0)
    if info.get("nose") is not None:
        nx, ny = info["nose"]
        cv.rect(int(nx), int(ny), int(nx) + 2, int(ny) + 1, 3)
    if p["scar"] and info["eyes"]:
        (x, y), fl = info["eyes"][0]
        cv.line(int(x) - 1, int(y) - 3, int(x) + 3, int(y) + 5, 3)


# ------------------------------------------------------------------------------------------------ tails and crests
def draw_tail(cv, p, rx, ry, ph):
    k = p["tail"]
    sw = math.sin(ph * 1.7) * 2.0 if ph else 0.0
    if k == "curl":
        pts = [(rx, ry), (rx + 5, ry - 2), (rx + 7 + sw * 0.3, ry - 10), (rx + 3 + sw * 0.8, ry - 17), (rx - 3 + sw * 1.2, ry - 19)]
        b = P(cv, curve(pts, 6.5, 3.6), depth=2, hi=False)
        if p["stripes"]:
            stripes(cv, b, [[(rx + 4, ry - 8), (rx + 12, ry - 11), (rx + 12, ry - 8), (rx + 4, ry - 5)], [(rx, ry - 15), (rx + 10, ry - 17), (rx + 10, ry - 14), (rx, ry - 12)]])
    elif k == "plume":
        pts = [(rx - 2, ry), (rx + 8, ry - 6 + sw * 0.3), (rx + 16 + sw, ry - 3), (rx + 20 + sw, ry + 7)]
        b = P(cv, curve(pts, 9, 12), depth=3, hi=False)
        m = curve([pts[2], pts[3]], 9, 8)
        P(cv, curve([(pts[2][0] + 2, pts[2][1] + 2), pts[3]], 8, 6), depth=2, hi=False, fill=p["tip"] if p["tip"] is not None else 0, shade=2)
    elif k == "multi":
        n = p["ntail"]
        for i in range(n):
            a = -0.2 + (i - (n - 1) / 2) * 0.62
            L = 17
            pts = [(rx, ry), (rx + math.sin(a + 0.5) * 7 + sw * 0.3, ry - math.cos(a + 0.5) * 7), (rx + math.sin(a + 0.4) * 14 + sw, ry - math.cos(a + 0.4) * 14),
                   (rx + math.sin(a + 0.1) * L + sw * 1.4, ry - math.cos(a + 0.1) * L)]
            P(cv, curve(pts, 5.5, 2.4), depth=2, hi=False)
            e = pts[-1]
            cv.dot(int(e[0]), int(e[1]), p["tip"] if p["tip"] is not None else 2)
    elif k == "flame":
        pts = [(rx, ry), (rx + 7, ry - 4), (rx + 10 + sw, ry - 13), (rx + 6 + sw * 1.4, ry - 22)]
        P(cv, curve(pts, 8, 2), depth=2, hi=False, fill=2, shade=2)
        P(cv, curve([(pts[0][0] + 1, pts[0][1]), (pts[1][0] + 1, pts[1][1] - 1), (pts[2][0], pts[2][1])], 4, 1.5), depth=1, hi=False, fill=0, shade=0)
    elif k == "whip":
        pts = [(rx, ry), (rx + 8, ry - 2), (rx + 12 + sw, ry - 10), (rx + 7 + sw * 1.4, ry - 17), (rx + 12 + sw * 1.6, ry - 20)]
        P(cv, curve(pts, 4, 2), depth=2, hi=False)
        P(cv, ell(pts[-1][0], pts[-1][1], 3, 3), depth=2, hi=False, fill=2)
    elif k == "mace":
        pts = [(rx, ry), (rx + 7, ry + 1), (rx + 12, ry + 6)]
        P(cv, curve(pts, 7, 5), depth=2, hi=False)
        c = pts[-1]
        spikes(cv, [(c[0] - 4, c[1] - 3), (c[0], c[1] - 4), (c[0] + 4, c[1] - 3)], h=3)
        P(cv, ell(c[0], c[1] + 1, 5.5, 5.5), depth=3, hi=True, fill=2)
    elif k == "stub":
        P(cv, curve([(rx, ry), (rx + 4, ry - 3), (rx + 6, ry - 8)], 5, 3), depth=2, hi=False)
    elif k == "tuft":
        pts = [(rx - 1, ry), (rx + 7, ry + 3), (rx + 11 + sw * 0.4, ry + 9)]
        P(cv, curve(pts, 4, 3), depth=2, hi=False)
        P(cv, shapes([(pts[-1][0] - 3, pts[-1][1] - 1), (pts[-1][0], pts[-1][1] - 5 + sw * 0.3), (pts[-1][0] + 4, pts[-1][1]), (pts[-1][0] + 1, pts[-1][1] + 5)]), depth=2, hi=False, fill=2)


def draw_crest(cv, p, pts, behind=True):
    k = p["mane"]
    if k == "flame":
        for i, (x, y) in enumerate(pts):
            h = 7 + (i % 3) * 2
            P(cv, poly((x - 3, y + 3), (x - 1 + (i % 2), y - h), (x + 3.5, y + 3)), depth=2, hi=False, fill=2, shade=2)
    elif k == "spikes":
        spikes(cv, pts, h=5, w=2.6)
    elif k == "mane":
        for x, y in pts:
            P(cv, ell(x, y, 4.5, 5), depth=2, hi=False, fill=2, shade=3)
    elif k == "ridge":
        for x, y in pts:
            P(cv, poly((x - 3, y + 2), (x, y - 5), (x + 3, y + 2)), depth=2, hi=False, fill=0, shade=2)


# ------------------------------------------------------------------------------------------------ the template
@template("quad")
class Quad:
    @staticmethod
    def front(p, ph, glow, open_):
        p = pp(p)
        cv = Canvas(N)
        L, H, ll, th = p["length"], p["height"], p["leg"], p["thick"]
        cx = 38
        belly = G - ll
        back = belly - H
        cxh = cx - L / 2
        rxh = cx + L / 2
        lift = (0.0 if ph < 0.5 else (0.5 if ph < 2.0 else (1.0 if ph < 3.0 else 0.8))) if p["lift"] else 0.0
        draw_tail(cv, p, rxh - 2, back + H * 0.45, ph)
        # crest behind the body
        crest = [(cx - L * 0.22 + i * L * 0.2, back + H * (0.1 - 0.02 * i) - p["arch"] * (0.4 + 0.2 * i)) for i in range(4)] if p["mane"] in ("spikes", "flame", "ridge") else []
        draw_crest(cv, p, crest)
        # far legs
        fx, hx = cxh + L * 0.2, rxh - L * 0.2
        limb(cv, [(hx - 5, belly - H * 0.3), (hx - 3, belly + ll * 0.45), (hx - 5, G - 3)], th, th * 0.82, (hx - 6, G - 1), (th * 0.8, 2.2))
        limb(cv, [(fx - 5, belly - H * 0.4), (fx - 6, belly + ll * 0.45), (fx - 8, G - 3)], th, th * 0.82, (fx - 9, G - 1), (th * 0.8, 2.2))
        # neck for the long headed
        hxp, hyp = cxh + p["hx"], back + H * 0.3 + p["hy"]
        if p["head"] in ("horse", "hound", "mammoth"):
            P(cv, curve([(hxp + 7, hyp + 2), (cxh + 5, back + H * 0.35)], 11 * p["hs"], 15), depth=3, hi=False)
        # torso
        body = shapes([(cxh, back + H * 0.45), (cxh + L * 0.16, back + H * 0.05), (cx, back - p["arch"] * 0.5), (cx + L * 0.28, back - p["arch"]), (rxh - 2, back + H * 0.15),
                       (rxh, back + H * 0.55), (rxh - 3, belly - 1), (cx + L * 0.2, belly + 1), (cx, belly - 1), (cx - L * 0.2, belly + 1), (cxh + 2, belly - H * 0.1), (cxh - 1, back + H * 0.75)])
        bb = P(cv, body, depth=3)
        if p["stripes"]:
            stripes(cv, bb, [[(cx - 8 + i * 6, back - 2), (cx - 4 + i * 6, back - 2), (cx - 1 + i * 6, back + H * 0.65), (cx - 6 + i * 6, back + H * 0.65)] for i in range(4)])
        if p["ribs"]:
            for k in range(3):
                cv.line(int(cx - 10 + k * 3), int(belly - H * 0.35), int(cx - 8 + k * 3), int(belly - 1), 2)
        if p["armor"]:
            for i in range(p["plates"] or 4):
                x = cx - L * 0.28 + i * L * 0.2
                P(cv, loop((x - 5, back + H * 0.4), (x - 2, back - 1), (x + 3, back - 1), (x + 5, back + H * 0.4)), depth=2, hi=True, fill=2, shade=3)
        # hind leg near
        P(cv, ell(hx + 1, belly - H * 0.3, H * 0.6, H * 0.68), depth=3)
        limb(cv, [(hx + 2, belly - H * 0.05), (hx + 6, belly + ll * 0.4), (hx + 3, G - 3)], th * 1.05, th * 0.85, (hx + 1, G - 1), (th * 0.95, 2.4))
        # near foreleg, raised for the cats
        px, py = fx + 1 - 5 * lift, G - 2 - 9 * lift
        limb(cv, [(fx + 1, belly - H * 0.4), (fx + 2 - 2 * lift, belly + ll * 0.45 - 3 * lift), (px, py - 1)], th * 1.05, th * 0.85, (px - 1, py + 1), (th * 0.8, 2.4))
        # head and face
        info = HEADS[p["head"]](cv, p, hxp, hyp, p["hs"], ph, glow, open_)
        if p["mane"] == "mane":
            draw_crest(cv, p, [(hxp + 9 * p["hs"], hyp - 6 + i * 6) for i in range(3)])
        if p["horn"] and p["head"] not in ("rhino",):
            hh = p["horn"]
            P(cv, poly((hxp - 1, hyp - 8 * p["hs"]), (hxp - 3 - hh * 0.2, hyp - 9 * p["hs"] - hh), (hxp + 3, hyp - 8 * p["hs"])), depth=2, hi=True, fill=0, shade=2)
        face(cv, p, info, glow, open_)
        if p["collar"]:
            cx2 = cxh + 3
            for i in range(4):
                spikes(cv, [(cx2 + i * 2.5, back + H * 0.45 + i * 1.5)], h=3, w=1.6, base=2)
        return cv

    @staticmethod
    def back(p):
        p = pp(p)
        cv = Canvas(N)
        s = p["hs"]
        L, H = p["length"], p["height"]
        cx = 36
        # tail goes up the right side behind the body
        if p["tail"] in ("curl", "whip", "flame", "multi", "plume", "stub", "mace", "tuft"):
            q = dict(p)
            draw_tail(cv, q, cx + 8, 44, 0.0)
        if p["mane"] in ("spikes", "flame", "ridge"):
            draw_crest(cv, p, [(cx - 10 + i * 7, 20 - (i % 2)) for i in range(4)])
        body = shapes([(cx - 17, 36), (cx - 12, 27), (cx, 24), (cx + 12, 27), (cx + 17, 36), (cx + 15, 50), (cx, 54), (cx - 15, 50)])
        bb = P(cv, body, depth=3)
        if p["stripes"]:
            stripes(cv, bb, [[(cx - 11 + i * 7, 26), (cx - 7 + i * 7, 26), (cx - 6 + i * 7, 40), (cx - 11 + i * 7, 40)] for i in range(4)])
        if p["armor"]:
            for i in range(3):
                P(cv, loop((cx - 12 + i * 8, 32), (cx - 10 + i * 8, 26), (cx - 6 + i * 8, 26), (cx - 4 + i * 8, 32)), depth=2, hi=True, fill=2, shade=3)
        for dx in (-9, 9):
            P(cv, ell(cx + dx, 44, 8.5, 9.5), depth=3)
        for dx in (-9, 9):
            P(cv, ell(cx + dx, G - 1, 6.5, 2.6), depth=2, hi=False)
            for k in (-2, 0, 2):
                cv.dot(cx + dx + k, G + 1, 3)
        hy = 22
        k = p["head"]
        if k in ("cat", "fox"):
            P(cv, shapes([(cx - 12, hy - 2), (cx - 13, hy - 17), (cx - 2, hy - 8)], [(cx + 2, hy - 8), (cx + 13, hy - 17), (cx + 12, hy - 2)]), depth=2, hi=False)
        elif k == "horse":
            P(cv, shapes([(cx - 6, hy - 6), (cx - 6, hy - 15), (cx - 1, hy - 7)], [(cx + 1, hy - 7), (cx + 6, hy - 15), (cx + 6, hy - 6)]), depth=2, hi=False)
        elif k == "rhino":
            P(cv, shapes([(cx - 10, hy - 3), (cx - 11, hy - 9), (cx - 6, hy - 4)], [(cx + 6, hy - 4), (cx + 11, hy - 9), (cx + 10, hy - 3)]), depth=2, hi=False)
        elif k == "mammoth":
            for sx in (-1, 1):
                P(cv, loop((cx + sx * 10, hy - 6), (cx + sx * 21, hy - 2), (cx + sx * 23, hy + 12), (cx + sx * 12, hy + 14)), depth=3, hi=False)
        hr = 12 * s
        hb = P(cv, ell(cx, hy + 1, hr, hr * 0.92), depth=3)
        if p["head"] in ("horse", "fox") and p["mane"]:
            draw_crest(cv, p, [(cx, hy - 6 + i * 6) for i in range(2)])
        if p["horn"] or k == "rhino":
            hh = p["horn"] or 8
            P(cv, poly((cx - 3, hy - 6), (cx, hy - 6 - hh), (cx + 3, hy - 6)), depth=2, hi=True, fill=0, shade=2)
        cv.line(cx - 8, hy + 1, cx - 3, hy + 2, 3)
        cv.line(cx + 8, hy + 1, cx + 3, hy + 2, 3)
        cv.rect(cx - 8, hy + 2, cx - 5, hy + 2, 0)
        cv.rect(cx + 5, hy + 2, cx + 8, hy + 2, 0)
        return cv
