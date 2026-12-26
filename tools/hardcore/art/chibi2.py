"""Second chibi kit: an 11 row head on a 5 row body, with real walk frames and drawn backs.
Original drawings.  The proportions and the walk rhythm follow what was learned from the reference games (docs/INTERIOR_AND_SPRITE_RULES.md);
no picture is copied.

Symbols: . clear, d outline, s skin, w light, h hair, + shine on the hair, m mouth, c cloth, p trousers, k hat or veil.
A head is 11 rows (0..10).  A standing body is rows 11..15.  A walking frame drops the head one row and uses a 4 row body (rows 12..15) with one
foot lifted; the engine mirrors that frame on every other step, so the four steps of a walk are stand, left foot, stand, right foot."""


def _face(style="plain"):
    """Rows 5..10 of a front view."""
    return ["..dhsssssssshd..",
            ".dsdsdssssdsdsd.",
            ".dsdsdssssdsdsd.",
            "..ddsssmmsssdd..",
            "...dssssssssd...",
            "....dddddddd...."]


_BACK = ["..dhhhhhhhhhhd..",        # rows 5..10 of a back view: ears, then the nape of the neck
         ".dsdhhhhhhhhdsd.",
         ".dsdhhhhhhhhdsd.",
         "..ddhhhhhhhhdd..",
         "...ddhsssshdd...",
         "....ddssssdd...."]
_SIDE = [".dsshhhhhhhhhhd.",        # rows 5..10 facing left: nose, one eye, the ear
         "..dsdssshhhhhhd.",
         ".dssdsshsshhhhd.",
         "..dsmsssshhhhd..",
         "...dsssshhhhd...",
         "....ddddddddd..."]

HEADS = {}


def head(name, F, B, L):
    for v, rows in (("F", F), ("B", B), ("L", L)):
        assert len(rows) == 11, (name, v, len(rows))
        for r in rows:
            assert len(r) == 16 and set(r) <= set(".dswh+mcpk"), (name, v, r, len(r))
    HEADS[name] = dict(F=F, B=B, L=L)


head("short",
     [".....dddddd.....",
      "...ddhhhhhhdd...",
      "..dhhhhhhh++hd..",
      "..dhhhhhhhhh+d..",
      "..dhhhhhhhhhhd..",
      "..dhssshhssshd.."] + _face()[1:],
     [".....dddddd.....",
      "...ddhhhhhhdd...",
      "..dhhhh+++hhhd..",
      "..dhh++hhh+hhd..",
      "..dh+hhhhhhhhd.."] + _BACK,
     ["....ddddddd.....",
      "..ddhhhhhhhdd...",
      ".dhhhhh++hhhhd..",
      ".dhhhhhhhhhhhhd.",
      ".dhhhhhhhhhhhhd."] + _SIDE)

head("messy",                                                          # the player: tufts that break the round outline
     ["..d..dd..dd.....",
      "..dhddhhdhhd.d..",
      ".dhhhhhhhh++hhd.",
      "..dhhhhhhhhhhhd.",
      ".dhhhhhhhhhhhd..",
      "..dhhshhsshhhd.."] + _face()[1:],
     ["..d..dd..dd.....",
      "..dhddhhdhhd.d..",
      ".dhhhh+++hhhhhd.",
      "..dh++hhh++hhhd.",
      ".dhhhhhhhhhhhd..",
      "..dhhhhhhhhhhd..",
      ".dsdhhhhhhhhdsd.",
      ".dsdhhhhhhhhdsd.",
      "..ddhhhhhhhhdd..",
      "...ddhsssshdd...",
      "....dcsssscd...."],
     ["....d..dd.......",
      "..ddhddhhd.d....",
      ".dhhhhh++hhhhd..",
      "dhhhhhhhhhhhhhd.",
      ".dhhhhhhhhhhhhhd",
      ".dshhhhhhhhhhhd.",
      "..dsdssshhhhhhd.",
      ".dssdsshsshhhd..",
      "..dsmsssshhhhd..",
      "...dsssshhhd....",
      "....ddddddddd..."])

head("messylong",                                                      # the other player character
     ["..d..dd..dd.....",
      "..dhddhhdhhd.d..",
      ".dhhhhhhhh++hhd.",
      ".dhhhhhhhhhhhhd.",
      ".dhhhhhhhhhhhhd.",
      ".dhhhshhsshhhhd.",
      ".dhdsdssssdsdhd.",
      ".dhdsdssssdsdhd.",
      ".dhhdssmmssdhhd.",
      ".dhhhdssssdhhhd.",
      ".dhhdddddddhhhd."],
     ["..d..dd..dd.....",
      "..dhddhhdhhd.d..",
      ".dhhhh+++hhhhhd.",
      ".dhh++hhh++hhhd.",
      ".dh+hhhhhhhhhhd.",
      ".dhhhhhhhhhhhhd.",
      ".dhhhhhhhhhhhhd.",
      ".dhhhhhhhh+hhhd.",
      ".dhhhhhhh+hhhhd.",
      "..dhhhdhhhdhhd..",
      "...ddd.ddd.dd..."],
     ["....d..dd.......",
      "..ddhddhhd.d....",
      ".dhhhhh++hhhhd..",
      "dhhhhhhhhhhhhhd.",
      ".dhhhhhhhhhhhhhd",
      ".dshhhhhhhhhhhd.",
      "..dsdsshhhhhhhd.",
      ".dssdsshhhh+hhd.",
      "..dsmssshhh+hhd.",
      "...dsssdhhhhhhhd",
      "....dddddhhhhdd."])

head("cap",
     [".....dddddd.....",
      "...ddkkkkkkdd...",
      "..dkkkkwwkkkkd..",
      "..dkkkkwwkkkkd..",
      ".dddddddddddddd."] + _face(),
     [".....dddddd.....",
      "...ddkkkkkkdd...",
      "..dkkkkkkkkkkd..",
      "..dkkkkkkkkkkd..",
      "..dkkkddddkkkd..",
      "..dhhhddddhhhd.."] + _BACK[1:],
     ["....ddddddd.....",
      "..ddkkkkkkkdd...",
      ".dkkkwwkkkkkkd..",
      ".dkkkkkkkkkkkkd.",
      "dddddddkkkkkkkd."] + _SIDE)

head("skullcap",
     [".....dddddd.....",
      "...ddkkkkkkdd...",
      "..dhdkkkkkkdhd..",
      "..dhhddddddhhd..",
      "..dhhhhhhhhhhd..",
      "..dhhsssssshhd.."] + _face()[1:],
     [".....dddddd.....",
      "...ddhhhhhhdd...",
      "..dhhhddddhhhd..",
      "..dhhdkkkkdhhd..",
      "..dhhdkkkkdhhd..",
      "..dhhhddddhhhd.."] + _BACK[1:],
     ["....ddddddd.....",
      "..ddhhkkkkkdd...",
      ".dhhhdkkkkkkkd..",
      ".dhhhhhddddddhd.",
      ".dhhhhhhhhhhhhd."] + _SIDE)

head("bowler",
     [".....dddddd.....",
      "....dkkkkkkd....",
      "...dkkkkwkkkd...",
      "...dmmmmmmmmd...",
      ".dddddddddddddd."] + _face(),
     [".....dddddd.....",
      "....dkkkkkkd....",
      "...dkkkkkkkkd...",
      "...dmmmmmmmmd...",
      ".dddddddddddddd."] + _BACK,
     ["....dddddd......",
      "...dkkkkkkd.....",
      "..dkkkwkkkkd....",
      "..dmmmmmmmmd....",
      "dddddddddddddd.."] + _SIDE)

head("mitre",
     [".......dd.......",
      "......dwwd......",
      ".....dwkkwd.....",
      "....dwkkkkwd....",
      "...dwwwkkwwwd...",
      "..dddddddddddd.."] + _face()[1:],
     [".......dd.......",
      "......dwwd......",
      ".....dwwwwd.....",
      "....dwwwwwwd....",
      "...dkkkkkkkkd...",
      "..dddddddddddd..",
      ".dsdhhhhhhhhdsd.",
      ".dsdhhhhhhhhdsd.",
      "..ddhhsssshhdd..",
      "...ddssssssdd...",
      "....ddssssdd...."],
     ["......dd........",
      ".....dwwd.......",
      "....dwkwwd......",
      "...dwkkkwwd.....",
      "..dwwwkwwwwd....",
      ".ddddddddddddd..",
      "..dsdsssssssswd.",
      ".dssdsssssssdkd.",
      "..dsmssssssdkd..",
      "...dssssssddkd..",
      "....ddddddd....."])

head("hood",
     [".......dd.......",
      ".....ddkkdd.....",
      "...ddkkkkkkdd...",
      "..dkkkddddkkkd..",
      ".dkkdhhhhhhdkkd.",
      ".dkdhsssssshdkd.",
      ".dkdsdssssdsdkd.",
      ".dkdsdssssdsdkd.",
      ".dkdsssmmsssdkd.",
      ".dkkdssssssdkkd.",
      "..dkkddddddkkd.."],
     [".......dd.......",
      ".....ddkkdd.....",
      "...ddkkkkkkdd...",
      "..dkkkkdkkkkkd..",
      ".dkkkkkdkkkkkkd.",
      ".dkkkkkkkkkkkkd.",
      ".dkkkkkkkkkkkkd.",
      ".dkkkkkkkkkkkkd.",
      ".dkkkkkkkkkkkkd.",
      "..dkkkkkkkkkkd..",
      "...dddddddddd..."],
     ["..........ddd...",
      "....ddddddkkd...",
      "..ddkkkkkkkkkd..",
      ".dkkkkkkkkkkkkd.",
      ".dkdddkkkkkkkkd.",
      ".ddhsshdkkkkkd..",
      ".dsdssddkkkkkd..",
      "dssdssdkkkkkkd..",
      ".dsmssdkkkkkkd..",
      "..dsssdkkkkkd...",
      "...dddddddddd..."])

head("veil",
     [".....dddddd.....",
      "...ddkkkkkkdd...",
      "..dkkkkkkkkkkd..",
      "..dkwwwwwwwwkd..",
      ".dkkddddddddkkd.",
      ".dkksssssssskkd.",
      ".dkksdssssdskkd.",
      ".dkksdssssdskkd.",
      ".dkkdssmmssdkkd.",
      ".dkkwwddddwwkkd.",
      "dkkkkwwwwwwkkkkd"],
     [".....dddddd.....",
      "...ddkkkkkkdd...",
      "..dkkkkkkkkkkd..",
      "..dkwwwwwwwwkd..",
      ".dkkkkkkkkkkkkd.",
      ".dkkk++kkkkkkkd.",
      ".dkk+kkkkkkkkkd.",
      ".dkk+kkkkkk+kkd.",
      ".dkkkkkkkkk+kkd.",
      ".dkkkkkkkk+kkkd.",
      "dkkkkkkkkkkkkkkd"],
     ["....dddddd......",
      "..ddkkkkkkdd....",
      ".dkkkkkkkkkkd...",
      ".dwwwwkkkkkkkd..",
      ".ddddddkkkkkkd..",
      ".dssssdkk++kkkd.",
      ".dsdssdkkkk+kkd.",
      "dssdssdkkkk+kkd.",
      ".dsmssdkkkkkkkd.",
      "..dwwwdkkkkkkkkd",
      "...dddddddddddd."])

head("mohawk",
     [".......dd.......",
      "......dhhd......",
      "......dh+d......",
      "....dddhhddd....",
      "..ddssdhhdssdd..",
      "..dsssdhhdsssd.."] + _face()[1:],
     [".......dd.......",
      "......dhhd......",
      "......dh+d......",
      "....dddhhddd....",
      "..ddssdhhdssdd..",
      "..dsssdhhdsssd..",
      ".dsdssdhhdssdsd.",
      ".dsdssdhhdssdsd.",
      "..ddsssddsssdd..",
      "...dssssssssd...",
      "....dddssddd...."],
     ["...d..dd..d.....",
      "..dhddhhddhd....",
      "..dh+hhhhhhhd...",
      "...dhhhhhhhhhd..",
      "..dsssddddhhhd..",
      ".dssssssssdhhd..",
      "..dsdsssssssdd..",
      ".dssdsssssssd...",
      "..dsmsssssssd...",
      "...dsssssssd....",
      "....ddddddd....."])

head("bandana",
     [".....dddddd.....",
      "...ddkkkkkkdd...",
      "..dkkwkkkkwkkd..",
      "..dkkkkwwkkkkd..",
      "..dkkkkkkkkkkddd",
      "..dhsssssssshdkd"] + _face()[1:],
     [".....dddddd.....",
      "...ddkkkkkkdd...",
      "..dkkkkkkkkkkd..",
      "..dkkwkkkkwkkd..",
      "..dkkkkddkkkkd..",
      "..dhhhdkkdhhhd..",
      ".dsdhdkddkdhdsd.",
      ".dsdhdkdhdkdhsd.",
      "..ddhhdhhhdhdd..",
      "...ddhhsshhdd...",
      "....dddssddd...."],
     ["....ddddddd.....",
      "..ddkkkkkkkdd...",
      ".dkkwkkkkkwkkd..",
      ".dkkkkkkkkkkkd..",
      ".dkkkkkkkkkkkddd",
      ".dsshhhhhhhhdkkd",
      "..dsdssshhhhhdkd",
      ".dssdsshsshhhdd.",
      "..dsmsssshhhhd..",
      "...dsssshhhhd...",
      "....ddddddddd..."])

head("bun",
     ["......dddd......",
      ".....dh++hd.....",
      "....ddhhhhdd....",
      "..ddhhddddhhdd..",
      "..dhhhhhhhhhhd..",
      "..dhhsssssshhd.."] + _face()[1:],
     ["......dddd......",
      ".....dh++hd.....",
      "....dhhhhhhd....",
      "..ddhdhhhhdhdd..",
      "..dhhhddddhhhd..",
      "..dhhhhhhhhhhd.."] + _BACK[1:],
     ["....ddddddd.....",
      "..ddhhhhhhhdd...",
      ".dhhhhh++hhhhdd.",
      ".dhhhhhhhhhhdh+d",
      ".dhhhhhhhhhhdhhd",
      ".dsshhhhhhhhhdd.",
      "..dsdssshhhhhhd.",
      ".dssdsshsshhhhd.",
      "..dsmsssshhhhd..",
      "...dsssshhhhd...",
      "....ddddddddd..."])

head("bald",
     [".....dddddd.....",
      "...ddssssssdd...",
      "..dsswwsssssssd.",
      "..dssssssssssd..",
      "..dhsssssssshd..",
      "..dhsssssssshd.."] + _face()[1:],
     [".....dddddd.....",
      "...ddssssssdd...",
      "..dsswwsssssssd.",
      "..dssssssssssd..",
      "..dssssssssssd..",
      "..dssssssssssd..",
      ".dsdssssssssdsd.",
      ".dsdhsssssshdsd.",
      "..ddhhhhhhhhdd..",
      "...ddhhhhhhdd...",
      "....ddssssdd...."],
     ["....ddddddd.....",
      "..ddssssssssdd..",
      ".dsswwsssssssd..",
      ".dssssssssssssd.",
      ".dssssssssssssd.",
      ".dsssssssshhhhd.",
      "..dsdsssssshhhd.",
      ".dssdsssssshhhd.",
      "..dsmsssshhhhd..",
      "...dssssssssd...",
      "....ddddddddd..."])

# ------------------------------------------------------------------------------------------------------------ bodies
BODIES = {}


def body(name, F, B, L, WF, WB, WL):
    for v, rows, n in (("F", F, 5), ("B", B, 5), ("L", L, 5), ("WF", WF, 4), ("WB", WB, 4), ("WL", WL, 4)):
        assert len(rows) == n, (name, v, len(rows))
        for r in rows:
            assert len(r) == 16 and set(r) <= set(".dswh+mcpk"), (name, v, r, len(r))
    BODIES[name] = dict(F=F, B=B, L=L, WF=WF, WB=WB, WL=WL)


body("coat",
     ["...dccccccccd...",
      "..dcdccccccdcd..",
      "..dsdccccccdsd..",
      "....dppddppd....",
      "....ddd..ddd...."],
     ["...dccccccccd...",
      "..dcdccccccdcd..",
      "..dsdccccccdsd..",
      "....dppddppd....",
      "....ddd..ddd...."],
     ["....dccccccd....",
      "....dccdcccd....",
      "....dcsdcccd....",
      ".....dppppd.....",
      "....dddddd......"],
     ["..dsdccccccccd..",
      "...ddccccccddsd.",
      "....dppdddddd...",
      "....ddd........."],
     ["..dsdccccccccd..",
      "...ddccccccddsd.",
      "....dppdddddd...",
      "....ddd........."],
     ["...dsdcccccd....",
      "....ddccccccd...",
      "...dppddddppd...",
      "..ddd.....ddd..."])

body("robe",
     ["...dccccccccd...",
      "..dcdccccccdcd..",
      "..dsdccccccdsd..",
      "...dccccccccd...",
      "...dddddddddd..."],
     ["...dccccccccd...",
      "..dcdccccccdcd..",
      "..dsdccccccdsd..",
      "...dccccccccd...",
      "...dddddddddd..."],
     ["....dccccccd....",
      "....dccdcccd....",
      "....dcsdcccd....",
      "....dccccccdd...",
      "....ddddddddd..."],
     ["..dsdccccccccd..",
      "...dccccccccdsd.",
      "..dccccccccccd..",
      "..dppddddddd...."],
     ["..dsdccccccccd..",
      "...dccccccccdsd.",
      "..dccccccccccd..",
      "..dppddddddd...."],
     ["...dsdcccccd....",
      "....ddccccccd...",
      "...dcccccccccd..",
      "..dppddddddddd.."])


# ------------------------------------------------------------------------------------------------------------ details
def _row(y, xs, v):
    return [(x, y, v) for x in xs]


# (x, y, colour) in the standing frame; a walking frame moves them down one row
FX = {
    "glasses":    dict(F=[(4, 6, 2), (6, 6, 2), (7, 6, 2), (8, 6, 2), (9, 6, 2), (11, 6, 2), (5, 8, 2), (10, 8, 2)],
                       L=[(3, 6, 2), (5, 6, 2), (6, 6, 2), (7, 6, 2)]),
    "lappets":    dict(B=[(6, 11, 1), (6, 12, 1), (6, 13, 1), (9, 11, 1), (9, 12, 1), (9, 13, 1)]),
    "sunglasses": dict(F=_row(6, range(3, 13), 3) + _row(7, (4, 5, 6, 9, 10, 11), 3), L=_row(6, range(2, 9), 3) + _row(7, (3, 4), 3)),
    "monocle":    dict(F=[(9, 6, 3), (11, 6, 3), (9, 7, 3), (11, 7, 3), (10, 8, 3), (12, 9, 3)], L=[(3, 6, 3), (5, 6, 3)]),
    "angry":      dict(F=[(4, 5, 3), (5, 5, 3), (10, 5, 3), (11, 5, 3)], L=[(3, 5, 3), (4, 5, 3)]),
    "tired":      dict(F=[(5, 6, 1), (10, 6, 1)], L=[(4, 6, 1)]),       # half shut eyes
    "tie":        dict(F=[(7, 11, 1), (8, 11, 1), (7, 12, 3), (8, 12, 3), (7, 13, 3), (8, 13, 3)]),
    "badge":      dict(F=[(9, 12, 1)], L=[(8, 12, 1)]),
    "belt":       dict(F=_row(13, range(5, 11), 3) + [(7, 13, 1)], B=_row(13, range(5, 11), 3), L=_row(13, (8, 9, 10), 3)),
    "buttons":    dict(F=[(7, 11, 1), (7, 12, 3), (7, 13, 1)]),
    "collar":     dict(F=[(7, 11, 1), (8, 11, 1)], B=_row(11, (6, 7, 8, 9), 1), L=[(5, 11, 1)]),
    "cross":      dict(F=[(7, 11, 1), (8, 11, 1), (7, 12, 1), (8, 12, 1), (6, 12, 1), (9, 12, 1), (7, 13, 1), (8, 13, 1)]),
    "chain":      dict(F=[(5, 11, 1), (6, 12, 1), (7, 12, 1), (8, 12, 1), (9, 12, 1), (10, 11, 1)]),
    "sash":       dict(F=[(5, 11, 1), (6, 11, 1), (7, 12, 1), (8, 12, 1), (9, 13, 1), (10, 13, 1)],
                       B=[(10, 11, 1), (9, 11, 1), (8, 12, 1), (7, 12, 1), (6, 13, 1), (5, 13, 1)], L=[(6, 11, 1), (7, 12, 1), (8, 13, 1)]),
    "bag":        dict(F=[(5, 11, 3), (6, 12, 3), (12, 13, 3), (13, 13, 1), (12, 14, 3), (13, 14, 3)],
                       B=[(10, 11, 3), (9, 11, 3), (8, 12, 3), (7, 12, 3), (2, 12, 3), (3, 12, 3), (4, 12, 3), (5, 12, 3), (1, 13, 3), (2, 13, 1),
                          (3, 13, 1), (4, 13, 1), (5, 13, 1), (6, 13, 3), (2, 14, 3), (3, 14, 3), (4, 14, 3), (5, 14, 3)],
                       L=[(9, 12, 3), (10, 12, 1), (11, 12, 3), (9, 13, 3), (10, 13, 3), (11, 13, 3)]),
    "spikes":     dict(F=[(2, 10, 3), (13, 10, 3), (1, 11, 3), (14, 11, 3)], B=[(2, 10, 3), (13, 10, 3), (1, 11, 3), (14, 11, 3)],
                       L=[(12, 11, 3), (13, 10, 3)]),
    "staff":      dict(F=_row(8, (14,), 1) + _row(9, (14,), 1) + [(14, y, 3) for y in range(10, 16)],
                       B=_row(8, (1,), 1) + _row(9, (1,), 1) + [(1, y, 3) for y in range(10, 16)], L=[(2, y, 3) for y in range(9, 16)]),
    "beard":      dict(F=[(6, 8, 3), (9, 8, 3), (4, 9, 3), (11, 9, 3), (5, 10, 3), (10, 10, 3), (6, 11, 3), (9, 11, 3), (7, 12, 3), (8, 12, 3)] + _row(9, range(5, 11), 1) + _row(10, range(6, 10), 1) + _row(11, (7, 8), 1),
                       L=[(6, 8, 3), (2, 9, 3), (8, 9, 3), (2, 10, 3), (7, 10, 3), (3, 11, 3), (6, 11, 3), (4, 12, 3), (5, 12, 3)]
                       + _row(9, range(3, 8), 1) + _row(10, range(3, 7), 1) + _row(11, (4, 5), 1)),
    "shortbeard": dict(F=_row(9, range(5, 11), 3) + _row(10, range(6, 10), 3), L=_row(9, range(3, 8), 3) + _row(10, range(4, 7), 3)),
    "number":     dict(F=[(6, 12, 1), (8, 12, 1), (9, 12, 1)], B=[(6, 12, 1), (8, 12, 1), (9, 12, 1)]),
}

# slug: head, body, hair colour, cloth colour, hat colour, trousers colour (dark unless given), details.  Colours: 1 light, 2 the palette colour, 3 dark.
# Heads follow the battle portraits (art/cast.py): a character with a cap in battle has that cap on the map.
PEOPLE = {
    "chris":     dict(head="messy", body="coat", hair=3, cloth=2, fx=("bag", "tired")),
    "kris":      dict(head="messylong", body="coat", hair=3, cloth=2, fx=("bag", "tired")),
    "cop":       dict(head="cap", body="coat", hair=3, cloth=2, hat=2, fx=("badge", "belt")),
    "cop2":      dict(head="cap", body="coat", hair=3, cloth=3, hat=2, fx=("sunglasses", "badge", "belt")),
    "cop_chief": dict(head="cap", body="coat", hair=3, cloth=3, hat=2, fx=("tired", "badge", "belt")),
    "priest":    dict(head="skullcap", body="robe", hair=3, cloth=3, hat=2, fx=("collar", "buttons")),
    "monsignor": dict(head="mitre", body="robe", hair=3, cloth=2, hat=2, fx=("chain", "lappets")),
    "bishop":    dict(head="mitre", body="robe", hair=3, cloth=2, hat=2, fx=("staff", "cross", "lappets")),
    "suit":      dict(head="bowler", body="coat", hair=3, cloth=2, hat=3, fx=("monocle", "tie")),
    "suit2":     dict(head="bald", body="coat", hair=3, cloth=3, fx=("sunglasses", "tie")),
    "suit_f":    dict(head="bun", body="robe", hair=3, cloth=2, fx=("glasses",)),
    "hoodie":    dict(head="hood", body="coat", hair=3, cloth=2, hat=2, fx=("tired", "bag")),
    "beggar":    dict(head="hood", body="coat", hair=3, cloth=3, hat=2, fx=("tired", "bag")),
    "beggar2":   dict(head="bald", body="coat", hair=3, cloth=2, fx=("shortbeard", "bag")),
    "nun":       dict(head="veil", body="robe", hair=3, cloth=3, hat=3, fx=("cross",)),
    "nun2":      dict(head="veil", body="robe", hair=3, cloth=2, hat=2, fx=("cross",)),
    "punk":      dict(head="mohawk", body="coat", hair=2, cloth=3, pants=2, fx=("angry", "spikes")),
    "thug":      dict(head="bandana", body="coat", hair=3, cloth=3, pants=2, hat=2, fx=("angry", "chain")),
    "choir":     dict(head="short", body="robe", hair=3, cloth=2, fx=("sash",)),
    "choir2":    dict(head="bun", body="robe", hair=3, cloth=2, fx=("sash",)),
    "elder_m":   dict(head="bald", body="robe", hair=3, cloth=2, fx=("beard", "staff")),
    "elder_m2":  dict(head="short", body="robe", hair=2, cloth=3, fx=("glasses", "beard", "staff")),
    "elder_f":   dict(head="bun", body="robe", hair=2, cloth=3, fx=("glasses", "tired")),
    "elder_f2":  dict(head="veil", body="robe", hair=2, cloth=3, hat=2, fx=("glasses",)),
}


def build(slug, view, walk):
    """-> 16 lists of colour numbers (0 clear) for view F, B or L."""
    r = PEOPLE[slug]
    hair, cloth = r["hair"], r["cloth"]
    hat = r.get("hat", cloth)
    col = {".": 0, "d": 3, "s": 1, "w": 1, "h": hair, "+": 2 if hair == 3 else 1, "m": 2, "c": cloth, "p": r.get("pants", 3), "k": hat}
    h = HEADS[r["head"]][view]
    b = BODIES[r["body"]][("W" if walk else "") + view]
    g = [[0] * 16 for _ in range(16)]
    if walk:
        for y, row in enumerate(h):
            g[y + 1] = [col[ch] for ch in row]
        for y, row in enumerate(b):
            for x, ch in enumerate(row):
                if ch != ".":
                    g[12 + y][x] = col[ch]
    else:
        for y, row in enumerate(h + b):
            g[y] = [col[ch] for ch in row]
    # veils and hoods carry their shine in the mid colour, or in light when the cloth already is the mid colour
    if r["head"] == "veil" and view in "BL" and hat == 2:
        for y, row in enumerate(h):
            for x, ch in enumerate(row):
                if ch == "+" and y + walk < 16:
                    g[y + walk][x] = 1
    for name in r.get("fx", ()):
        for (x, y, c) in FX[name].get(view, []):
            if walk:
                if name == "staff":
                    y = y + 1
                elif y >= 14:
                    continue
                else:
                    y = y + 1
            if y < 16:
                g[y][x] = c
    return g


def rows(slug):
    """-> 96 rows: stand down, up, left, then walk down, up, left."""
    sheet = []
    for walk in (False, True):
        for view in "FBL":
            sheet += build(slug, view, walk)
    return sheet


def preview(slugs, path, pal=((236, 236, 236), (248, 200, 150), (200, 64, 56), (16, 16, 24)), scale=6, per_row=2):
    from PIL import Image
    n = len(slugs)
    cw = 6 * 18
    im = Image.new("RGB", (per_row * (cw + 8), ((n + per_row - 1) // per_row) * 20), (120, 120, 120))
    for i, s in enumerate(slugs):
        sheet = rows(s)
        ox, oy = (i % per_row) * (cw + 8), (i // per_row) * 20
        for f in range(6):
            for y in range(16):
                for x in range(16):
                    im.putpixel((ox + f * 18 + 1 + x, oy + 2 + y), pal[sheet[f * 16 + y][x]])
    im.resize((im.width * scale, im.height * scale), Image.NEAREST).save(path)


if __name__ == "__main__":
    preview(list(PEOPLE), "/home/claude/scratch/spr/chibi2.png")
