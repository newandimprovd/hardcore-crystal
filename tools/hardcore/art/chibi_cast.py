"""Recipes for the chibi figures.  A slug listed in CHIBI is drawn from the chibi kit, every other slug keeps its generated drawing.
Colour numbers: 1 skin or light, 2 cloth colour of the palette, 3 dark.   fx names are details drawn over the base figure."""
import chibi
import chibi2

def _row(y, xs, v):
    return [(x, y, v) for x in xs]

FX = {
    "glasses":    dict(F=_row(5, (4, 6, 7, 8, 9, 11), 3) + _row(7, (4, 5, 6, 9, 10, 11), 3), B=[], L=_row(5, (5,), 3) + _row(6, (5,), 3)),
    "sunglasses": dict(F=_row(5, range(4, 12), 3) + _row(6, (4, 5, 10, 11), 3), B=[], L=_row(5, (3, 4, 5), 3)),
    "monocle":    dict(F=[(10, 4, 3), (11, 5, 3), (11, 6, 3), (10, 7, 3), (11, 8, 3)], B=[], L=[]),
    "collar":     dict(F=_row(10, (7, 8), 1) + _row(11, (6, 9), 1), B=_row(10, (7, 8), 1), L=_row(10, (6,), 1)),
    "tie":        dict(F=_row(10, (7, 8), 3) + _row(11, (7, 8), 3) + _row(12, (7, 8), 3), B=[], L=[]),
    "badge":      dict(F=[(9, 11, 1), (9, 12, 1)], B=[], L=[(5, 11, 1)]),
    "belt":       dict(F=_row(13, range(5, 11), 3), B=_row(13, range(5, 11), 3), L=_row(13, range(5, 11), 3)),
    "cross":      dict(F=[(7, 11, 1), (7, 12, 1), (7, 13, 1), (6, 12, 1), (8, 12, 1)], B=[], L=[]),
    "chain":      dict(F=[(6, 10, 1), (9, 10, 1), (7, 11, 1), (8, 11, 1)], B=[], L=[]),
    "number":     dict(F=[(6, 12, 3), (8, 12, 3), (9, 12, 3)], B=[(6, 12, 3), (8, 12, 3), (9, 12, 3)], L=[]),
    "stripes":    dict(F=_row(11, (5, 7, 9), 1), B=[], L=[]),
    "buttons":    dict(F=[(7, 11, 3), (7, 13, 3)], B=[], L=[]),
    "beard":      dict(F=_row(8, range(5, 11), 2) + _row(9, range(5, 11), 2) + _row(10, (7, 8), 2), B=[], L=_row(8, (3, 4, 5), 2) + _row(9, (3, 4, 5), 2)),
    "staff":      dict(F=[(14, y, 3) for y in range(7, 16)] + [(14, 6, 1), (13, 6, 1)], B=[(14, y, 3) for y in range(7, 16)], L=[(12, y, 3) for y in range(7, 16)]),
    "bag":        dict(F=[(12, 12, 1), (13, 12, 1), (12, 13, 3), (13, 13, 3)], B=[(12, 12, 1), (13, 12, 1), (12, 13, 3), (13, 13, 3)], L=[]),
    "hem":        dict(F=_row(14, (5, 6, 9, 10), 3), B=[], L=[]),
    "blush":      dict(F=[(4, 7, 2), (11, 7, 2)], B=[], L=[]),
    "angry":      dict(F=[(5, 4, 3), (10, 4, 3), (7, 8, 3), (8, 8, 3)], B=[], L=[(4, 4, 3)]),
    "tired":      dict(F=[(7, 8, 3), (8, 8, 3), (5, 7, 3), (10, 7, 3)], B=[], L=[]),
    "grin":       dict(F=_row(8, range(5, 11), 3), B=[], L=[]),
    "crown":      dict(F=_row(2, (4, 6, 9, 11), 1), B=_row(2, (4, 6, 9, 11), 1), L=_row(2, (4, 6, 9, 11), 1)),
    "horns":      dict(F=[(3, 0, 3), (12, 0, 3), (2, 1, 3), (13, 1, 3)], B=[(3, 0, 3), (12, 0, 3), (2, 1, 3), (13, 1, 3)], L=[(4, 0, 3), (11, 0, 3), (3, 1, 3), (12, 1, 3)]),
    "antlers":    dict(F=[(3, 0, 3), (2, 1, 3), (1, 0, 3), (12, 0, 3), (13, 1, 3), (14, 0, 3)], B=[(3, 0, 3), (2, 1, 3), (1, 0, 3), (12, 0, 3), (13, 1, 3), (14, 0, 3)], L=[(5, 0, 3), (4, 1, 3), (3, 0, 3), (9, 0, 3), (10, 1, 3), (11, 0, 3)]),
    "ribs":       dict(F=_row(11, (6, 9), 3) + _row(12, (6, 7, 8, 9), 3), B=[], L=[]),
    "wings":      dict(F=[(1, 10, 3), (1, 11, 3), (2, 12, 3), (14, 10, 3), (14, 11, 3), (13, 12, 3)], B=[(1, 10, 3), (1, 11, 3), (1, 12, 3), (2, 13, 3), (14, 10, 3), (14, 11, 3), (14, 12, 3), (13, 13, 3)], L=[(11, 10, 3), (11, 11, 3), (10, 12, 3)]),
    "tail":       dict(F=[], B=[(11, 14, 3), (12, 15, 3)], L=[(11, 13, 3), (12, 14, 3), (12, 15, 3)]),
    "spikes":     dict(F=[(2, 10, 3), (13, 10, 3), (2, 12, 3), (13, 12, 3)], B=[(2, 10, 3), (13, 10, 3), (2, 12, 3), (13, 12, 3)], L=[]),
    "sash":       dict(F=[(5, 11, 1), (6, 12, 1), (7, 13, 1)], B=[], L=[]),
}

# slug: head, body, hair colour, cloth colour, trousers colour, hat colour, fx
CHIBI = {
    "elder_m": dict(head="bald",  body="robe", hair=3, cloth=2, pants=3, fx=("beard", "staff")),
    "elder_f": dict(head="long",  body="dress", hair=2, cloth=2, pants=3, fx=("glasses", "blush")),
    "beggar":  dict(head="hood",  body="suit", hair=3, cloth=2, pants=3, fx=("tired", "bag")),
    "serf":    dict(head="bald",  body="suit", hair=3, cloth=2, pants=3, fx=("number", "tired")),
    "nun":     dict(head="hood",  body="robe", hair=3, cloth=3, pants=3, hat=3, fx=("cross", "collar")),
    "cop":     dict(head="cap",   body="suit", hair=3, cloth=2, pants=3, fx=("badge", "belt")),
    "suit":    dict(head="short", body="coat", hair=3, cloth=2, pants=3, fx=("tie", "monocle")),
    "doc":     dict(head="short", body="coat", hair=3, cloth=2, pants=3, fx=("glasses", "buttons")),
    "sailor":  dict(head="cap",   body="suit", hair=3, cloth=2, pants=3, fx=("stripes", "beard")),
    "priest":  dict(head="short", body="robe", hair=3, cloth=3, pants=3, fx=("collar", "buttons", "hem")),
    "kid_m":   dict(head="short", body="suit", hair=2, cloth=2, pants=3, fx=("blush",)),
    "cop_chief": dict(head="cap", body="suit", hair=3, cloth=3, pants=3, hat=3, fx=("badge", "belt", "tired")),
    "bishop":  dict(head="mitre", body="robe", hair=3, cloth=2, pants=3, hat=2, fx=("staff", "cross", "hem")),
    "monsignor": dict(head="mitre", body="robe", hair=3, cloth=3, pants=3, hat=3, fx=("chain", "cross", "hem")),
    "suit_f":  dict(head="bun", body="dress", hair=3, cloth=2, pants=3, fx=("glasses",)),
    "hoodie":  dict(head="hood", body="suit", hair=3, cloth=2, pants=3, fx=("bag", "tired")),
    "punk":    dict(head="mohawk", body="suit", hair=2, cloth=3, pants=3, fx=("spikes", "angry")),
    "thug":    dict(head="bandana", body="suit", hair=3, cloth=3, pants=3, hat=2, fx=("chain", "angry")),
    "forager": dict(head="afro", body="bare", hair=3, cloth=2, pants=2, fx=("bag",)),
    "fisher":  dict(head="sunhat", body="suit", hair=3, cloth=2, pants=3, hat=2, fx=()),
    "hiker":   dict(head="cap", body="suit", hair=3, cloth=2, pants=3, hat=2, fx=("bag",)),
    "birder":  dict(head="visor", body="suit", hair=3, cloth=2, pants=3, hat=2, fx=("glasses", "bag")),
    "matriarch": dict(head="long", body="robe", hair=3, cloth=2, pants=3, fx=("crown", "staff")),
    "bather_m": dict(head="short", body="bare", hair=3, cloth=2, pants=2, fx=()),
    "serf_f":  dict(head="bunlong", body="dress", hair=2, cloth=3, pants=3, fx=("number", "tired")),
    "doc_mad": dict(head="afro", body="coat", hair=3, cloth=2, pants=3, fx=("glasses", "angry")),
    "guard":   dict(head="helmet", body="suit", hair=3, cloth=3, pants=3, hat=3, fx=("belt", "angry")),
    "matchmaker": dict(head="bun", body="dress", hair=3, cloth=2, pants=3, fx=("glasses", "chain")),
    "tourist_m": dict(head="visor", body="suit", hair=3, cloth=2, pants=3, hat=2, fx=("sunglasses", "stripes")),
    "tourist_f": dict(head="sunhat", body="dress", hair=3, cloth=2, pants=3, hat=2, fx=("sunglasses",)),
    "swimmer_m": dict(head="helmet", body="bare", hair=3, cloth=2, pants=2, hat=2, fx=("glasses",)),
    "swimmer_f": dict(head="helmet", body="bare", hair=3, cloth=2, pants=2, hat=2, fx=("blush",)),
    "waiter":  dict(head="short", body="suit", hair=3, cloth=2, pants=3, fx=("tie",)),
    "clinician": dict(head="bun", body="coat", hair=3, cloth=2, pants=3, fx=("glasses", "buttons")),
    "forgotten": dict(head="short", body="robe", hair=2, cloth=3, pants=3, fx=()),
    "resort_boss": dict(head="tophat", body="coat", hair=3, cloth=2, pants=3, hat=2, fx=("sunglasses", "tie")),
    "beach_bum": dict(head="afro", body="bare", hair=3, cloth=2, pants=2, fx=("sunglasses", "grin")),
    "warden":  dict(head="helmet", body="suit", hair=3, cloth=3, pants=3, hat=3, fx=("horns", "belt", "angry")),
    "jester":  dict(head="cap", body="suit", hair=3, cloth=2, pants=3, hat=2, fx=("antlers", "stripes", "grin")),
    "firebreather": dict(head="mohawk", body="bare", hair=2, cloth=2, pants=2, fx=("grin",)),
    "demon_lord": dict(head="bald", body="robe", hair=3, cloth=2, pants=3, fx=("horns", "chain", "tail", "angry")),
    "joyce":   dict(head="tophat", body="coat", hair=3, cloth=3, pants=3, hat=3, fx=("glasses", "tie", "tired")),
    "mr_pokemon": dict(head="short", body="coat", hair=3, cloth=2, pants=3, fx=("glasses", "tie", "grin")),
    "steiner": dict(head="afro", body="coat", hair=2, cloth=2, pants=3, fx=("glasses", "tie")),
    "bruno":   dict(head="hood", body="robe", hair=3, cloth=2, pants=3, fx=("hem", "sash", "angry")),
    "cioran":  dict(head="afro", body="coat", hair=3, cloth=2, pants=3, fx=("tie", "tired")),
    "sabbah":  dict(head="hood", body="robe", hair=3, cloth=2, pants=3, fx=("staff", "angry")),
    "crowley": dict(head="bald", body="coat", hair=3, cloth=3, pants=3, fx=("sunglasses", "collar", "grin")),
    "witch":   dict(head="cap",   body="dress", hair=2, cloth=3, pants=3, hat=3, fx=("glasses",)),
    "lifeguard": dict(head="cap", body="bare", hair=3, cloth=2, pants=2, hat=2, fx=("sash",)),
    "hippie_m": dict(head="long", body="bare", hair=3, cloth=2, pants=2, fx=("beard", "crown")),
    "sunbather": dict(head="long", body="bare", hair=2, cloth=2, pants=2, fx=("sunglasses",)),
    "choir":   dict(head="short", body="robe", hair=3, cloth=2, pants=3, fx=("sash", "collar")),
    "brute":   dict(head="bald",  body="bare", hair=3, cloth=2, pants=2, fx=("horns", "spikes", "tail", "angry")),
    "judge":   dict(head="short", body="robe", hair=2, cloth=3, pants=3, fx=("collar", "staff", "angry")),
    "shaman":  dict(head="long",  body="bare", hair=3, cloth=2, pants=2, fx=("antlers", "staff", "sash")),
    "damned":  dict(head="bald",  body="bare", hair=3, cloth=2, pants=2, fx=("ribs", "chain", "tired")),
    "imp":     dict(head="bald",  body="bare", hair=3, cloth=2, pants=3, fx=("horns", "wings", "tail", "grin")),
    "hippie_f": dict(head="long", body="dress", hair=2, cloth=2, pants=3, fx=("crown",)),
    "bather_f": dict(head="long", body="bare", hair=2, cloth=2, pants=2, fx=("blush",)),
    "kid_f":   dict(head="long",  body="dress", hair=2, cloth=3, pants=3, fx=("blush",)),
}


# Look-alike variants of the common roles.  Each map takes at most one variant per base figure (see areas/model.py), chosen by a fixed hash,
# so the number of different figures on a map never grows.  base -> {variant slug: recipe}
VARIANTS = {
    "elder_m": {"elder_m2": {"head": "short", "body": "robe", "hair": 2, "cloth": 3, "pants": 3, "fx": ("glasses", "beard", "staff")}},
    "beggar": {"beggar2": {"head": "sunhat", "body": "suit", "hair": 3, "cloth": 2, "pants": 3, "hat": 3, "fx": ("tired", "bag")}},
    "elder_f": {"elder_f2": {"head": "bun", "body": "dress", "hair": 2, "cloth": 3, "pants": 3, "fx": ("glasses",)}},
    "serf": {"serf2": {"head": "short", "body": "suit", "hair": 3, "cloth": 3, "pants": 3, "fx": ("number", "tired")}},
    "damned": {"damned2": {"head": "short", "body": "bare", "hair": 3, "cloth": 2, "pants": 2, "fx": ("ribs", "tired")}},
    "nun": {"nun2": {"head": "hood", "body": "robe", "hair": 3, "cloth": 3, "pants": 3, "hat": 2, "fx": ("cross", "collar")}},
    "imp": {"imp2": {"head": "bald", "body": "bare", "hair": 3, "cloth": 2, "pants": 2, "fx": ("horns", "wings", "tail", "grin")}},
    "cop": {"cop2": {"head": "bald", "body": "suit", "hair": 3, "cloth": 2, "pants": 3, "fx": ("sunglasses", "badge", "belt")}},
    "suit": {"suit2": {"head": "bald", "body": "coat", "hair": 3, "cloth": 3, "pants": 3, "fx": ("sunglasses", "tie")}},
    "doc": {"doc2": {"head": "cap", "body": "coat", "hair": 3, "cloth": 2, "pants": 3, "hat": 2, "fx": ("glasses", "buttons")}},
    "sailor": {"sailor2": {"head": "cap", "body": "suit", "hair": 2, "cloth": 2, "pants": 3, "hat": 3, "fx": ("stripes",)}},
    "kid_m": {"kid_m2": {"head": "cap", "body": "suit", "hair": 3, "cloth": 2, "pants": 3, "hat": 2, "fx": ("blush",)}},
    "lifeguard": {"lifeguard2": {"head": "visor", "body": "bare", "hair": 3, "cloth": 2, "pants": 2, "hat": 2, "fx": ("sash",)}},
    "choir": {"choir2": {"head": "bandana", "body": "robe", "hair": 2, "cloth": 3, "pants": 3, "hat": 2, "fx": ("sash", "collar")}},
}
VARIANT_BASE = {v: b for b, d in VARIANTS.items() for v in d}
for _b, _d in VARIANTS.items():
    CHIBI.update(_d)

def variant_of(base, map_name):
    """Slug to use for figure `base` on map `map_name`: the base itself or one of its variants, fixed by a hash."""
    import zlib
    vs = [base] + list(VARIANTS.get(base, {}))
    return vs[zlib.crc32((map_name + "/" + base).encode()) % len(vs)]

def _step(g, view):
    """A walking frame made from a standing one: the upper body drops a row and one foot comes off the ground (side view: feet apart)."""
    w = [["."] * 16] + [list(r) for r in g[0:13]] + [list(g[14]), list(g[15])]
    if view in "FB":
        w[15][8:] = ["."] * 8
    else:
        low = w[15]
        new = ["."] * 16
        for x, ch in enumerate(low):
            if ch != ".":
                new[max(0, min(15, x - 1 if x < 8 else x + 1))] = ch
        w[15] = new
    return ["".join(r) for r in w]


def rows(slug):
    """-> 96 rows (stand down, up, left, then walk down, up, left) for a chibi slug."""
    if slug in chibi2.PEOPLE:
        return chibi2.rows(slug)
    r = CHIBI[slug]
    out = []
    for v in "FBL":
        g = chibi.build(r["head"], r["body"], r["hair"], r["cloth"], r["pants"], v, hatc=r.get("hat"))
        g = [list(x) for x in g]
        for name in r.get("fx", ()):
            for (x, y, c) in FX[name][v]:
                g[y][x] = "." if c == 0 else str(c)
        out.append(["".join(x) for x in g])
    sheet = []
    for g in out + [_step(g, v) for g, v in zip(out, "FBL")]:
        sheet += [[int(c) if c != "." else 0 for c in row] for row in g]
    return sheet
