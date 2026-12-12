"""Chibi overworld figures: a 12 pixel head on a small body, in the proportions of the best Game Boy Color RPG sprites.
Original drawings.  Symbols: d dark, s skin, h hair, c cloth, p trousers or skirt, w light (skin colour used as white), . clear.
head(kind) and body(kind) return 16 rows per view (F front, B back, L left); build() paints the colours and overlays details."""
HEADS = {}
BODIES = {}

def _chk(rows, n):
    assert len(rows) == n, (len(rows), rows)
    for r in rows:
        assert len(r) == 16 and set(r) <= set("dshcpwk."), r
    return rows

# ---------------------------------------------------------------- heads, 10 rows each (rows 0..9)
HEADS["short"] = dict(
F=["....dddddddd....",
   "...dhhhhhhhhd...",
   "..dhhhhhhhhhhd..",
   "..dhhhhhhhhhhd..",
   "..dhhsssssshhd..",
   "..dhsdssssdshd..",
   "..dhsdssssdshd..",
   "..dssssssssssd..",
   "...dssssssssd...",
   "....dddddddd...."],
B=["....dddddddd....",
   "...dhhhhhhhhd...",
   "..dhhhhhhhhhhd..",
   "..dhhhhhhhhhhd..",
   "..dhhhhhhhhhhd..",
   "..dhhhhhhhhhhd..",
   "..dhhhhhhhhhhd..",
   "..dhhhhhhhhhhd..",
   "...dhhhhhhhhd...",
   "....dddddddd...."],
L=["....ddddddd.....",
   "...dhhhhhhhhd...",
   "..dhhhhhhhhhhd..",
   "..dhhhhhhhhhhd..",
   "..dsshhhhhhhhd..",
   "..dsdshhhhhhhd..",
   "..dsdshhhhhhhd..",
   "..dssshhhhhhd...",
   "...dsshhhhhd....",
   "....dddddddd...."])
HEADS["bald"] = {v: [r.replace("h", "s") for r in HEADS["short"][v]] for v in "FBL"}
HEADS["long"] = dict(
F=["....dddddddd....",
   "...dhhhhhhhhd...",
   "..dhhhhhhhhhhd..",
   "..dhhhhhhhhhhd..",
   "..dhhsssssshhd..",
   "..dhsdssssdshd..",
   "..dhsdssssdshd..",
   "..dhsssssssshd..",
   "..dhhdssssdhhd..",
   "..dhhhdddddhhd.."],
B=["....dddddddd....",
   "...dhhhhhhhhd...",
   "..dhhhhhhhhhhd..",
   "..dhhhhhhhhhhd..",
   "..dhhhhhhhhhhd..",
   "..dhhhhhhhhhhd..",
   "..dhhhhhhhhhhd..",
   "..dhhhhhhhhhhd..",
   "..dhhhhhhhhhhd..",
   "..dhhhddddhhhd.."],
L=["....ddddddd.....",
   "...dhhhhhhhhd...",
   "..dhhhhhhhhhhd..",
   "..dhhhhhhhhhhd..",
   "..dsshhhhhhhhd..",
   "..dsdshhhhhhhd..",
   "..dsdshhhhhhhd..",
   "..dssshhhhhhhd..",
   "...dshhhhhhhhd..",
   "....dhhhhhhhhd.."])
HEADS["cap"] = dict(
F=["....dddddddd....",
   "...dkkkkkkkkd...",
   "..dkkkkkwkkkkd..",
   "..dddddddddddd..",
   "..dhsssssssshd..",
   "..dhsdssssdshd..",
   "..dhsdssssdshd..",
   "..dssssssssssd..",
   "...dssssssssd...",
   "....dddddddd...."],
B=["....dddddddd....",
   "...dkkkkkkkkd...",
   "..dkkkkkkkkkkd..",
   "..dddddddddddd..",
   "..dhhhhhhhhhhd..",
   "..dhhhhhhhhhhd..",
   "..dhhhhhhhhhhd..",
   "..dhhhhhhhhhhd..",
   "...dhhhhhhhhd...",
   "....dddddddd...."],
L=["....ddddddd.....",
   "...dkkkkkkkkd...",
   ".dddkkkkkkkkkd..",
   ".dddddddddddddd.",
   "..dsshhhhhhhhd..",
   "..dsdshhhhhhhd..",
   "..dsdshhhhhhhd..",
   "..dssshhhhhhd...",
   "...dsshhhhhd....",
   "....dddddddd...."])
HEADS["hood"] = dict(
F=["....dddddddd....",
   "...dkkkkkkkkd...",
   "..dkkkkkkkkkkd..",
   "..dkkddddddkkd..",
   "..dkdssssssdkd..",
   "..dkdsdssdsdkd..",
   "..dkdsdssdsdkd..",
   "..dkdssssssdkd..",
   "..dkkdssssdkkd..",
   "...dkkddddkkd..."],
B=["....dddddddd....",
   "...dkkkkkkkkd...",
   "..dkkkkkkkkkkd..",
   "..dkkkkkkkkkkd..",
   "..dkkkkkkkkkkd..",
   "..dkkkkkkkkkkd..",
   "..dkkkkkkkkkkd..",
   "..dkkkkkkkkkkd..",
   "..dkkkkkkkkkkd..",
   "...dkkkkkkkkd..."],
L=["....ddddddd.....",
   "...dkkkkkkkkd...",
   "..dkkkkkkkkkkd..",
   "..dkdddkkkkkkd..",
   "..dkdssdkkkkkd..",
   "..dkdsdskkkkkd..",
   "..dkdsdskkkkkd..",
   "..dkdsssdkkkkd..",
   "..dkkdddkkkkkd..",
   "...dkkkkkkkkd..."])


def _top(base, tops, sides="short"):
    """A head made of the first rows given in tops (same for every view unless a dict per view) on the lower rows of the base head."""
    out = {}
    for v in "FBL":
        t = tops[v] if isinstance(tops, dict) else tops
        out[v] = list(t) + HEADS[base][v][len(t):]
    return out

_MITRE = [".....dkkkkd.....", "....dkkwwkkd....", "...dkkkwwkkkd...", "..dddddddddddd.."]
_TOPHAT = ["....dddddddd....", "....dkkkkkkd....", "....dkkkkkkd....", ".dddddddddddddd."]
_SUNHAT = [".....dddddd.....", "...ddkkkkkkdd...", ".dddkkkkkkkkddd.", ".dddddddddddddd."]
_HELMET = ["....dddddddd....", "...dkkkkkkkkd...", "..dkkwkkkkkkkd..", "..dddddddddddd.."]
_BAND = ["....dddddddd....", "...dhhhhhhhhd...", "..dhhhhhhhhhhd..", "..dkkkkkkkkkkd.."]
_VISOR = ["....dddddddd....", "...dhhhhhhhhd...", "..dhhhhhhhhhhd..", ".dkkkkkkkkkkkkd."]
_AFRO = ["...dddddddddd...", "..dhhhhhhhhhhhd.", ".dhhhhhhhhhhhhd.", ".dhhhhhhhhhhhhd.", ".dhhhsssssshhhd.", ".dhhsdssssdshhd."]
_MOHAWK = ["......dhhd......", ".....dhhhhd.....", ".....dhhhhd.....", ".....dhhhhd....."]
_BUN = ["....ddhhhhdd...."]
HEADS["mitre"] = _top("bald", _MITRE)
HEADS["tophat"] = _top("short", _TOPHAT)
HEADS["sunhat"] = _top("short", _SUNHAT)
HEADS["helmet"] = _top("short", _HELMET)
HEADS["bandana"] = _top("short", _BAND)
HEADS["visor"] = _top("short", _VISOR)
HEADS["afro"] = {"F": _AFRO + HEADS["short"]["F"][6:], "B": _AFRO[:4] + ["..dhhhhhhhhhhd.."] * 2 + HEADS["short"]["B"][6:], "L": _AFRO[:4] + ["..dsshhhhhhhhhd.", "..dsdshhhhhhhd.."][:2] + HEADS["short"]["L"][6:]}
HEADS["mohawk"] = {v: _MOHAWK + HEADS["bald"][v][4:] for v in "FBL"}
HEADS["bun"] = _top("short", _BUN)
HEADS["bunlong"] = _top("long", _BUN)
HEADS["tophatbald"] = _top("bald", _TOPHAT)

# ---------------------------------------------------------------- bodies, 6 rows each (rows 10..15)
BODIES["suit"] = dict(
F=["....dccccccd....",
   "...dcccccccccd..",
   "..dcdccccccdcd..",
   "..dsdccccccdsd..",
   "....dppddppd....",
   "....ddd..ddd...."],
B=["....dccccccd....",
   "...dcccccccccd..",
   "..dcdccccccdcd..",
   "..dsdccccccdsd..",
   "....dppddppd....",
   "....ddd..ddd...."],
L=["....dccccccd....",
   "...dccccccccd...",
   "...dccdcccccd...",
   "...dcsdcccccd...",
   "....dppddppd....",
   "....ddd..ddd...."])
BODIES["robe"] = dict(
F=["....dccccccd....",
   "...dcccccccccd..",
   "..dcdccccccdcd..",
   "..dsdccccccdsd..",
   "...dcccccccccd..",
   "...dddddddddd..."],
B=["....dccccccd....",
   "...dcccccccccd..",
   "..dcdccccccdcd..",
   "..dsdccccccdsd..",
   "...dcccccccccd..",
   "...dddddddddd..."],
L=["....dccccccd....",
   "...dccccccccd...",
   "...dccdcccccd...",
   "...dcsdcccccd...",
   "...dccccccccd...",
   "...dddddddddd..."])
for _b in (BODIES, HEADS):
    for _k, _v in _b.items():
        for _view, _rows in _v.items():
            _chk(_rows, 10 if _b is HEADS else 6)
            assert len(_rows) == (10 if _b is HEADS else 6)

COL = {"s": 1, "w": 1, "d": 3}

BODIES["coat"] = {v: r[:4] + ["....dccddccd....", "....ddd..ddd...."] for v, r in BODIES["suit"].items()}
BODIES["bare"] = {v: [x.replace("c", "s") for x in r] for v, r in BODIES["suit"].items()}
BODIES["dress"] = {v: [x.replace("c", "c") for x in r[:4]] + ["...dcccccccccd..", "...dddddddddd..."] for v, r in BODIES["robe"].items()}

def build(head, body, hairc=3, clothc=2, pantsc=3, view="F", edits=(), hatc=None):
    """-> 16 rows of digits.  hairc, clothc, pantsc are colour indices 1..3."""
    rows = HEADS[head][view] + BODIES[body][view]
    out = []
    for r in rows:
        line = ""
        for ch in r:
            if ch == ".":
                line += "."
            elif ch == "h":
                line += str(hairc)
            elif ch == "c":
                line += str(clothc)
            elif ch == "k":
                line += str(clothc if hatc is None else hatc)
            elif ch == "p":
                line += str(pantsc)
            else:
                line += str(COL[ch])
        out.append(list(line))
    for (x, y, v) in edits:
        out[y][x] = str(v) if v != "." else "."
    return ["".join(r) for r in out]
