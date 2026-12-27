"""ROOM tileset: whole interiors drawn as one picture and cut into blocks.

The habits are taken from the study of the reference games (docs/INTERIOR_AND_SPRITE_RULES.md), the drawing is original:
a tall back wall that carries the story, thin side walls, furniture of one kind in straight rows, one purpose per room, light and shadow
on the floor.  Uses the area's outdoor palette set (engine/hardcore/area_pals.asm gives it to every tileset from TILESET_TITHE on)."""
from tilebuild import Tileset, Canvas, GRAY, RED, GREEN, WATER, YELLOW, BROWN, ROOF

# colours inside a slot: 0 pale, 1 the accent, 2 the deeper accent, 3 near black
W, H = 160, 160


def _slot(cv, x, y, w, h, s):
    """Slot for whole cells; x y w h in pixels, all multiples of 8."""
    assert x % 8 == y % 8 == w % 8 == h % 8 == 0, (x, y, w, h)
    cv.cell(x // 8, y // 8, s, w // 8, h // 8)


def _floor(cv):
    _slot(cv, 16, 48, 128, 112, BROWN)
    for y in range(48, H):
        for x in range(16, 144):
            c = 1
            if y % 8 == 7:
                c = 2                                  # the joint between two boards
            elif (x + 16 * ((y // 8) % 2)) % 32 == 0:
                c = 2                                  # board ends, staggered
            cv.set(x, y, c)


def _light(cv):
    """Daylight from the window: a slanted patch on the boards, dithered so the joints still show."""
    for y in range(52, 108):
        x0 = 22 + (y - 52) // 2
        for x in range(x0, x0 + 30):
            if 16 <= x < 144 and cv.get(x, y) == 1 and y % 2 == 0 and (x + y // 2) % 3 == 0:
                cv.set(x, y, 0)


def _walls(cv):
    # back wall: a dark cornice, plain plaster, a panelled dado, and the shadow it throws on the floor
    _slot(cv, 0, 0, 160, 48, GRAY)
    cv.rect(0, 0, 160, 5, 3)
    cv.rect(16, 5, 128, 2, 2)
    cv.rect(16, 7, 128, 33, 1)
    cv.rect(16, 36, 128, 12, 2)
    for x in range(16, 144, 16):
        cv.box(x + 2, 39, 12, 6, 3)
    cv.hline(16, 36, 128, 3)
    cv.rect(16, 46, 128, 2, 3)
    # side walls: black outside, a narrow face inside
    for x0, face, edge in ((0, 8, 15), (144, 144, 144)):
        _slot(cv, x0, 0, 16, 160, GRAY)
        cv.rect(x0, 0, 16, 160, 3)
        cv.rect(face, 8, 8, 152, 2)
        cv.vline(edge, 8, 152, 3)
        for y in range(15, 160, 16):
            cv.hline(face, y, 8, 3)
    for y in range(48, H):                              # shade along both walls
        cv.set(16, y, 2)
        cv.set(17, y, 2 if y % 2 else cv.get(17, y))
        cv.set(143, y, 2)
    cv.hline(16, 48, 128, 3)
    for x in range(16, 144):
        cv.set(x, 49, 2)
        if x % 2:
            cv.set(x, 50, 2)


def _window(cv):
    """Two cells of barred window over a strip of city."""
    _slot(cv, 16, 8, 32, 24, WATER)
    cv.rect(16, 8, 32, 24, 3)
    cv.rect(20, 11, 24, 19, 1)
    for i, x in enumerate(range(20, 44, 4)):            # rooftops against the sky
        h = (7, 5, 9, 4, 8, 6)[i]
        cv.rect(x, 30 - h, 4, h, 2)
        cv.set(x + 1, 30 - h + 2, 0)
    for x in (26, 31, 37):
        cv.vline(x, 11, 19, 3)
    cv.hline(20, 19, 24, 3)
    cv.line(22, 17, 25, 13, 0)
    _slot(cv, 16, 32, 32, 8, GRAY)                      # the sill
    cv.rect(16, 32, 32, 3, 3)
    cv.hline(18, 33, 28, 0)


def _board(cv):
    """The case board: faces, cards and red string.  Four cells wide, the first thing seen on the way in."""
    _slot(cv, 48, 8, 64, 32, RED)
    cv.rect(48, 8, 64, 32, 3)
    cv.rect(51, 11, 58, 26, 0)

    def photo(x, y, known=True):
        cv.box(x, y, 9, 10, 3)
        if known:
            cv.rect(x + 3, y + 2, 3, 3, 3)
            cv.rect(x + 2, y + 6, 5, 3, 3)
        else:
            cv.rect(x + 1, y + 1, 7, 8, 0)
            cv.text(x + 3, y + 3, "?", 2)
        cv.set(x + 4, y, 1)
    photo(53, 13)
    photo(69, 24)
    photo(98, 13)
    photo(86, 25)
    photo(78, 12, known=False)                          # the empty square
    for a, b in (((57, 13), (82, 12)), ((82, 12), (102, 13)), ((73, 24), (82, 21)), ((90, 25), (83, 21)), ((57, 22), (70, 27))):
        cv.line(a[0], a[1], b[0], b[1], 1)
    cv.box(76, 10, 13, 14, 1)                           # circled
    for x, y, w in ((53, 27, 11), (96, 28, 10), (64, 14, 9)):
        cv.hline(x, y, w, 2)
        cv.hline(x, y + 3, w - 3, 2)
        cv.hline(x, y + 6, w - 1, 2)


def _clock_and_cabinet(cv):
    _slot(cv, 112, 8, 16, 16, GRAY)
    for y, half in enumerate((3, 5, 6, 6, 6, 6, 6, 6, 5, 3)):
        cv.hline(120 - half, 11 + y, half * 2, 0)
        cv.set(120 - half - 1, 11 + y, 3)
        cv.set(120 + half, 11 + y, 3)
    cv.hline(117, 10, 6, 3)
    cv.hline(117, 21, 6, 3)
    cv.vline(120, 12, 5, 3)
    cv.hline(120, 16, 4, 3)
    _slot(cv, 112, 24, 16, 24, GRAY)
    cv.rect(113, 25, 14, 23, 3)
    for y in (27, 34, 41):
        cv.rect(114, y, 12, 6, 2)
        cv.hline(114, y, 12, 1)
        cv.hline(118, y + 2, 4, 0)
    cv.rect(115, 23, 9, 3, 0)                           # a folder that will not go back in
    cv.hline(115, 25, 9, 3)


def _lockers(cv):
    _slot(cv, 128, 8, 16, 40, GRAY)
    for x in (128, 136):
        cv.rect(x, 8, 8, 40, 3)
        cv.rect(x + 1, 9, 6, 37, 1)
        cv.vline(x + 1, 9, 37, 0)
        for y in (12, 14, 16):
            cv.hline(x + 3, y, 3, 3)
        cv.rect(x + 5, 27, 1, 4, 3)
    cv.line(137, 30, 141, 40, 3)                        # one door is dented


def _desk(cv):
    """The chief's desk, two cells wide on the row he sits in."""
    _slot(cv, 16, 64, 32, 16, BROWN)
    cv.rect(17, 66, 30, 12, 3)
    cv.rect(18, 67, 28, 3, 2)
    cv.hline(18, 67, 28, 1)
    cv.rect(18, 71, 28, 6, 2)
    cv.box(30, 71, 15, 6, 3)
    cv.hline(36, 73, 3, 0)
    cv.rect(31, 65, 9, 5, 0)                            # papers
    cv.hline(33, 67, 5, 2)
    cv.hline(33, 69, 4, 2)
    _slot(cv, 16, 64, 8, 8, YELLOW)                     # the lamp
    for y in range(64, 72):                             # orange stands in for the boards inside the lamp's cell
        for x in range(16, 24):
            cv.set(x, y, 3 if x == 16 or y >= 66 else 2)
    cv.rect(17, 65, 6, 3, 3)
    cv.rect(18, 66, 4, 2, 1)
    cv.hline(18, 68, 4, 0)


def _shelf(cv, x, y, seed):
    """One cell of evidence shelving: a top you can see, two rows of boxes with red tags."""
    _slot(cv, x, y, 16, 16, RED)
    cv.rect(x, y, 16, 16, 3)
    cv.rect(x + 1, y + 1, 14, 2, 2)                     # the top, seen from above
    for row, by in enumerate((y + 4, y + 10)):
        kind = (seed + row) % 3
        boxes = (((1, 6), (8, 7)), ((1, 8), (10, 5)), ((2, 5), (8, 6)))[kind]
        for i, (dx, w) in enumerate(boxes):
            cv.rect(x + dx, by, w, 5, 0)
            cv.hline(x + dx, by + 4, w, 2)
            tag = (seed + row + i) % 3
            if tag == 0:
                cv.rect(x + dx + 1, by + 2, 3, 2, 1)
            elif tag == 1:
                cv.hline(x + dx + 1, by + 2, w - 2, 3)
            else:
                cv.rect(x + dx + w - 3, by + 1, 2, 3, 1)
        cv.hline(x + 1, by + 5, 14, 3)
    cv.vline(x, y, 16, 3)
    cv.vline(x + 15, y, 16, 3)


def _shadow(cv, x, y, w):
    """Cast on the floor under a piece of furniture (the cell below stays walkable)."""
    for xx in range(x, x + w):
        cv.set(xx, y, 3)
        cv.set(xx, y + 1, 2)
        if xx % 2:
            cv.set(xx, y + 2, 2)


def _front_wall(cv):
    """A low wall across the near edge with the doorway in the middle."""
    for x0, w in ((16, 48), (96, 48)):
        _slot(cv, x0, 144, w, 16, GRAY)
        cv.rect(x0, 144, w, 16, 3)
        cv.rect(x0, 146, w, 6, 2)
        cv.hline(x0, 146, w, 1)
        for x in range(x0 + 7, x0 + w, 16):
            cv.vline(x, 147, 5, 3)
    _slot(cv, 64, 144, 32, 16, RED)                     # the mat
    cv.rect(66, 147, 28, 13, 3)
    cv.rect(68, 149, 24, 11, 2)
    for x in range(69, 91, 3):
        cv.vline(x, 151, 7, 1)


def evidence():
    """-> (canvas, the 10x10 walk map).  '#' blocked, '.' free."""
    cv = Canvas(W, H)
    _floor(cv)
    _walls(cv)
    _light(cv)
    _window(cv)
    _board(cv)
    _clock_and_cabinet(cv)
    _lockers(cv)
    _desk(cv)
    n = 0
    for y in (80, 112):
        for x0 in (16, 96):
            for i in range(3):
                _shelf(cv, x0 + 16 * i, y, n)
                n += 1
            _shadow(cv, x0, y + 16, 48)
    _front_wall(cv)
    walk = ["##########",
            "##########",
            "##########",
            "#........#",
            "###......#",
            "####..####",
            "#........#",
            "####..####",
            "#........#",
            "####..####"]
    return cv, walk


ROOMS = {"evidence": evidence}


def cut(cv, bx, by):
    """The 32x32 block at block position (bx, by) of a room picture."""
    b = Canvas()
    for y in range(32):
        for x in range(32):
            b.set(x, y, cv.get(bx * 32 + x, by * 32 + y))
    for cy in range(4):
        for cx in range(4):
            b.s[cy][cx] = cv.s[by * 4 + cy][bx * 4 + cx]
    return b


def build():
    t = Tileset("Room", "TILESET_ROOM", "room")
    border = Canvas()
    border.rect(0, 0, 32, 32, 3)
    t.add(border, "WALL", "border")                     # block 0 must be the border
    t.ids = {}
    for name, make in ROOMS.items():
        cv, walk = make()
        ids = []
        for by in range(cv.h // 32):
            for bx in range(cv.w // 32):
                coll = tuple("WALL" if walk[by * 2 + qy][bx * 2 + qx] == "#" else "FLOOR" for qy in (0, 1) for qx in (0, 1))
                if (bx, by) == (2, 4):                  # the doorway: the mat's two cells are the way out
                    coll = ("FLOOR", "FLOOR", "WARP_CARPET_DOWN", "WARP_CARPET_DOWN")
                ids.append(t.add(cut(cv, bx, by), coll, "room"))
        t.ids[name] = ids
    return t
