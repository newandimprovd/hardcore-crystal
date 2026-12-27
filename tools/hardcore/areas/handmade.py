"""Towns laid out by hand, block by block, instead of by the random town builder (town.py).

A layout is a picture of the map in two-letter blocks (see KEY) plus the places that matter: where people stand and what can be read.
The contract with the rest of the generator is the one of town.build_plaza: returns (map, doors) and sets the same fields on the map.

Rules for a layout
  * every block has a job: it is a way, a building, the wall around the town, the landmark, or a place with something to do
  * the edge is trees, a building has a paved way to its door, and nothing is scattered for decoration alone"""
from .layout import Slot
from .model import MapDef
from .people import sign
from .waystations import way_mark

# token -> block id of the tileset: ("id", name in art/<area>.py ids), ("scn", scenery name) or ("grass", index)
KEY = {
    "TT": ("id", "border"), "Tw": ("id", "forest_w"), "Te": ("id", "forest_e"),
    "..": ("floor", 0), "==": ("id", "paving"), "[=": ("id", "curb_w"), "=]": ("id", "curb_e"),
    "^^": ("id", "curb_n"), "__": ("id", "curb_s"),
    "Cr": ("id", "b_center_roof_l"), "cR": ("id", "b_center_roof_r"), "Cf": ("id", "b_center_l"), "cF": ("id", "b_center_r"),
    "Mr": ("id", "b_mart_roof_l"), "mR": ("id", "b_mart_roof_r"), "Mf": ("id", "b_mart_l"), "mF": ("id", "b_mart_r"),
    "Hr": ("id", "b_home_roof_l"), "hR": ("id", "b_home_roof_r"), "Hf": ("id", "b_home_l"), "hF": ("id", "b_home_r"), "hN": ("id", "b_home_roof_n"),
    "ST": ("id", "statue"), "St": ("id", "statue_top"), "PL": ("id", "planter"), "Le": ("id", "lamp_e"), "Lw": ("id", "lamp_w"), "SP": ("id", "signpost"),
    "GV": ("id", "graves"), "G1": ("id", "grave_nw"), "G2": ("id", "grave_se"), "gg": ("grass", 0),
    "fh": ("scn", "fence_h"), "fl": ("scn", "fence_vl"), "**": ("flowers", 0), "MT": ("scn", "mat"),
    # terraced houses without a door: window fronts and shop fronts
    "U0": ("upper", 0), "U1": ("upper", 1), "U2": ("upper", 2), "S0": ("sign", 0), "S1": ("sign", 1), "S2": ("sign", 2),
}

TOWNS = {
    # TITHE CITY, the first square. Up the tree avenue from the gate, and the town opens: the Collector on his plinth in the
    # middle, the Pokecenter on his left, the Mart on his right, the churchyard and its grass to the south west.
    "TithePlaza1": dict(
        rows=[
            "TT TT TT TT TT TT [= == =] TT TT TT TT TT TT TT",
            "TT TT TT TT TT TT [= == =] TT TT TT TT TT TT TT",
            "TT TT TT Tw .. Le [= == =] Lw .. Te TT TT TT TT",
            "TT TT Tw Cr cR .. [= == =] .. .. Mr mR Te TT TT",
            "TT TT Tw Cf cF PL [= == =] .. PL Mf mF Te TT TT",
            "TT TT Tw .. == .. [= == =] .. .. .. == Te TT TT",
            "TT TT Tw ^^ == ^^ == St == ^^ ^^ ^^ == Te TT TT",
            "TT TT Tw [= == == == ST == == == == =] Te TT TT",
            "TT GV GV __ __ __ == == == __ __ __ __ Te TT TT",
            "TT gg gg G1 gg fl [= == =] .. Hr hR PL Te TT TT",
            "TT gg G2 gg gg fl [= == =] .. U1 U2 .. Te TT TT",
            "TT GV gg gg G1 fl [= == =] SP .. .. .. Te TT TT",
            "TT TT TT TT TT TT [= == =] TT TT TT TT TT TT TT",
            "TT TT TT TT TT TT [= == =] TT TT TT TT TT TT TT",
            "TT TT TT TT TT TT TT MT TT TT TT TT TT TT TT TT",
        ],
        street=(6, 6, 7),       # bottom stem column, top stem column, row of the square
        center=(3, 4), mart=(11, 4), gate=(7, 14),  # left blocks of the building fronts, the way in
        facades=[(10, 9, 2)],  # a house front with a window to read (fronts.py): left block, top row, height
        grass_cell=(6, 21, 3),
        # townsfolk, in this order: the two who argue under the statue, the gift giver, the neighbours, spares for named visitors
        people=[(14, 17), (15, 17), (10, 11), (21, 11), (7, 17), (21, 14), (9, 14), (19, 5), (24, 20), (11, 5),
                (19, 22), (23, 17), (19, 11), (5, 17)],
        signs=[
            ((15, 15), "Statue", "THE COLLECTOR. He counted every coin in this town. Then he counted yours."),
            ((6, 18), "Grave", "Here lies Gary. He still owes the Parish forty."),
            ((18, 22), "Post", "TITHE CITY. Give till it hurts. Then keep giving, you cheap bastard."),
        ],
    ),
}


ROADS = {
    # The road north out of the first square: a pine avenue, the old churchyard corner off to the west (the reward for looking),
    # the Pokecenter halfway, and the first rows of houses of the city at the top.
    "TitheStreet1": dict(
        rows=[
            "TT TT Hr hR Hr hN [= == =] Hr hN Hr hR TT TT TT",
            "TT TT U0 U1 U2 U0 [= == =] U1 U2 U0 U1 TT TT TT",
            "TT TT .. .. .. .. [= == =] .. .. .. .. TT TT TT",
            "TT TT Hr hN Hr hR [= == =] Hr hR Hr hN TT TT TT",
            "TT TT U1 S0 U0 S2 [= == =] U2 S1 U1 U0 TT TT TT",
            "TT TT .. .. .. Le [= == =] Lw .. .. .. TT TT TT",
            "TT TT Hr hN Hr hN [= == =] .. Cr cR .. .. TT TT",
            "TT TT S2 S2 S2 S2 [= == =] .. Cf cF PL .. TT TT",
            "TT TT .. .. SP .. [= == == == == == .. .. TT TT",
            "TT TT TT TT PL PL [= == =] .. .. .. .. .. TT TT",
            "TT GV GV .. GV TT [= == =] TT TT TT TT TT TT TT",
            "TT .. .. .. .. == == == =] TT TT TT TT TT TT TT",
            "TT GV .. .. GV TT [= == =] TT TT TT TT TT TT TT",
            "TT TT TT TT TT TT [= == =] TT TT TT TT TT TT TT",
            "TT TT TT TT TT Tw [= == =] Te TT TT TT TT TT TT",
            "TT TT TT TT TT Tw [= == =] Te TT TT TT TT TT TT",
            "TT TT TT TT TT Tw [= == =] Te TT TT TT TT TT TT",
            "TT TT TT TT TT Tw [= == =] Te TT TT TT TT TT TT",
            "TT TT TT TT TT Tw [= == =] Te TT TT TT TT TT TT",
            "TT TT TT TT TT Le [= == =] Lw TT TT TT TT TT TT",
            "TT TT TT TT TT Tw [= == =] Te TT TT TT TT TT TT",
            "TT TT TT TT TT TT [= == =] TT TT TT TT TT TT TT",
        ],
        column=6,
        center=(10, 7),                         # left block of the waystation's front
        nook=(1, 4, 10, 12),                    # blocks x0..x1, y0..y1: the item ball, the hidden item and the talker go here
        # trainers from the bottom up: (row in cells, side they stand on)
        trainers=[(39, "W"), (34, "E"), (27, "W"), (22, "E"), (17, "W"), (11, "E"), (5, "W")],
        signs=[((8, 16), "Post", "FORECLOSED by order of the Parish. Squatters will be prayed at."),
               ((3, 21), "StoneA", "TIMMY, of Cherrygrove. His mother is paying the Parish for this plot in instalments.\n\nTwo to go."),
               ((8, 21), "StoneB", "A blank stone. The mason won't carve a name until somebody pays him.")],
    ),
}


def block_id(kit, token):
    kind, key = KEY[token]
    if kind == "upper":
        return kit.extra["upper"][key]
    if kind == "sign":
        return kit.extra["gate_signs"][key]
    if kind == "id":
        return kit.extra["ids"][key]
    if kind == "scn":
        return kit.extra["scn"][key]
    if kind == "floor":
        return kit.floor[0]
    if kind == "grass":
        return kit.extra["grass"][key]
    return kit.extra["scn"]["flowers"][key]


def build(g, name, kit, *, landmark, music, pal="PALETTE_DAY", **_):
    d = TOWNS[name]
    rows = [r.split() for r in d["rows"]]
    W, H = len(rows[0]), len(rows)
    assert all(len(r) == W for r in rows), f"{name}: rows differ in width {[len(r) for r in rows]}"
    m = MapDef(g.key, name, W, H, kit.tileset, "TOWN", landmark, music, border=kit.extra["border"], pal=pal)
    m.bad, m.grand = False, None
    for y, row in enumerate(rows):
        for x, token in enumerate(row):
            m.set(x, y, block_id(kit, token))

    def door(left):  # the door of a building front is the bottom left cell of its right block
        x, y = left
        return m.warp(2 * (x + 1), 2 * y + 1)

    doors = {"houses": [], "extra": []}
    doors["south"] = m.warp(2 * d["gate"][0], 2 * d["gate"][1] + 1)
    doors["center"] = door(d["center"])
    m.spawn_cell = (doors["center"].x, doors["center"].y + 1)
    doors["mart"] = door(d["mart"])
    m.facades = list(d.get("facades", []))
    e, xo, jr = d["street"]
    m.a, m.a_out, m.cw, m.street = e, xo, 3, d["street"]
    m.grass = sum(t in ("gg", "G1", "G2") for row in rows for t in row)
    m.grass_cell = d["grass_cell"]
    m.fountains, m.districts = [], ["statue", "churchyard"]
    for (x, y), tag, text in d["signs"]:
        sign(m, x, y, f"{name}{tag}", text)

    def walkable(x, y):
        return kit.coll[m.get(x // 2, y // 2)][(x % 2) + 2 * (y % 2)] in ("FLOOR", "TALL_GRASS")

    bad = [c for c in d["people"] if not walkable(*c)]
    assert not bad, f"{name}: people stand on walls at {bad}"
    m.npc_cells = list(d["people"])
    g.add(m)
    return m, doors


def road(g, name, kit, *, trainers, landmark, music, w=None, pal="PALETTE_DAY"):
    """A hand laid road. Same contract as trail.trail: returns (map, trainer slots); the caller adds the item ball, the hidden
    item, the talker and the rooms behind the two doors."""
    d = ROADS[name]
    rows = [r.split() for r in d["rows"]]
    W, H = len(rows[0]), len(rows)
    assert all(len(r) == W for r in rows), f"{name}: rows differ in width {[len(r) for r in rows]}"
    assert len(d["trainers"]) >= trainers, f"{name}: not enough trainer spots"
    m = MapDef(g.key, name, W, H, kit.tileset, "ROUTE", landmark, music, border=kit.extra["border"], pal=pal)
    for y, row in enumerate(rows):
        for x, token in enumerate(row):
            m.set(x, y, block_id(kit, token))
    a = d["column"]
    m.a, m.a_out, m.cw, m.door = a, a, 3, None
    x, y = d["center"]
    m.huts = [m.warp(2 * (x + 1), 2 * y + 1)]
    m.way = True  # the first door is a Pokecenter
    way_mark(w, name)  # it is the healing stop of this stretch of road (waystations.py)

    def walkable(x, y):
        return kit.coll[m.get(x // 2, y // 2)][(x % 2) + 2 * (y % 2)] in ("FLOOR", "TALL_GRASS")

    x0, x1, y0, y1 = d["nook"]
    m.glades = [{"cells": [(x, y) for y in range(2 * y0, 2 * y1 + 2) for x in range(2 * x0, 2 * x1 + 2) if walkable(x, y)]}]
    for (x, y), tag, text in d["signs"]:
        sign(m, x, y, f"{name}{tag}", text)
    slots = [Slot(2 * a, y, "RIGHT", 5) if side == "W" else Slot(2 * a + 5, y, "LEFT", 5) for y, side in d["trainers"][:trainers]]
    assert all(walkable(s.x, s.y) for s in slots), name
    g.add(m)
    return m, slots


# ------------------------------------------------------------------------------------------------------------- rooms
# A room is one picture (art/room.py) cut into blocks.  What can be read in it: (cell x, cell y), label, text.
EVIDENCE_SIGNS = [
    (((3, 2), (4, 2)), "BoardL", "Faces and red string. A sticky tab says WHO THE HELL. Every photo is of a grown man."),
    (((5, 2), (6, 2)), "BoardR", "Somebody circled an empty square. It is about your height."),
    (((1, 2), (2, 2)), "Window", "Nice light. Scratched into the sill it says SITTING HERE DIDN'T HELP."),
    (((8, 2),), "Lockers", "You were told not to check the lockers. You don't. One of them knocks anyway."),
    (((7, 2),), "Cabinet", "UNSOLVED. The drawer won't shut. The newest folder smells like the inside of your bag."),
    (((1, 4), (2, 4)), "Desk", "Cold coffee and a sticky note. ASK THE KID ABOUT THE DAMN RIVER."),
    (((1, 5), (2, 5), (3, 5)), "Glove", "Exhibit 14. One left glove. The right one never turned up. Your hands go cold."),
    (((6, 5), (7, 5), (8, 5)), "BusPass", "Exhibit 22. A bus pass. The man is smiling. You've seen that face doing something else."),
    (((1, 7), (2, 7), (3, 7)), "Lunch", "Exhibit 31. A lunch box. The sandwich inside is fresh. Somebody keeps replacing it."),
    (((6, 7), (7, 7), (8, 7)), "Umbrella", "A shelf of lost umbrellas. Nobody came back for any of them. Probably just careless."),
]
ROOM_BOSS = {"evidence": (3, 4)}      # where the fighter stands, facing right across the way to the back wall


def room_blocks(name):
    """Block ids of a room, row by row, and its size in blocks."""
    import os
    import sys
    art = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "art")
    if art not in sys.path:
        sys.path.insert(0, art)
    import room
    cv, _ = room.ROOMS[name]()
    return room.build().ids[name], cv.w // 32, cv.h // 32


def room_signs(m, name):
    for cells, tag, text in EVIDENCE_SIGNS:
        sign(m, *cells[0], f"{m.name}{tag}", text)
        for x, y in cells[1:]:                          # a wide thing reads the same from any of its cells
            m.bg(x, y, "BGEVENT_READ", f"{m.name}{tag}")
