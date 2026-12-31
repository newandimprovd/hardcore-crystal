"""Towns laid out by hand, block by block, instead of by the random town builder (town.py).

A layout is a picture of the map in two-letter blocks (see KEY) plus the places that matter: where people stand and what can be read.
The contract with the rest of the generator is the one of town.build_plaza: returns (map, doors) and sets the same fields on the map.

Rules for a layout
  * every block has a job: it is a way, a building, the wall around the town, the landmark, or a place with something to do
  * the edge is trees, a building has a paved way to its door, and nothing is scattered for decoration alone"""
import random

from . import turn
from .layout import Slot
from .model import MapDef
from .people import plain_npc, sign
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
    # TITHE CITY, the debtors' market.  Up the south road past the queue and the pen, PAWNDORA straight ahead, then left past the
    # debt board: the road turns here and runs out EAST.  The stalls face the lower aisle, the Parish's seized lawns (tall grass)
    # lie behind them, the counting house closes the north side.
    "TithePlaza2": dict(
        rows=[
            "TT TT TT TT TT TT TT TT TT TT TT TT TT TT TT TT TT TT TT TT TT",
            "TT TT TT TT TT TT TT TT TT TT TT TT TT TT TT TT TT TT TT TT TT",
            "TT TT TT TT TT TT TT TT TT TT TT TT TT TT TT TT TT TT TT TT TT",
            "TT TT Tw .. Cr cR .. Mr mR .. Hr hN hR .. hN Hr hR hN .. Te TT",
            "TT TT Tw .. Cf cF PL Mf mF .. S1 U0 S2 .. S0 Hf hF S1 PL Te TT",
            "TT TT Tw .. == == .. == == .. .. == .. .. .. == == .. .. Te TT",
            "TT TT Tw ^^ == == ^^ == == ^^ ^^ == ^^ hN hN == == ^^ ^^ ^^ ^^",
            "TT TT Tw [= == == GV GV == == == == == S1 S2 == == == == == ==",
            "TT TT Tw __ __ __ __ == __ __ __ __ == __ __ == == == __ __ __",
            "TT TT Tw Hr hN Hr hR == Hr hN Hr hR == .. .. [= == =] .. Te TT",
            "TT TT Tw S0 S1 S2 S0 == S2 U1 S0 S1 == .. .. [= == =] fh fh Te",
            "TT TT Tw .. == == == == == == == == == == == [= == =] fl .. Te",
            "TT TT Tw gg gg gg gg gg gg gg gg gg gg fl SP [= == =] .. .. Te",
            "TT TT Tw gg gg gg gg gg gg gg gg gg gg fl .. [= == =] TT TT TT",
            "TT TT TT TT TT TT TT TT TT TT TT TT TT TT TT [= == =] TT TT TT",
        ],
        ports=("S", "E"), road={"S": 15, "E": 6},
        street=(15, 10, 7),
        center=(4, 4), mart=(7, 4), shop=(15, 4),
        grass_cell=(12, 25, 3),
        # the debaters first, then the talkers, and the last four spare (the fighter of the square takes the first of those)
        people=[(18, 16), (19, 16), (6, 16), (8, 14), (18, 10), (24, 22), (8, 23), (28, 11), (8, 26),
                (26, 11), (10, 16), (24, 18), (18, 23)],
        npcs=[
            ((38, 22), "LEFT", "Defaulter", "Don't feed me. If I look fed they raise the payments.\n\nI owed twelve bucks on a stall. Now I owe my goddamn kneecaps."),
            ((32, 11), "UP", "QueueA", "Been in this line since Tuesday. I'm pawning my dignity.\n\nIt's worth like four bucks so I'm not holding my breath."),
            ((32, 14), "UP", "QueueB", "Don't even think about cutting.\n\nThe last kid who cut is a lamp in there now."),
        ],
        signs=[
            ((7, 21), "Teeth", "SECONDHAND TEETH. Gently used. Cash only.\n\nNo you can't try them in first, you sick freak."),
            ((9, 21), "Insurance", "PRAYER INSURANCE. Covers most curses.\n\nRabies and the Parish are not covered."),
            ((11, 21), "Shoes", "LEFT SHOES. Only lefts.\n\nThe bailiffs have all the rights."),
            ((13, 21), "Closed", "CLOSED. Owner is working off a debt.\n\nYou can find him in the pen. Please don't wave."),
            ((17, 21), "Souls", "SOUL APPRAISALS. Free estimate. Most come in under a fiver.\n\nDon't cry on the counter. It marks the wood."),
            ((19, 21), "Coins", "A woman in there is counting coins. She gets to nine and starts over.\n\nShe keeps getting to nine."),
            ((21, 21), "Lost", "LOST AND FOUND. One man's left glove, grey, pulled out of the river.\n\nReward if you can tell us whose. Your stomach drops."),
            ((23, 21), "Rings", "GRANDMA RINGS. Not your grandma. Somebody's grandma.\n\nShe was pissed."),
            ((27, 15), "Board", "THE DEBT BOARD. Overdue this week.\n\nTimmy's mom. Two payments left on the plot. Crying at the window costs extra.\n\nNew kid from down south. Owes nothing. Give it a week."),
            ((29, 15), "Payments", "PAYMENTS. Cash, card or organs.\n\nWindow opens when we damn well feel like it."),
            ((12, 14), "Stones", "PRE-OWNED HEADSTONES. Most of the old names are sanded off.\n\nThe one on the end still says <PLAYER>. Probably a different one."),
            ((23, 9), "Counting", "PARISH COUNTING HOUSE. Closed for counting.\n\nIt has been closed since spring. Something in there is very good at it."),
            ((29, 9), "Display", "In the window sit a wedding ring, a retainer and a fake leg with the price tied to its toe."),
            ((35, 9), "Buying", "WE BUY ANYTHING. Last week it was a man's shadow.\n\nHe wants it back and we want forty."),
            ((36, 22), "Pen", "DEFAULTER ON DISPLAY. Do not feed.\n\nFeeding will be added to his balance."),
            ((28, 24), "Lawns", "SEIZED LAWNS. Property of the Parish.\n\nSomething is living in them. That is also property of the Parish."),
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


def build(g, name, kit, *, landmark, music, pal="PALETTE_DAY", ports=("S", "N"), **_):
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
    if "gate" in d:  # a first square is closed to the south; the others have the road coming in there
        doors["south"] = m.warp(2 * d["gate"][0], 2 * d["gate"][1] + 1)
    doors["center"] = door(d["center"])
    m.spawn_cell = (doors["center"].x, doors["center"].y + 1)
    doors["mart"] = door(d["mart"])
    if "shop" in d:  # the one house with a door (builder.town puts the boutique behind it)
        doors["houses"] = [door(d["shop"])]
    m.facades = list(d.get("facades", []))
    e, xo, jr = d["street"]
    m.a, m.a_out, m.cw, m.street = e, xo, 3, d["street"]
    road = d.get("road", {"S": e, "N": xo})  # where each way in or out has its three blocks
    assert tuple(ports) == tuple(d.get("ports", ("S", "N"))), f"{name}: laid out for {d.get('ports', ('S', 'N'))}, the road wants {ports}"
    m.ports = {side: road[side] for side in ports}
    m.entry, m.exit = (ports[0], road[ports[0]]), (ports[1], road[ports[1]])
    m.grass = sum(t in ("gg", "G1", "G2") for row in rows for t in row)
    m.grass_cell = d["grass_cell"]
    m.fountains, m.districts = [], []
    for (x, y), tag, text in d["signs"]:
        sign(m, x, y, f"{name}{tag}", text)

    def walkable(x, y):
        return 0 <= x < 2 * W and 0 <= y < 2 * H and kit.coll[m.get(x // 2, y // 2)][(x % 2) + 2 * (y % 2)] in ("FLOOR", "TALL_GRASS")

    npcs = d.get("npcs", [])
    stand = list(d["people"]) + [c for c, *_ in npcs]
    bad = [c for c in stand if not walkable(*c)]
    assert not bad, f"{name}: people stand on walls at {bad}"
    assert len(set(stand)) == len(stand), f"{name}: two people on one cell"
    steps = [(wp.x, wp.y + 1) for wp in [doors["center"], doors["mart"]] + doors["houses"]]
    assert not [c for c in stand if c in steps], f"{name}: someone stands in a doorway at {[c for c in stand if c in steps]}"
    # everything has to be reachable on foot from the road out at the top, going round the people who never move
    fixed = {c for c, *_ in npcs}
    seen = {turn.cell_of(*m.exit, 3, W, H)}
    todo = list(seen)
    while todo:
        x, y = todo.pop()
        for c in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if c not in seen and walkable(*c) and c not in fixed:
                seen.add(c)
                todo.append(c)
    need = [(wp.x, wp.y + 1) for k, wp in doors.items() if k in ("center", "mart")] + [(wp.x, wp.y + 1) for wp in doors["houses"]]
    need += list(d["people"]) + [d["grass_cell"][:2]]
    need += [turn.cell_of(*m.entry, 3, W, H)] if "gate" not in d else []
    assert not [c for c in need if c not in seen], f"{name}: cannot walk to {[c for c in need if c not in seen]}"
    mute = [(tag, c) for c, tag, _ in d["signs"] if not ({(c[0], c[1] + 1), (c[0] - 1, c[1]), (c[0] + 1, c[1])} & seen)]
    assert not mute, f"{name}: signs nobody can read {mute}"
    R = random.Random("handmade:" + name)
    folk = [s for s in g.sprites if s not in ("SPRITE_POKE_BALL", "SPRITE_ROCK", "SPRITE_BOULDER", "SPRITE_FRUIT_TREE")]
    for (x, y), face, tag, text in npcs:
        plain_npc(m, x, y, R.choice(folk), R.choice(["PAL_NPC_BROWN", "PAL_NPC_GREEN", "PAL_NPC_BLUE"]), face, f"{name}{tag}", text)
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
