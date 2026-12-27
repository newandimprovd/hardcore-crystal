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
      "..dhsssssssshd.."] + [".dsssdssssdsssd.", ".dsssdssssdsssd."] + _face()[3:],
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

# --- heads for the other four areas
_HIDE = _face()[1:]                                                      # rows 6..10 of a front view under a brim
_OPEN = [".dsssdssssdsssd.", ".dsssdssssdsssd."] + _face()[3:]        # the same rows with no hair at the sides
_LF = [".dhdsdssssdsdhd.", ".dhdsdssssdsdhd.", ".dhhdssmmssdhhd.", ".dhhhdssssdhhhd.", ".dhhdddddddhhhd."]    # long hair, rows 6..10
_LB = [".dhhhhhhhhhhhhd.", ".dhhhhhhhh+hhhd.", ".dhhhhhhh+hhhhd.", "..dhhhdhhhdhhd..", "...ddd.ddd.dd..."]
_LL = ["..dsdsshhhhhhhd.", ".dssdsshhhh+hhd.", "..dsmssshhh+hhd.", "...dsssdhhhhhhhd", "....dddddhhhhdd."]
_LONG5 = (".dhhhshhsshhhhd.", ".dhhhhhhhhhhhhd.", ".dsshhhhhhhhhhhd")    # row 5 front, back, side

head("long",
     [".....dddddd.....", "...ddhhhhhhdd...", "..dhhhhhhh++hd..", ".dhhhhhhhhhh+hd.", ".dhhhhhhhhhhhhd.", _LONG5[0]] + _LF,
     [".....dddddd.....", "...ddhhhhhhdd...", "..dhhhh+++hhhd..", ".dhh++hhh+hhhhd.", ".dh+hhhhhhhhhhd.", _LONG5[1]] + _LB,
     ["....ddddddd.....", "..ddhhhhhhhdd...", ".dhhhhh++hhhhd..", ".dhhhhhhhhhhhhd.", ".dhhhhhhhhhhhhhd", _LONG5[2]] + _LL)

head("crown",
     ["....d..dd..d....", "...dkddkkddkd...", "..ddkkkkkkkkdd..", ".dhddddddddddhd.", ".dhhhhhhhhhhhhd.", _LONG5[0]] + _LF,
     ["....d..dd..d....", "...dkddkkddkd...", "..ddkkkkkkkkdd..", ".dhddddddddddhd.", ".dhhh+hhhhhhhhd.", _LONG5[1]] + _LB,
     ["...d..dd..d.....", "..dkddkkddkd....", "..ddkkkkkkkkdd..", ".dhhddddddddhhd.", ".dhhhhhhhhhhhhhd", _LONG5[2]] + _LL)

head("antlers",
     ["dd.d........d.dd", ".dwd.dddddd.dwd.", "..dwdhhhhhhdwd..", ".dhdwdhhhhdwdhd.", ".dhhhhhhhhhhhhd.", _LONG5[0]] + _LF,
     ["dd.d........d.dd", ".dwd.dddddd.dwd.", "..dwdhhhhhhdwd..", ".dhdwdhhhhdwdhd.", ".dhhhhhhhhhhhhd.", _LONG5[1]] + _LB,
     ["..dd.d..........", "...dwd.ddddd....", ".d.dwdhhhhhhdd..", ".dwwwdhhhhhhhhd.", ".dhdddhhhhhhhhhd", _LONG5[2]] + _LL)

head("witch",
     ["........ddd.....", "......ddkkkd....", ".....dkkkkd.....", "....dmmmmmmd....", "ddkkkkkkkkkkkkdd", ".dddddddddddddd."] + _LF,
     ["........ddd.....", "......ddkkkd....", ".....dkkkkd.....", "....dmmmmmmd....", "ddkkkkkkkkkkkkdd", ".dddddddddddddd."] + _LB,
     [".........ddd....", ".......ddkkd....", "......dkkkd.....", "....dmmmmmmd....", "ddkkkkkkkkkkkkd.", "ddddddddddddddd."] + _LL)

_BRIM = [".....dddddd.....", "....dkkkkkkd....", "...dkkkwwkkkd...", "...dmmmmmmmmd...", "ddkkkkkkkkkkkkdd", ".dddddddddddddd."]
_BRIM_L = ["....dddddd......", "...dkkkkkkd.....", "..dkkkwwkkkd....", "..dmmmmmmmmd....", "ddkkkkkkkkkkkkd.", "ddddddddddddddd."]
head("sunhat", _BRIM + _HIDE, _BRIM + _BACK[1:], _BRIM_L + _SIDE[1:])
head("sunhatlong", _BRIM + _LF, _BRIM + _LB, _BRIM_L + _LL)

head("visor",
     [".....dddddd.....", "...ddhhhhhhdd...", "..dhhhhhhh++hd..", "..dkkkkkkkkkkd..", ".dkkkkkkkkkkkkd.", "..dddddddddddd.."] + _HIDE,
     [".....dddddd.....", "...ddhhhhhhdd...", "..dhhhh+++hhhd..", "..dkkkkkkkkkkd..", "..dhhhhhhhhhhd..", "..dhhhhhhhhhhd.."] + _BACK[1:],
     ["....ddddddd.....", "..ddhhhhhhhdd...", ".dhhhhh++hhhhd..", ".dkkkkkkkkkkkkd.", "dkkkkkkhhhhhhhd.", "ddddddddhhhhhhd."] + _SIDE[1:])

_TOP = ["....dddddddd....", "....dkwkkkkd....", "....dkwkkkkd....", "....dmmmmmmd....", "..dddddddddddd.."]
head("tophat", _TOP + _face(), _TOP + _BACK,
     ["...dddddddd.....", "...dkwkkkkd.....", "...dkwkkkkd.....", "...dmmmmmmd.....", "dddddddddddddd.."] + _SIDE)

_VF = ["..dksssssssskd.."]
head("swimcap",
     [".....dddddd.....", "...ddkkkkkkdd...", "..dkkkkwwkkkkd..", "..dkkkkkkkkkkd..", "..dkkkkkkkkkkd.."] + _VF + _HIDE,
     [".....dddddd.....", "...ddkkkkkkdd...", "..dkkkkwwkkkkd..", "..dkkkkkkkkkkd..", "..dkkkkkkkkkkd..", "..dkkkkkkkkkkd..",
      ".dsdkkkkkkkkdsd.", ".dsddkkkkkkddsd.", "..ddsddddddsdd..", "...ddssssssdd...", "....ddssssdd...."],
     ["....ddddddd.....", "..ddkkkkkkkdd...", ".dkkkkwwkkkkkd..", ".dkkkkkkkkkkkkd.", ".dkkkkkkkkkkkkd.", ".dsssssskkkkkkd.",
      "..dsdsssskkkkkd.", ".dssdssssskkkd..", "..dsmssssssdd...", "...dssssssssd...", "....ddddddddd..."])

_HF = ["dhhdsdssssdsdhhd", "dhhdsdssssdsdhhd", ".ddddssmmssdddd.", "...dssssssssd...", "....dddddddd...."]    # face between two masses of hair
head("bushy",
     ["...dddddddddd...", ".ddhhh++hhhhhdd.", "dhhhh+hhhhhhhhhd", "dhhhhhhhhhhhhhhd", "dhhhhhhhhhhhhhhd", "dhhhshhsshhshhhd"] + _HF,
     ["...dddddddddd...", ".ddhhh+++hhhhdd.", "dhhh++hhh++hhhhd", "dhh+hhhhhhhhhhhd", "dhhhhhhhhhhhhhhd", "dhhhhhhhhhh+hhhd",
      "dhhhhhhhhh+hhhhd", "dhhhhhhhhhhhhhhd", ".ddhhhhhhhhhhdd.", "...ddhsssshdd...", "....ddssssdd...."],
     ["....dddddddd....", "..ddhhh++hhhdd..", ".dhhhh+hhhhhhhd.", "dhhhhhhhhhhhhhhd", "dhhhhhhhhhhhhhhd", ".dsshhhhhhhhhhhd",
      "..dsdssshhhhhhhd", ".dssdsshshhhhhhd", "..dsmsssshhhhhd.", "...dsssshhhhdd..", "....dddddddd...."])

head("wig",
     ["...dddddddddd...", ".ddwwwwwwwwwwdd.", "dwwwwwwwwwwwwwwd", "dwdwwdwwwwdwwdwd", "dwwwddddddddwwwd", "dwdwdssssssdwdwd",
      "dwwdsdssssdsdwwd", "dwdwsdssssdswdwd", ".ddddssmmssdddd.", "...dssssssssd...", "....dddddddd...."],
     ["...dddddddddd...", ".ddwwwwwwwwwwdd.", "dwwwwwwwwwwwwwwd", "dwdwwdwwwwdwwdwd", "dwwwwwwddwwwwwwd", "dwdwwdwwwwdwwdwd",
      "dwwwwwwddwwwwwwd", "dwdwwdwwwwdwwdwd", ".ddwwwwwwwwwwdd.", "...ddhsssshdd...", "....ddssssdd...."],
     ["....dddddddd....", "..ddwwwwwwwwdd..", ".dwwwwwwwwwwwwd.", "dwdwwdwwwdwwdwwd", "dddddddwwwwwwwwd", ".dsssssdwdwwdwwd",
      "..dsdsssdwwwwwwd", ".dssdsssdwdwwdwd", "..dsmssssdwwwwd.", "...dssssssddwd..", "....ddddddddd..."])

head("pigtails",                                                       # two bunches tied high with ribbons
     [".....dddddd.....", ".dd.dhhhhhhd.dd.", "dhhdhhhhhh++dhhd", "dhhwhhhhhhhhwhhd", ".ddhhhhhhhhhhdd.", "..dhssshhssshd.."] + _HIDE,
     [".....dddddd.....", ".dd.dhhhhhhd.dd.", "dhhdhh+++hhhdhhd", "dhhwhhhhdhhhwhhd", ".ddhhhhhdhhhhdd."] + _BACK,
     ["....ddddddd.....", "..ddhhhhhhhdddd.", ".dhhhhh++hhdhhhd", ".dhhhhhhhhhwhhhd", ".dhhhhhhhhhdhhd."] + _SIDE)

_JEST = ["dwd..........dwd", "dkkd........dwwd", ".dkkddddddddwwd.", "..dkkkkkwwwwwd..", "..dkkkkkwwwwwd..", "..dddddddddddd.."]
head("jester", _JEST + _HIDE, _JEST + _BACK[1:],
     ["..........dwd...", ".........dkkd...", "....dddddkkd....", "..ddkkkkwwwwd...", ".dkkkkkkwwwwwd..", "ddddddddddddddd."] + _SIDE[1:])

_HLM = [".....dddddd.....", "...ddkkkkkkdd...", "..dkkkwwkkkkkd..", "..dkkwwkkkkkkd..", ".dkkkkkkkkkkkkd."]
_HLF = ["..dkddddddddkd..", ".dkdsdssssdsdkd.", ".dkdsdssssdsdkd.", ".dkdsssmmsssdkd.", "..ddssssssssdd..", "....dddddddd...."]
_HLB = [".dkkkkkkkkkkkkd.", ".dkkkkkkkkkkkkd.", ".dkkddddddddkkd.", "..ddhhhhhhhhdd..", "...ddhsssshdd...", "....ddssssdd...."]
_HLL = [".dsssddkkkkkkkd.", "..dsdssdkkkkkkd.", ".dssdsssdkkkkd..", "..dsmsssdkkkkd..", "...dssssddkkd...", "....ddddddddd..."]
head("helmet", _HLM + _HLF, _HLM + _HLB,
     ["....ddddddd.....", "..ddkkkkkkkdd...", ".dkkkwwkkkkkkd..", ".dkkwkkkkkkkkkd.", "ddddddkkkkkkkkd."] + _HLL)
_HORN = [".d...dddddd...d.", "dwd.dkkkkkkd.dwd", "dwwdkkkwwkkkdwwd", ".dwdkkwwkkkkdwd.", ".dddkkkkkkkkddd."]
head("hornhelm", _HORN + _HLF, _HORN + _HLB,
     ["................", ".dd.ddddddd.....", ".dwddkkkkkkdd...", "..dwwdkkkkkkkd..", "..ddwdkkkkkkkkd."] + _HLL)

head("horns",
     ["dd............dd", "dwd..dddddd..dwd", "dwwddssssssddwwd", ".dwwdsswsssdwwd.", "..ddssssssssdd..", "..dhsssssssshd.."] + _OPEN,
     ["dd............dd", "dwd..dddddd..dwd", "dwwddssssssddwwd", ".dwwdssssssdwwd.", "..ddssssssssdd..", "..dssssssssssd..",
      ".dsdssssssssdsd.", ".dsdhsssssshdsd.", "..ddhhhhhhhhdd..", "...ddhhhhhhdd...", "....ddssssdd...."],
     ["..dd............", "..dwd.ddddd.....", "..dwwdssssssdd..", "...dwwdssssssd..", ".dssdssssssssssd", ".dsssssssshhhhd.",
      "..dsdsssssshhhd.", ".dssdsssssshhhd.", "..dsmsssshhhhd..", "...dssssssssd...", "....ddddddddd..."])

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


# the walking legs and the profile's lower rows that several outfits share
_SHIRT_L = "....dccccccd....", "....dccdcccd....", "....dcsdcccd...."

body("dress",                                                            # a waist and a skirt that flares, swaying as she walks
     ["....dccccccd....", "...dsdccccdsd...", "...ddccccccdd...", "..dccccccccccd..", "..dddddddddddd.."],
     ["....dccccccd....", "...dsdccccdsd...", "...ddccccccdd...", "..dccccccccccd..", "..dddddddddddd.."],
     ["....dcccccd.....", "....dsdccccd....", "....ddccccd.....", "...dccccccccd...", "...dddddddddd..."],
     ["..dsdccccccd....", "...ddccccccdsd..", ".dccccccccccd...", ".dddddddddddd..."],
     ["..dsdccccccd....", "...ddccccccdsd..", ".dccccccccccd...", ".dddddddddddd..."],
     ["...dsdcccd......", "....ddcccdd.....", "...dccccccccd...", "..dsdddddddsd..."])

body("bare",
     ["...dssssssssd...", "..dsdssssssdsd..", "..dsdccccccdsd..", "....dssddssd....", "....ddd..ddd...."],
     ["...dssssssssd...", "..dsdssssssdsd..", "..dsdccccccdsd..", "....dssddssd....", "....ddd..ddd...."],
     ["....dssssssd....", "....dssdsssd....", "....dcsdcccd....", ".....dssssd.....", "....dddddd......"],
     ["..dsdssssssssd..", "...ddccccccddsd.", "....dssdddddd...", "....ddd........."],
     ["..dsdssssssssd..", "...ddccccccddsd.", "....dssdddddd...", "....ddd........."],
     ["...dsdsssssd....", "....ddccccccd...", "...dssddddssd...", "..ddd.....ddd..."])

body("shorts",
     ["...dccccccccd...", "..dcdccccccdcd..", "..dsdppppppdsd..", "....dssddssd....", "....ddd..ddd...."],
     ["...dccccccccd...", "..dcdccccccdcd..", "..dsdppppppdsd..", "....dssddssd....", "....ddd..ddd...."],
     [_SHIRT_L[0], _SHIRT_L[1], "....dpsdpppd....", ".....dssssd.....", "....dddddd......"],
     ["..dsdccccccccd..", "...ddppppppddsd.", "....dssdddddd...", "....ddd........."],
     ["..dsdccccccccd..", "...ddppppppddsd.", "....dssdddddd...", "....ddd........."],
     ["...dsdcccccd....", "....ddppppppd...", "...dssddddssd...", "..ddd.....ddd..."])

body("swim",
     ["...dsccccccsd...", "..dsdccccccdsd..", "..dsdccccccdsd..", "....dssddssd....", "....ddd..ddd...."],
     ["...dsssccsssd...", "..dsdccccccdsd..", "..dsdccccccdsd..", "....dssddssd....", "....ddd..ddd...."],
     ["....dsccccsd....", _SHIRT_L[1], _SHIRT_L[2], ".....dssssd.....", "....dddddd......"],
     ["..dsdccccccccd..", "...ddccccccddsd.", "....dssdddddd...", "....ddd........."],
     ["..dsdccccccccd..", "...ddccccccddsd.", "....dssdddddd...", "....ddd........."],
     ["...dsdcccccd....", "....ddccccccd...", "...dssddddssd...", "..ddd.....ddd..."])

body("armor",
     ["..dwwdccccdwwd..", "..dcdcwccccdcd..", "..dsdccccccdsd..", "....dppddppd....", "....ddd..ddd...."],
     ["..dwwdccccdwwd..", "..dcdccccccdcd..", "..dsdccccccdsd..", "....dppddppd....", "....ddd..ddd...."],
     ["....dwwccccd....", _SHIRT_L[1], _SHIRT_L[2], ".....dppppd.....", "....dddddd......"],
     ["..dwdccccccwwd..", "...ddccccccddsd.", "....dppdddddd...", "....ddd........."],
     ["..dwdccccccwwd..", "...ddccccccddsd.", "....dppdddddd...", "....ddd........."],
     ["...dwdcccccd....", "....ddccccccd...", "...dppddddppd...", "..ddd.....ddd..."])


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
    "stripes":    dict(F=_row(12, range(5, 11), 1), B=_row(12, range(5, 11), 1), L=_row(12, (8, 9, 10), 1)),
    "aloha":      dict(F=[(5, 11, 1), (9, 12, 1), (6, 13, 1), (10, 11, 3)], B=[(6, 11, 1), (10, 12, 1), (7, 13, 1)], L=[(6, 11, 1), (9, 12, 1)]),
    "rod":        dict(F=[(13, 13, 3), (14, 12, 3), (14, 11, 3), (15, 10, 3), (15, 9, 3), (15, 8, 3), (15, 7, 3)],
                       B=[(2, 13, 3), (1, 12, 3), (1, 11, 3), (0, 10, 3), (0, 9, 3), (0, 8, 3), (0, 7, 3)],
                       L=[(3, 13, 3), (2, 12, 3), (1, 11, 3), (1, 10, 3), (0, 9, 3), (0, 8, 3), (0, 7, 3)]),
    "tray":       dict(F=_row(12, (12, 13, 14, 15), 3) + [(13, 11, 1), (14, 11, 1), (13, 10, 3), (14, 10, 3), (12, 11, 3), (15, 11, 3)],
                       B=_row(12, (0, 1, 2, 3), 3) + [(1, 11, 1), (2, 11, 1), (1, 10, 3), (2, 10, 3), (0, 11, 3), (3, 11, 3)],
                       L=_row(12, (1, 2, 3, 4), 3) + [(2, 11, 1), (3, 11, 1), (2, 10, 3), (3, 10, 3), (1, 11, 3), (4, 11, 3)]),
    "mask":       dict(F=_row(8, range(5, 11), 1) + _row(9, range(6, 10), 1) + [(4, 8, 3), (11, 8, 3), (5, 9, 3), (10, 9, 3)] + _row(10, range(6, 10), 3),
                       L=_row(8, (2, 3, 4, 5), 1) + _row(9, (3, 4, 5), 1) + [(6, 8, 3)]),
    "goggles":    dict(F=[(4, 4, 3), (5, 4, 1), (6, 4, 3), (7, 4, 3), (8, 4, 3), (9, 4, 3), (10, 4, 1), (11, 4, 3), (5, 3, 3), (10, 3, 3)],
                       B=_row(4, range(3, 13), 3), L=[(2, 4, 3), (3, 4, 1), (4, 4, 3), (3, 3, 3)] + _row(4, range(5, 13), 3)),
    "ribs":       dict(F=[(5, 11, 3), (6, 11, 3), (9, 11, 3), (10, 11, 3), (6, 12, 3), (9, 12, 3)], B=[(7, 11, 3), (8, 11, 3), (7, 12, 3), (8, 12, 3)],
                       L=[(7, 11, 3), (8, 12, 3)]),
    "tail":       dict(F=[(12, 13, 3), (13, 13, 3), (14, 12, 3), (14, 11, 3), (13, 11, 3)],
                       B=[(7, 13, 3), (8, 13, 3), (8, 14, 3), (9, 15, 3), (10, 15, 3), (11, 14, 3), (12, 13, 3)],
                       L=[(11, 13, 3), (12, 13, 3), (13, 12, 3), (14, 11, 3), (14, 10, 3), (13, 10, 3)]),
    "wings":      dict(F=[(0, 9, 3), (0, 10, 3), (1, 10, 2), (0, 11, 3), (1, 11, 2), (2, 11, 3), (1, 12, 3), (15, 9, 3), (15, 10, 3), (14, 10, 2), (15, 11, 3),
                          (14, 11, 2), (13, 11, 3), (14, 12, 3)],
                       B=[(1, 9, 3), (1, 10, 3), (2, 9, 3), (2, 10, 2), (3, 10, 3), (2, 11, 3), (3, 11, 2), (4, 11, 3), (3, 12, 3),
                          (14, 9, 3), (14, 10, 3), (13, 9, 3), (13, 10, 2), (12, 10, 3), (13, 11, 3), (12, 11, 2), (11, 11, 3), (12, 12, 3)],
                       L=[(11, 11, 3), (12, 10, 3), (13, 9, 3), (14, 9, 3), (14, 10, 3), (13, 11, 3), (12, 12, 3), (13, 10, 2), (12, 11, 2)]),
    "fangs":      dict(F=[(6, 8, 3), (7, 8, 1), (8, 8, 1), (9, 8, 3), (7, 9, 3), (8, 9, 3)], L=[(3, 8, 3), (4, 8, 1), (5, 8, 3)]),
    "grin":       dict(F=[(6, 8, 3), (7, 8, 2), (8, 8, 2), (9, 8, 3), (7, 9, 3), (8, 9, 3)], L=[(3, 8, 3), (4, 8, 2), (5, 8, 3)]),
    "blush":      dict(F=[(4, 8, 2), (11, 8, 2)], L=[(6, 8, 2)]),
    "hollow":     dict(F=_row(6, (4, 5, 10, 11), 3) + _row(7, (4, 5, 10, 11), 3), L=_row(6, (3, 4), 3) + _row(7, (3, 4), 3)),
    "blank":      dict(F=[(5, 6, 1), (5, 7, 1), (10, 6, 1), (10, 7, 1), (7, 8, 1), (8, 8, 1)], L=[(4, 6, 1), (4, 7, 1), (4, 8, 1)]),
    "hem":        dict(F=_row(14, range(4, 12), 1), B=_row(14, range(4, 12), 1), L=_row(14, range(5, 11), 1)),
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
    # the other four areas
    "serf":      dict(head="bald", body="coat", hair=3, cloth=2, fx=("number", "tired")),
    "serf2":     dict(head="short", body="coat", hair=3, cloth=3, fx=("number", "tired")),
    "serf_f":    dict(head="bun", body="dress", hair=2, cloth=3, fx=("number", "tired")),
    "doc":       dict(head="short", body="coat", hair=3, cloth=2, fx=("glasses", "buttons")),
    "doc2":      dict(head="cap", body="coat", hair=3, cloth=2, hat=2, fx=("glasses", "buttons")),
    "doc_mad":   dict(head="bushy", body="coat", hair=3, cloth=2, fx=("goggles", "angry")),
    "clinician": dict(head="bun", body="coat", hair=3, cloth=2, fx=("mask", "glasses", "buttons")),
    "sailor":    dict(head="cap", body="coat", hair=3, cloth=2, hat=2, fx=("stripes", "shortbeard")),
    "sailor2":   dict(head="cap", body="coat", hair=2, cloth=2, hat=3, fx=("stripes",)),
    "kid_m":     dict(head="bandana", body="shorts", hair=3, cloth=2, hat=2, fx=("grin",)),
    "kid_m2":    dict(head="cap", body="shorts", hair=3, cloth=2, hat=2, fx=("blush",)),
    "kid_f":     dict(head="pigtails", body="dress", hair=2, cloth=3, fx=("blush",)),
    "forager":   dict(head="bushy", body="bare", hair=3, cloth=2, fx=("bag",)),
    "fisher":    dict(head="sunhat", body="coat", hair=3, cloth=2, hat=2, fx=("rod",)),
    "hiker":     dict(head="cap", body="shorts", hair=3, cloth=3, hat=2, fx=("shortbeard", "bag")),
    "birder":    dict(head="visor", body="coat", hair=3, cloth=2, hat=2, fx=("glasses", "bag")),
    "matriarch": dict(head="crown", body="dress", hair=3, cloth=2, hat=1, fx=("staff",)),
    "matchmaker": dict(head="bun", body="dress", hair=3, cloth=2, fx=("glasses", "chain")),
    "bather_m":  dict(head="short", body="bare", hair=3, cloth=2),
    "bather_f":  dict(head="long", body="swim", hair=2, cloth=2, fx=("blush",)),
    "swimmer_m": dict(head="swimcap", body="bare", hair=3, cloth=2, hat=2, fx=("goggles",)),
    "swimmer_f": dict(head="swimcap", body="swim", hair=3, cloth=2, hat=2, fx=("blush",)),
    "sunbather": dict(head="long", body="swim", hair=2, cloth=2, fx=("sunglasses",)),
    "lifeguard": dict(head="visor", body="bare", hair=3, cloth=2, hat=2, fx=("sash",)),
    "lifeguard2": dict(head="visor", body="bare", hair=2, cloth=3, hat=3, fx=("sunglasses",)),
    "tourist_m": dict(head="visor", body="shorts", hair=3, cloth=2, hat=1, fx=("sunglasses", "aloha")),
    "tourist_f": dict(head="sunhatlong", body="dress", hair=2, cloth=2, hat=1, fx=("sunglasses",)),
    "waiter":    dict(head="short", body="coat", hair=3, cloth=2, fx=("tie", "tray")),
    "forgotten": dict(head="short", body="robe", hair=2, cloth=3, fx=("blank",)),
    "resort_boss": dict(head="tophat", body="coat", hair=3, cloth=2, hat=2, fx=("sunglasses", "tie", "aloha")),
    "beach_bum": dict(head="bushy", body="bare", hair=3, cloth=2, fx=("sunglasses", "grin")),
    "guard":     dict(head="helmet", body="armor", hair=3, cloth=2, hat=2, fx=("angry", "belt")),
    "warden":    dict(head="hornhelm", body="armor", hair=3, cloth=3, hat=2, fx=("angry", "belt")),
    "jester":    dict(head="jester", body="coat", hair=3, cloth=2, hat=2, pants=2, fx=("stripes", "grin")),
    "firebreather": dict(head="mohawk", body="bare", hair=2, cloth=3, fx=("fangs",)),
    "demon_lord": dict(skin=2, head="horns", body="robe", hair=3, cloth=3, fx=("angry", "fangs", "chain", "tail")),
    "brute":     dict(skin=2, head="horns", body="bare", hair=3, cloth=3, fx=("angry", "spikes", "tail")),
    "imp":       dict(skin=2, head="horns", body="bare", hair=3, cloth=3, fx=("grin", "wings", "tail")),
    "imp2":      dict(skin=2, head="horns", body="bare", hair=3, cloth=3, fx=("fangs", "tail")),
    "damned":    dict(head="bald", body="bare", hair=3, cloth=2, fx=("hollow", "ribs")),
    "damned2":   dict(head="short", body="bare", hair=3, cloth=3, fx=("hollow", "ribs")),
    "joyce":     dict(head="tophat", body="coat", hair=2, cloth=2, hat=3, fx=("glasses", "tie", "tired")),
    "mr_pokemon": dict(head="short", body="coat", hair=3, cloth=2, fx=("glasses", "tie", "grin")),
    "steiner":   dict(head="bushy", body="coat", hair=2, cloth=3, fx=("glasses", "tie")),
    "cioran":    dict(head="bushy", body="coat", hair=3, cloth=3, fx=("tie", "tired")),
    "bruno":     dict(head="hood", body="robe", hair=3, cloth=2, hat=2, fx=("hem", "sash", "angry")),
    "sabbah":    dict(head="hood", body="robe", hair=3, cloth=2, hat=2, fx=("beard", "staff", "angry")),
    "crowley":   dict(head="bald", body="coat", hair=3, cloth=3, fx=("sunglasses", "collar", "grin")),
    "witch":     dict(head="witch", body="dress", hair=3, cloth=2, hat=3, fx=("glasses", "tired")),
    "hippie_m":  dict(head="crown", body="bare", hair=3, cloth=2, hat=2, fx=("shortbeard", "grin")),
    "hippie_f":  dict(head="crown", body="dress", hair=2, cloth=2, hat=1),
    "judge":     dict(head="wig", body="robe", hair=1, cloth=3, fx=("collar", "staff", "angry")),
    "shaman":    dict(head="antlers", body="bare", hair=3, cloth=2, fx=("sash", "staff", "angry")),
}


def build(slug, view, walk):
    """-> 16 lists of colour numbers (0 clear) for view F, B or L."""
    r = PEOPLE[slug]
    hair, cloth = r["hair"], r["cloth"]
    hat = r.get("hat", cloth)
    skin = r.get("skin", 1)
    col = {".": 0, "d": 3, "s": skin, "w": 1, "h": hair, "+": 2 if hair == 3 else 1, "m": 2 if skin == 1 else 3, "c": cloth, "p": r.get("pants", 3), "k": hat}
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
                if name in ("staff", "rod"):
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
