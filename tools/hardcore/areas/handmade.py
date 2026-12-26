"""Towns laid out by hand, block by block, instead of by the random town builder (town.py).

A layout is a picture of the map in two-letter blocks (see KEY) plus the places that matter: where people stand and what can be read.
The contract with the rest of the generator is the one of town.build_plaza: returns (map, doors) and sets the same fields on the map.

Rules for a layout
  * every block has a job: it is a way, a building, the wall around the town, the landmark, or a place with something to do
  * the edge is trees, a building has a paved way to its door, and nothing is scattered for decoration alone"""
from .model import MapDef
from .people import sign

# token -> block id of the tileset: ("id", name in art/<area>.py ids), ("scn", scenery name) or ("grass", index)
KEY = {
    "TT": ("id", "border"), "Tw": ("id", "forest_w"), "Te": ("id", "forest_e"),
    "..": ("floor", 0), "==": ("id", "paving"), "[=": ("id", "curb_w"), "=]": ("id", "curb_e"),
    "^^": ("id", "curb_n"), "__": ("id", "curb_s"),
    "Cr": ("id", "b_center_roof_l"), "cR": ("id", "b_center_roof_r"), "Cf": ("id", "b_center_l"), "cF": ("id", "b_center_r"),
    "Mr": ("id", "b_mart_roof_l"), "mR": ("id", "b_mart_roof_r"), "Mf": ("id", "b_mart_l"), "mF": ("id", "b_mart_r"),
    "Hr": ("id", "b_home_roof_l"), "hR": ("id", "b_home_roof_r"), "Hf": ("id", "b_home_l"), "hF": ("id", "b_home_r"),
    "ST": ("id", "statue"), "St": ("id", "statue_top"), "PL": ("id", "planter"), "Le": ("id", "lamp_e"), "Lw": ("id", "lamp_w"), "SP": ("id", "signpost"),
    "GV": ("id", "graves"), "G1": ("id", "grave_nw"), "G2": ("id", "grave_se"), "gg": ("grass", 0),
    "fh": ("scn", "fence_h"), "fl": ("scn", "fence_vl"), "**": ("flowers", 0), "MT": ("scn", "mat"),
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
            "TT gg G2 gg gg fl [= == =] .. Hf hF .. Te TT TT",
            "TT GV gg gg G1 fl [= == =] SP == == .. Te TT TT",
            "TT TT TT TT TT TT [= == =] TT TT TT TT TT TT TT",
            "TT TT TT TT TT TT [= == =] TT TT TT TT TT TT TT",
            "TT TT TT TT TT TT TT MT TT TT TT TT TT TT TT TT",
        ],
        street=(6, 6, 7),       # bottom stem column, top stem column, row of the square
        center=(3, 4), mart=(11, 4), house=(10, 10), gate=(7, 14),  # left blocks of the building fronts, the way in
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


def block_id(kit, token):
    kind, key = KEY[token]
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
    doors["houses"].append(door(d["house"]))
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
