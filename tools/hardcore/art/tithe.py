"""TITHE CITY outdoor tileset: pale overcast paving, dark tree walls, whole buildings with coloured roofs and lit gothic windows.

Index 0 is the pale ground colour in every slot, so walls and roofs are filled with 1 and 2 and stand out against the street.
Roles (see kits.tithe): floor, plaza, facade (floor to the south of the wall), roof (floor to the north), side_e (floor to the
east), side_w (floor to the west), mass (deep inside), center/mart/house blocks, rift (cathedral portal), border.
The blocks at the end (b_*, forest_*, curb_*, statue, graves, lamp, signpost) are for hand laid towns (areas/handmade.py)."""
from tilebuild import Tileset, Canvas, GRAY, RED, GREEN, WATER, YELLOW, BROWN, ROOF
import scenery
from common import add_box_kit, add_door_kit


def tile(cv, cx, cy, slot, rows):
    """One 8x8 tile from eight strings of colour indices."""
    cv.cell(cx, cy, slot)
    for y, r in enumerate(rows):
        for x, ch in enumerate(r):
            cv.set(cx * 8 + x, cy * 8 + y, int(ch))


def big(cv, cx, cy, slot, rows):
    """A picture of any size in whole tiles, placed at tile (cx, cy)."""
    cv.cell(cx, cy, slot, len(rows[0]) // 8, len(rows) // 8)
    for y, r in enumerate(rows):
        for x, ch in enumerate(r):
            cv.set(cx * 8 + x, cy * 8 + y, int(ch))


# ------------------------------------------------------------------------------------------------------------- ground
G1 = ["00000000", "00000000", "00110000", "00000000", "00000000", "00000000", "00000000", "00000000"]
G2 = ["00000000", "00000000", "00000000", "00000000", "00000000", "00000000", "00000100", "00000000"]
CRACK = ["00000000", "00000100", "00001000", "00011000", "00100000", "00100000", "01000000", "00000000"]
FLAG = ["00000001", "00000001", "00000001", "11111111", "00010000", "00010000", "00010000", "11111111"]


def ground(crack=False):
    cv = Canvas()
    for cy in range(4):
        for cx in range(4):
            tile(cv, cx, cy, GRAY, G1 if (cx + cy) % 2 == 0 else G2)
    if crack:
        tile(cv, 1, 2, GRAY, CRACK)
    return cv


def paving():
    cv = Canvas()
    for cy in range(4):
        for cx in range(4):
            tile(cv, cx, cy, GRAY, FLAG)
    return cv


def _curb(side):
    """The paving tile with a raised stone edge on one side."""
    px = [list(r) for r in FLAG]
    first = side in "wn"
    band = "30021" if first else "12003"
    for i in range(8):
        for k, v in enumerate(band):
            if i == 7 and v == "0":
                v = "2"  # the joint between two curb stones
            d = k if first else 3 + k
            if side in "we":
                px[i][d] = v
            else:
                px[d][i] = v
    return ["".join(r) for r in px]


def curb(side):
    cv = paving()
    for k in range(4):
        cx, cy = {"w": (0, k), "e": (3, k), "n": (k, 0), "s": (k, 3)}[side]
        tile(cv, cx, cy, GRAY, _curb(side))
    return cv


# -------------------------------------------------------------------------------------------------------------- trees
TREE = ["2222222332222222",
        "2222223113222222",
        "2222231111322222",
        "2222311111232222",
        "2223331111333222",
        "2222311111232222",
        "2223111112223222",
        "2231111112222322",
        "2333311111233332",
        "2223111112223222",
        "2231111112222322",
        "2311111112222232",
        "3111111122222223",
        "2333333333333332",
        "2222222332222222",
        "2222233333322222"]


def forest(where="all"):
    """Small round trees packed into a wall. where: all, w, e, n, s = the half of the block that has trees."""
    cv = ground()
    for cx, cy in ((0, 0), (2, 0), (0, 2), (2, 2)):
        if {"all": True, "w": cx == 0, "e": cx == 2, "n": cy == 0, "s": cy == 2}[where]:
            big(cv, cx, cy, GREEN, TREE)
    return cv


def half_coll(where):
    q = {"all": (1, 1, 1, 1), "w": (1, 0, 1, 0), "e": (0, 1, 0, 1), "n": (1, 1, 0, 0), "s": (0, 0, 1, 1)}[where]
    return tuple("WALL" if v else "FLOOR" for v in q)


# ------------------------------------------------------------------------------------------------------------- roofs
RIDGE = ["00000000", "00000000", "33333333", "11111111", "00000000", "11111111", "22222222", "11111111"]
SHINGLE = ["21111112", "21111112", "12111121", "11222211", "11122111", "11122111", "11211211", "22111122"]  # fish scale slates
EAVE = ["21111112", "21111112", "12111121", "11222211", "00000000", "22222222", "33333333", "33333333"]
CHIMNEY = ["03333330", "03000030", "03333330", "03121230", "03212130", "03121230", "03212130", "03333330"]


def _edged(rows, side, top=0):
    """Cut a roof tile's left (w) or right (e) end: ground outside, an outline, a lit or shaded strip."""
    out = []
    for y, r in enumerate(rows):
        r = list(r)
        if y >= top:
            if side == "w":
                r[0], r[1], r[2] = "0", "3", "0"
            else:
                r[7], r[6], r[5] = "0", "3", "2"
        out.append("".join(r))
    return out


def roof(slot, ends="", chimney=False):
    """A pitched roof seen from the street; ends: which of 'w' and 'e' are gable ends."""
    cv = Canvas()
    for cy, rows in enumerate((RIDGE, SHINGLE, SHINGLE, EAVE)):
        for cx in range(4):
            r = rows
            if cx == 0 and "w" in ends:
                r = _edged(rows, "w", 2 if cy == 0 else 0)
            if cx == 3 and "e" in ends:
                r = _edged(rows, "e", 2 if cy == 0 else 0)
            tile(cv, cx, cy, slot, r)
    if chimney:
        tile(cv, 2, 1, BROWN, CHIMNEY)
    return cv


def flat_roof(ridge=False, side=None, chimney=False):
    """The roof of a wall mass (the same slates as a house), with a stone parapet on its east or west side."""
    cv = Canvas()
    for cy in range(4):
        for cx in range(4):
            tile(cv, cx, cy, ROOF, RIDGE if ridge and cy == 0 else SHINGLE)
    if side:
        cx = 3 if side == "e" else 0
        row, joint = ("22111103", "22222223") if side == "e" else ("30111122", "32222222")
        for cy in range(4):
            tile(cv, cx, cy, GRAY, [row, row, row, joint, row, row, row, joint])
    if chimney:
        tile(cv, 1, 1, BROWN, CHIMNEY)
    return cv


# ------------------------------------------------------------------------------------------------------------- walls
BRICK = ["11111112", "11111112", "11111112", "22222222", "11121111", "11121111", "11121111", "22222222"]
EAVE_SHADE = ["33333333", "33333333", "22222222", "22222222", "11121111", "11121111", "11121111", "22222222"]
PLINTH = ["11111112", "11111112", "11111112", "33333333", "00000000", "22222222", "22222222", "33333333"]


def _post(rows, side):
    out = []
    for r in rows:
        r = list(r)
        if side == "w":
            r[0], r[1] = "3", "0"
        else:
            r[7], r[6] = "3", "2"
        out.append("".join(r))
    return out


def wall(ends=""):
    """A bare stone front: eave shadow, brick, plinth. ends: 'w' and 'e' draw the corner of the building."""
    cv = Canvas()
    for cy, rows in enumerate((EAVE_SHADE, BRICK, BRICK, PLINTH)):
        for cx in range(4):
            r = rows
            if cx == 0 and "w" in ends:
                r = _post(rows, "w")
            if cx == 3 and "e" in ends:
                r = _post(rows, "e")
            tile(cv, cx, cy, GRAY, r)
    return cv


def _window():
    """A pointed window in a pale stone frame."""
    rows = []
    for y in range(16):
        r = ["0"] * 16
        if 1 <= y <= 13:
            inset = {1: 5, 2: 4, 3: 3}.get(y, 2)
            for x in range(inset, 16 - inset):
                v = "1" if y < 8 else "2"
                if x in (inset, 15 - inset) or y in (1, 13) or (x in (7, 8) and y > 3) or y == 7:
                    v = "3"
                r[x] = v
            if y in (4, 5):
                r[4] = "0"
        if y == 14:
            r = list("0333333333333330")
        rows.append("".join(r))
    return rows


WINDOW = _window()
SMALL = ["11111112", "13333332", "13003032", "13033032", "13333332", "13003032", "13333332", "22222222"]
BOARDS = ["0000000000000000", "0333333333333330", "0311111111111130", "0322222222222230", "0333333333333330",
          "0311111111111130", "0311111111111130", "0322222222222230", "0333333333333330", "0311111111111130",
          "0322222222222230", "0333333333333330", "0311111111111130", "0322222222222230", "0333333333333330",
          "0000000000000000"]
WOOD_DOOR = ["0000333333330000", "0033222222223300", "0322222222222230", "0321111311111230", "0321111311111230",
             "0321111311111230", "0321111311111230", "0321111311111230", "0321130311031230", "0321133311331230",
             "0321111311111230", "0321111311111230", "0321111311111230", "0321111311111230", "0322222222222230",
             "3333333333333333"]
GLASS_DOOR = ["3333333333333333", "3222222222222223", "3233333333333323", "3231101311101323", "3231011310111323",
              "3230111301111323", "3231111311111323", "3231111311111323", "3231131311311323", "3231131311311323",
              "3231111311101323", "3231111311011323", "3231111310111323", "3231111311111323", "3233333333333323",
              "3333333333333333"]


def win(cv, cx, cy, slot):
    big(cv, cx, cy, slot, WINDOW)


def sign_strip(slot, text):
    """A 32x8 shop sign: pale letters on a dark board."""
    s = Canvas(32, 8, slot)
    s.rect(0, 0, 32, 8, 2)
    s.box(0, 0, 32, 8, 3)
    s.text((32 - s.text_width(text)) // 2, 1, text, 0)
    return s


def put_tiles(cv, cx, cy, src, first, count):
    """Copy `count` 8x8 tiles of a one row strip into the block canvas."""
    for i in range(count):
        cv.cell(cx + i, cy, src.s[0][first + i])
        for y in range(8):
            for x in range(8):
                cv.set((cx + i) * 8 + x, cy * 8 + y, src.p[y * src.w + (first + i) * 8 + x])


def facade(windows):
    cv = wall()
    for bay, slot in enumerate(windows):
        if slot == BROWN:
            big(cv, bay * 2, 1, BROWN, BOARDS)
        elif slot is not None:
            win(cv, bay * 2, 1, slot)
    return cv


def panel(slot, text):
    """A front with a shop sign over two small windows."""
    cv = wall()
    put_tiles(cv, 0, 1, sign_strip(slot, text), 0, 4)
    tile(cv, 0, 2, GRAY, SMALL)
    tile(cv, 3, 2, GRAY, SMALL)
    return cv


def door_facade(slot):
    """A front with a door in the bottom left quadrant and a lit window to its right."""
    cv = wall()
    big(cv, 0, 2, slot, WOOD_DOOR if slot == BROWN else GLASS_DOOR)
    win(cv, 2, 1, YELLOW)
    return cv


def shop_front(slot, text):
    """The two front blocks of a building with a sign over the door. The door is the bottom left quadrant of the right block."""
    left, right = wall("w"), wall("e")
    win(left, 1, 1, YELLOW)
    strip = sign_strip(slot, text)
    put_tiles(left, 3, 1, strip, 0, 1)
    put_tiles(right, 0, 1, strip, 1, 3)
    big(right, 0, 2, slot, GLASS_DOOR)
    tile(right, 2, 2, GRAY, SMALL)
    return left, right


def home_front():
    left, right = wall("w"), wall("e")
    win(left, 1, 1, YELLOW)
    tile(right, 0, 1, GRAY, SMALL)
    tile(right, 2, 1, GRAY, SMALL)
    big(right, 0, 2, BROWN, WOOD_DOOR)
    return left, right


def portal():
    """The cathedral portal: a rose window beside a tall door."""
    cv = wall()
    big(cv, 0, 2, WATER, GLASS_DOOR)
    rose = Canvas(16, 16)
    rose.disc(8, 8, 7, 3)
    rose.disc(8, 8, 5, 1)
    for a, b in ((8, 2), (8, 14), (2, 8), (14, 8), (4, 4), (12, 4), (4, 12), (12, 12)):
        rose.line(8, 8, a, b, 2)
    rose.disc(8, 8, 1, 3)
    cv.cell(2, 1, WATER, 2, 2)
    cv.paste(rose, 16, 8)
    return cv


# ------------------------------------------------------------------------------------------------------------- things
def statue():
    """The landmark of the first square: THE COLLECTOR, two blocks tall. A faceless hood with gold eyes, a coin for a halo,
    one arm holding out the collection plate. Returns the top and bottom blocks."""
    s = Canvas(32, 64)
    s.disc(16, 8, 7, 3)                      # the coin behind his head
    s.disc(16, 8, 6, 1)
    s.ring(16, 8, 4, 2)
    s.cell(1, 0, YELLOW, 2, 2)
    s.disc(16, 12, 5, 3)                     # hood and the dark where a face should be
    s.rect(14, 11, 5, 4, 3)
    s.set(14, 12, 1)
    s.set(18, 12, 1)
    for y in range(16, 47):                  # the robe, wider toward the hem
        half = 6 + (y - 16) // 6
        s.hline(16 - half, y, 2 * half + 1, 2)
        s.hline(16 - half, y, 3, 1)
        s.set(16 - half, y, 3)
        s.set(16 + half, y, 3)
    s.hline(10, 16, 13, 3)
    for x, top in ((13, 26), (17, 22), (21, 28)):   # folds
        s.vline(x, top, 46 - top, 3)
        s.vline(x + 1, top + 2, 44 - top, 1)
    s.rect(3, 24, 10, 4, 2)                  # the arm, the hand and the plate
    s.box(3, 23, 11, 6, 3)
    s.hline(1, 29, 11, 3)
    s.hline(2, 30, 9, 1)
    s.hline(3, 31, 7, 3)
    s.cell(0, 2, YELLOW, 1, 1)               # coins heaped above the plate
    s.cell(0, 3, GRAY, 1, 1)
    for x, y in ((3, 21), (6, 19), (7, 21)):
        s.disc(x, y, 1, 1)
        s.set(x, y + 2, 2)
    s.rect(3, 47, 27, 3, 0)                  # the plinth
    s.box(3, 47, 27, 4, 3)
    s.rect(5, 50, 23, 11, 1)
    s.box(5, 50, 23, 11, 3)
    for y, x0, x1 in ((53, 9, 23), (56, 11, 21)):   # the inscription
        for x in range(x0, x1, 2):
            s.set(x, y, 3)
    s.rect(2, 60, 29, 4, 2)
    s.box(2, 60, 29, 4, 3)
    return _halves(s)


def _halves(s):
    out = []
    for half in (0, 1):
        cv = ground()
        for cy in range(4):
            for cx in range(4):
                px = [s.p[((half * 4 + cy) * 8 + y) * 32 + cx * 8 + x] for y in range(8) for x in range(8)]
                if any(px):  # otherwise open air: keep the ground tile
                    cv.cell(cx, cy, s.s[half * 4 + cy][cx])
                    for i, v in enumerate(px):
                        cv.set(cx * 8 + i % 8, cy * 8 + i // 8, v)
        out.append(cv)
    return out


BED = ["0000000000000000", "0333333333333330", "3212221222122213", "3201212201212213", "3212022212022213",
       "3222221222221223", "3121222121222123", "3012122012122013", "3121220121220223", "3222222222222223",
       "3333333333333333", "3000000300000013", "3111111311111113", "3333333333333333", "0000000000000000",
       "0000000000000000"]


def planter():
    """A stone flower bed across the top half of a block."""
    cv = ground()
    big(cv, 0, 0, GREEN, BED)
    big(cv, 2, 0, GREEN, BED)
    return cv


GRAVE = ["0000000000000000", "0000033333300000", "0000311111123000", "0003111111112300", "0003111331112300",
         "0003113333112300", "0003111331112300", "0003111331112300", "0003111111112300", "0003111111112300",
         "0003111111112300", "0033333333333300", "0322222222222230", "0333333333333330", "0000111111110000",
         "0000000000000000"]
LAMP = ["0000000000000000", "0000003333000000", "0000031111300000", "0000310110130000", "0000311111130000",
        "0000311111130000", "0000031111300000", "0000003333000000"]
POLE = ["0000000330000000", "0000000320000000", "0000000320000000", "0000000320000000", "0000000320000000",
        "0000003322000000", "0000032222200000", "0000333333330000"]
POST = ["0000000000000000", "3333333333333330", "3111111111111130", "3133133313313130", "3111111111111130",
        "3131333133133130", "3111111111111130", "3222222222222230", "3333333333333330", "0000003223000000",
        "0000003223000000", "0000003223000000", "0000003223000000", "0000033223300000", "0000111111110000",
        "0000000000000000"]


TUFT_A = ["11111111", "11131111", "13132131", "13232231", "11222211", "11111111", "11111111", "11111111"]
TUFT_B = ["11111111", "11111111", "11111111", "11111111", "11111311", "13131213", "13232223", "11222221"]


def tall_grass(can=False):
    cv = Canvas()
    for cy in range(4):
        for cx in range(4):
            tile(cv, cx, cy, GREEN, TUFT_A if (cx + cy) % 2 == 0 else TUFT_B)
    if can:  # a crushed can in the weeds
        tile(cv, 2, 2, RED, ["11111111", "13333111", "13223111", "13113111", "13223111", "13333111", "11111111", "11111111"])
    return cv


def graves():
    cv = ground()
    big(cv, 0, 0, GRAY, GRAVE)
    big(cv, 2, 0, GRAY, GRAVE)
    return cv


MOSSY = [r.translate(str.maketrans("01", "10")) for r in GRAVE]


def grave_in_grass(grass_cv, cx, cy):
    """Tall grass with one headstone in the quadrant at tile (cx, cy)."""
    cv = Canvas()
    for yy in range(4):
        for xx in range(4):
            scenery.ground(cv, xx, yy, grass_cv)
    big(cv, cx, cy, GREEN, MOSSY)
    return cv


def lamp(cx):
    cv = paving()
    big(cv, cx, 0, YELLOW, LAMP)
    big(cv, cx, 1, GRAY, POLE)
    return cv


def signpost():
    cv = ground()
    big(cv, 0, 0, BROWN, POST)
    return cv


# which block roles the autotiler may use where (see areas/layout.py autotile)
AUTO = {"facade_e": [("facade_e", 1)], "facade_w": [("facade_w", 1)], "facade_ew": [("facade_ew", 1)], "corner_ne": [("corner_ne", 1)],
        "corner_nw": [("corner_nw", 1)], "roof_ew": [("roof_ew", 1)], "roof_new": [("roof_new", 1)],
        "facade": [("facade", 1)], "side_e": [("side_e", 1), ("side_e_win", 2)], "side_w": [("side_w", 1), ("side_w_win", 2)],
        "roof": [("roof", 1)], "mass": [("mass", 6), ("mass_rare", 1)]}
# facade order in build(): two blue, two lit, one of each, one window, red, LOANS, PAY., boards
FACADE_WEIGHTS = [3, 3, 3, 1, 1, 1, 1, 1]


def build():
    t = Tileset("Tithe", "TILESET_TITHE", "tithe")
    ids = {}
    # block 0 MUST be the border: LoadMetatiles draws block id 0 as wMapBorderBlock, so a real block can never have id 0
    ids["border"] = t.add(forest(), "WALL", "border")
    # floors
    for _ in range(3):
        t.add(ground(), "FLOOR", "floor")
    t.add(ground(True), "FLOOR", "floor_rare")
    for _ in range(2):
        t.add(ground(), "FLOOR", "floor_rare")
    for _ in range(2):
        t.add(paving(), "FLOOR", "plaza")
    # facades facing south
    t.add(facade([WATER, WATER]), "WALL", "facade")
    t.add(facade([YELLOW, YELLOW]), "WALL", "facade")
    t.add(facade([YELLOW, WATER]), "WALL", "facade")
    t.add(facade([None, YELLOW]), "WALL", "facade")
    t.add(facade([RED, RED]), "WALL", "facade")
    t.add(panel(RED, "LOANS"), "WALL", "facade")
    t.add(panel(YELLOW, "PAY."), "WALL", "facade")
    t.add(facade([BROWN, BROWN]), "WALL", "facade")
    # roofs
    t.add(flat_roof(ridge=True), "WALL", "roof")
    t.add(flat_roof(side="e"), "WALL", "side_e")
    t.add(flat_roof(side="w"), "WALL", "side_w")
    for side in ("e", "e"):
        t.add(flat_roof(side=side), "WALL", "side_e_win")
    for side in ("w", "w"):
        t.add(flat_roof(side=side), "WALL", "side_w_win")
    t.add(flat_roof(), "WALL", "mass")
    t.add(flat_roof(chimney=True), "WALL", "mass_rare")
    for _ in range(4):
        t.add(flat_roof(), "WALL", "mass_rare")
    # the Pokecenter and Mart (2x2 blocks: roof, roof / door, sign), houses, the portal
    ids["cr_l"] = t.add(roof(RED, "w"), "WALL", "center_roof")
    ids["cr_r"] = t.add(roof(RED, "e"), "WALL", "center_roof")
    ids["c_door"] = t.add(door_facade(RED), ("WALL", "WALL", "DOOR", "WALL"), "center_door")
    ids["c_sign"] = t.add(panel(RED, "POKE"), "WALL", "center_sign")
    ids["m_door"] = t.add(door_facade(WATER), ("WALL", "WALL", "DOOR", "WALL"), "mart_door")
    ids["m_sign"] = t.add(panel(WATER, "MART"), "WALL", "mart_sign")
    ids["hr_l"] = t.add(roof(ROOF, "w"), "WALL", "house_roof")
    ids["hr_r"] = t.add(roof(ROOF, "e", chimney=True), "WALL", "house_roof")
    ids["h_door"] = t.add(door_facade(BROWN), ("WALL", "WALL", "DOOR", "WALL"), "house_door")
    ids["h_side"] = t.add(facade([YELLOW, None]), "WALL", "house_side")
    ids["rift"] = t.add(portal(), ("WALL", "WALL", "DOOR", "WALL"), "rift")
    grass_cvs = [tall_grass(), tall_grass(True)]  # wild encounters
    for cv in grass_cvs:
        t.add(cv, "TALL_GRASS", "grass")
    scenery.add(t, ground())  # ponds, fences, ledge, tree, flower beds (after the grass: no earlier block id moves)
    t.ids = ids
    add_box_kit(t)
    add_door_kit(t)
    # ------------------------------------------------------------------------------ pieces of the hand laid towns
    door = ("WALL", "WALL", "DOOR", "WALL")
    for key, slot in (("b_center_roof", RED), ("b_mart_roof", WATER), ("b_home_roof", ROOF)):
        t.ids[key + "_l"] = t.add(roof(slot, "w"), "WALL", key + "_l")
        t.ids[key + "_r"] = t.add(roof(slot, "e", chimney=slot == ROOF), "WALL", key + "_r")
    t.ids["b_home_roof_n"] = t.add(roof(ROOF, "e"), "WALL", "b_home_roof_n")  # the right half without a chimney
    for key, (left, right) in (("b_center", shop_front(RED, "POKE")), ("b_mart", shop_front(WATER, "MART")),
                               ("b_home", home_front())):
        t.ids[key + "_l"] = t.add(left, "WALL", key + "_l")
        t.ids[key + "_r"] = t.add(right, door, key + "_r")
    for where in "wens":
        t.ids["forest_" + where] = t.add(forest(where), half_coll(where), "forest_" + where)
    for side in "wens":
        t.ids["curb_" + side] = t.add(curb(side), "FLOOR", "curb_" + side)
    t.ids["paving"] = t.add(paving(), "FLOOR", "paving")
    top, bottom = statue()
    t.ids["statue_top"] = t.add(top, "WALL", "statue_top")
    t.ids["statue"] = t.add(bottom, "WALL", "statue")
    t.ids["planter"] = t.add(planter(), ("WALL", "WALL", "FLOOR", "FLOOR"), "planter")
    t.ids["graves"] = t.add(graves(), ("WALL", "WALL", "FLOOR", "FLOOR"), "graves")
    t.ids["grave_nw"] = t.add(grave_in_grass(grass_cvs[0], 0, 0), ("WALL", "TALL_GRASS", "TALL_GRASS", "TALL_GRASS"), "grave_nw")
    t.ids["grave_se"] = t.add(grave_in_grass(grass_cvs[0], 2, 2), ("TALL_GRASS", "TALL_GRASS", "TALL_GRASS", "WALL"), "grave_se")
    t.ids["lamp_w"] = t.add(lamp(0), ("WALL", "FLOOR", "FLOOR", "FLOOR"), "lamp_w")
    t.ids["lamp_e"] = t.add(lamp(2), ("FLOOR", "WALL", "FLOOR", "FLOOR"), "lamp_e")
    t.ids["signpost"] = t.add(signpost(), ("WALL", "FLOOR", "FLOOR", "FLOOR"), "signpost")
    return t


if __name__ == "__main__":
    t = build().pack()
    print("tiles", t.used, "blocks", len(t.blocks))
