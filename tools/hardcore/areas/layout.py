"""Builders for lanes (forced-fight corridors), plazas and interiors."""
import os
import random

from .model import ROOT, MapDef, link
from .text import emit_text

FACE = {"UP": "SPRITEMOVEDATA_STANDING_UP", "DOWN": "SPRITEMOVEDATA_STANDING_DOWN",
        "LEFT": "SPRITEMOVEDATA_STANDING_LEFT", "RIGHT": "SPRITEMOVEDATA_STANDING_RIGHT"}


def autotile(m, kit, rng):
    """Replace the plain wall blocks of a map by the role that fits their neighbors: building fronts where the street is to
    the south, parapets where it is to the north, side walls east and west, roof fill inside.  Only for area tilesets."""
    auto = kit.extra.get("auto")
    if not auto:
        return
    walls = set(kit.wall)

    def open_(x, y):
        if not (0 <= x < m.w and 0 <= y < m.h):
            return False
        return any(c in ("FLOOR", "TALL_GRASS") for c in kit.coll[m.get(x, y)])

    cells = [(x, y) for y in range(m.h) for x in range(m.w) if m.get(x, y) in walls]
    for x, y in cells:
        n, e, s, w = open_(x, y - 1), open_(x + 1, y), open_(x, y + 1), open_(x - 1, y)
        role = box_role(n, e, s, w)
        if role not in auto:  # a tileset without the box kit: the four plain roles
            role = "facade" if s else "side_e" if e else "side_w" if w else "roof" if n else "mass"
        m.set(x, y, rng.choice(auto[role]))


def box_role(n, e, s, w):
    """The wall block that fits the open sides of a cell (n, e, s, w: is there floor on that side).  A building front (south) wins over everything and
    only gains a corner post where the street also runs along its end; on a roof the parapet (north) and the side walls (east, west) meet in corners."""
    if s:
        return "facade_ew" if e and w else "facade_e" if e else "facade_w" if w else "facade"
    if e and w:
        return "roof_new" if n else "roof_ew"
    if n and e:
        return "corner_ne"
    if n and w:
        return "corner_nw"
    return "side_e" if e else "side_w" if w else "roof" if n else "mass"


def reach(m, kit, start):
    """Set of walkable cells (cell coordinates) reachable on foot from `start`: floor and tall grass quadrants of the blocks."""
    seen, stack = {start}, [start]
    while stack:
        x, y = stack.pop()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < 2 * m.w and 0 <= ny < 2 * m.h and (nx, ny) not in seen:
                if kit.coll[m.get(nx // 2, ny // 2)][(nx % 2) + 2 * (ny % 2)] in ("FLOOR", "TALL_GRASS"):
                    seen.add((nx, ny))
                    stack.append((nx, ny))
    return seen


def blk(path):
    return open(os.path.join(ROOT, path), "rb").read()


class Slot:
    """A place where a trainer stands, with the direction it faces and how far it sees."""

    def __init__(self, x, y, face, sight):
        self.x, self.y, self.face, self.sight = x, y, face, sight


def lane(g, name, kit, rng, *, trainers=13, a=3, cw=3, right=3, landmark, music, north="open",
         neck=0, extra_top=0, gate=None, w=None, pal="PALETTE_DAY"):
    """A vertical corridor. The player enters at the bottom (connection) and leaves at the top
    (connection, or a door block when north == 'door'). Trainers stand in pairs or alone on the channel
    edges so every row of the channel is watched."""
    rows = trainers - trainers // 3
    pairs = trainers - rows
    H = rows + 4 + extra_top
    W = a + cw + right
    m = MapDef(g.key, name, W, H, kit.tileset, "ROUTE", landmark, music, border=kit.extra["border"], pal=pal)
    for y in range(H):
        for x in range(W):
            m.set(x, y, rng.choice(kit.wall))
    for y in range(H):
        for x in range(a, a + cw):
            m.set(x, y, rng.choice(kit.floor))
    if neck:
        for y in range(H - neck, H):
            for x in range(a, a + cw):
                if x != a + cw // 2:
                    m.set(x, y, rng.choice(kit.wall))
    cx0, cx1 = 2 * a, 2 * (a + cw) - 1
    door = None
    if north == "door":
        for x in range(a, a + cw):
            m.set(x, 0, rng.choice(kit.wall))
        dx = a + cw // 2
        m.set(dx, 0, kit.extra["rift"])
        dcell = kit.door_cell(dx, 0, kit.extra["rift"])
        door = m.warp(*dcell)
    if gate:
        assert neck >= 2, "a gate needs a neck"
        gate_objects(m, gate, w, 2 * (a + cw // 2), 2 * (H - neck))
    ys = [2 * H - 6 - 2 * i for i in range(rows)]
    ys = [y for y in ys if y >= 4 + 2 * extra_top]
    assert len(ys) == rows, (name, len(ys), rows)
    pair_rows = set(rng.sample(range(rows), pairs))
    slots = []
    side = 0
    for i, y in enumerate(ys):
        if i in pair_rows:
            slots.append(Slot(cx0, y, "RIGHT", cx1 - cx0))
            slots.append(Slot(cx1, y, "LEFT", cx1 - cx0))
        else:
            if side == 0:
                slots.append(Slot(cx0, y, "RIGHT", cx1 - cx0))
            else:
                slots.append(Slot(cx1, y, "LEFT", cx1 - cx0))
            side ^= 1
    autotile(m, kit, rng)
    g.add(m)
    m.a, m.a_out, m.cw = a, a, cw
    m.door = door
    return m, slots


# Item gates. kind -> (item, sprite, how, sound, text when the item is missing, text when it is used)
GATES = {
    "tree": ("CHAINSAW", "SPRITE_FRUIT_TREE", "remove",
             "A hedge of city-owned trees fills the road. You would need something with a motor.",
             "<PLAYER> fired up the CHAINSAW! The hedge never saw it coming."),
    "boulder": ("CROWBAR", "SPRITE_BOULDER", "push", "", ""),
    "river": ("JET_SKI", "SPRITE_ROCK", "remove",
              "A brown river cuts the trail. It is too wide to swim and too lively to wade. Something with a motor, maybe.",
              "<PLAYER> dragged out the JET SKI. Nobody asked where it came from. The river parted anyway."),
    "hive": ("BASEBALL_BAT", "SPRITE_FRUIT_TREE", "remove",
             "A tree drips with angry hornets. A solid swing could settle it, if you owned one.",
             "<PLAYER> swung the BASEBALL BAT! The tree came down. So did the hornets. Mostly on the tree."),
    "dark": ("FLASHLIGHT", "SPRITE_ROCK", "remove",
             "Pitch black ahead. Something in there is breathing. Slowly. On purpose.",
             "<PLAYER> switched on the FLASHLIGHT. The breathing stopped. Probably fine."),
    "slab": ("SLEDGEHAMMER", "SPRITE_ROCK", "remove",
             "A slab of cracked rock blocks the way. It seems to want a hammer. It seems to want an argument.",
             "<PLAYER> swung the SLEDGEHAMMER. The slab was in pieces. So was someone's property."),
    "hook": ("GRAPPLE_HOOK", "SPRITE_ROCK", "remove",
             "A sheer wall of sandstone, forty feet of it. A hook on a rope would do nicely.",
             "<PLAYER> threw the GRAPPLE HOOK and hauled up. The cops would be proud, or at least nearby."),
    "roots": ("CHAINSAW", "SPRITE_ROCK", "remove",
              "Roots as thick as pipes fill the tunnel. They have been growing out of something for a long time.",
              "<PLAYER> fired up the CHAINSAW! The roots screamed in a very low register."),
    "whirl": ("OUTBOARD", "SPRITE_ROCK", "remove",
              "A black whirlpool turns in the passage, slowly, like a thought somebody is trying to have.",
              "<PLAYER> strapped on the OUTBOARD and drove through the whirlpool. It parted, offended."),
    "rubble": ("SHOVEL", "SPRITE_ROCK", "remove",
               "A heap of fresh dirt fills the way. It looks suspiciously like a grave in a hurry.",
               "<PLAYER> dug it out with the SHOVEL. Nothing in there. Mostly nothing."),
}


def gate_objects(m, kind, w, x, y):
    """Two objects across the two cells of a one-block neck, each needing a key item. The 'push' gate (boulders
    and the CROWBAR) uses the engine's strength puzzle; the others vanish when the item is used. They are the
    first objects of the map, so their constants are GATE0/GATE1 (BOULDER0/BOULDER1 for the push gate)."""
    n = m.name
    item, sprite, how, no_text, use_text = GATES[kind]
    if how == "push":
        m.object_consts = ["BOULDER0", "BOULDER1"]
        for i in range(2):
            m.obj(x + i, y, sprite, "SPRITEMOVEDATA_STRENGTH_BOULDER", f"{n}BoulderScript", pal="PAL_NPC_BROWN")
        m.scripts.append(f"{n}BoulderScript:\n\tjumpstd StrengthBoulderScript\n")
        return
    flag = w.flag(f"EVENT_GEN_{m.const}_GATE")
    m.object_consts = ["GATE0", "GATE1"]
    pal = "PAL_NPC_GREEN" if sprite == "SPRITE_FRUIT_TREE" else "PAL_NPC_BROWN"
    for i in range(2):
        m.obj(x + i, y, sprite, "SPRITEMOVEDATA_STILL", f"{n}GateScript", pal=pal, flag=flag)
    m.scripts.append(
        f"{n}GateScript:\n\tcheckitem {item}\n\tiffalse .Missing\n\topentext\n\twritetext {n}GateUseText\n"
        f"\twaitbutton\n\tclosetext\n\tplaysound SFX_STRENGTH\n\tearthquake 12\n\twaitsfx\n"
        f"\tdisappear {m.const}_GATE0\n\tdisappear {m.const}_GATE1\n\tsetevent {flag}\n\tend\n\n"
        f".Missing:\n\tjumptext {n}GateNoText\n")
    m.scripts.append(emit_text(f"{n}GateNoText", no_text))
    m.scripts.append(emit_text(f"{n}GateUseText", use_text))


def chain(lower, upper, offset=0):
    """Connect upper to the north of lower."""
    lower.connect("north", upper, offset)  # offset: columns of upper = columns of lower + offset; callers pass lower.a_out - upper.a
    upper.connect("south", lower, -offset)


def grass_patches(m, kit):
    """Wild encounters happen in tall grass: an east and a west patch in the lower half of a plaza, clear of the door row, the
    corridor columns and the south exit.  Uses a random source of its own so the rest of the layout does not change.
    Returns the number of grass blocks (0 for tilesets without grass)."""
    grass = kit.extra.get("grass")
    if not grass:
        return 0
    r = random.Random("grass:" + m.name)
    dense, detail = grass[0], grass[1]
    n = 0
    for (x0, x1) in ((7, m.w - 2), (1, 2)):
        for y in range(4, min(9, m.h - 2)):
            for x in range(x0, x1 + 1):
                corner = x in (x0, x1) and y in (4, 8)
                if corner and r.random() < 0.6:
                    continue
                m.set(x, y, detail if r.random() < 0.08 else dense)
                n += 1
    return n


def plaza(g, name, kit, rng, *, landmark, music, a=3, cw=3, width=13, height=11, rift=False, houses=1, extra=0,
          south="open", pal="PALETTE_DAY"):
    """A hub: Pokecenter and Mart on the north wall, an optional rift house, an opening to the north lane
    and an opening to the south lane. Returns the map and a dict of door warps."""
    W, H = width, height
    m = MapDef(g.key, name, W, H, kit.tileset, "TOWN", landmark, music, border=kit.extra["border"], pal=pal)
    for y in range(H):
        for x in range(W):
            m.set(x, y, rng.choice(kit.wall))
    for y in range(2, H - 1):
        for x in range(1, W - 1):
            m.set(x, y, rng.choice(kit.extra["plaza"]) if (x + y) % 2 == 0 else rng.choice(kit.floor))
    for y in range(H):
        for x in range(a, a + cw):
            m.set(x, y, rng.choice(kit.floor))
    if south != "open":
        for y in (H - 1,):
            for x in range(a, a + cw):
                m.set(x, y, rng.choice(kit.wall))
    # Pokecenter at x=1..2, Mart at x=6..7 (rows 0..1)
    pc, mt = kit.extra["center"], kit.extra["mart"]
    for dy in range(2):
        for dx in range(2):
            m.set(1 + dx, dy, pc[dy][dx])
            m.set(a + cw + dx, dy, mt[dy][dx])
    w_pc = m.warp(*kit.door_cell(1, 1, pc[1][0]))
    w_mt = m.warp(*kit.door_cell(a + cw, 1, mt[1][0]))
    doors = {"center": w_pc, "mart": w_mt}
    x = a + cw + 2
    assert x + 2 * (houses + extra + (1 if rift else 0)) + 1 <= W, (name, "plaza too narrow for its doors")
    hs, ex = [], []
    n = 0
    for lst, count in ((hs, houses), (ex, extra)):
        for i in range(count):
            hx = x + 2 * n
            n += 1
            m.set(hx, 1, kit.extra["house"][0])
            m.set(hx + 1, 1, kit.extra["house"][1])
            if "house_roof" in kit.extra:
                m.set(hx, 0, kit.extra["house_roof"][0])
                m.set(hx + 1, 0, kit.extra["house_roof"][1])
            lst.append(m.warp(*kit.door_cell(hx, 1, kit.extra["house"][0])))
    doors["houses"] = hs
    doors["extra"] = ex
    if rift:
        hx = x + 2 * n
        m.set(hx, 1, kit.extra["house"][0])
        m.set(hx + 1, 1, kit.extra["house"][1])
        if "house_roof" in kit.extra:
            m.set(hx, 0, kit.extra["house_roof"][0])
            m.set(hx + 1, 0, kit.extra["house_roof"][1])
        doors["rift"] = m.warp(*kit.door_cell(hx, 1, kit.extra["house"][0]))
    m.grass = grass_patches(m, kit)
    autotile(m, kit, rng)
    g.add(m)
    m.a, m.a_out, m.cw = a, a, cw
    m.spawn_cell = (kit.door_cell(1, 1, pc[1][0])[0], kit.door_cell(1, 1, pc[1][0])[1] + 1)
    return m, doors


# ------------------------------------------------------------------ interiors

def hub(g, key, i, default_sprite, default_pal="0"):
    """(sprite, palette) of an interior NPC: the area's own cast (g.hub, set by the area) or the vanilla default."""
    h = getattr(g, "hub", {}).get(key)
    if not h:
        return default_sprite, default_pal
    e = h[i] if isinstance(h, list) else h
    return e


def pokecenter_interior(g, name, outer_warp, landmark, texts):
    m = MapDef(g.key, name, 5, 4, "TILESET_POKECENTER", "INDOOR", landmark, "MUSIC_POKEMON_CENTER", pal="PALETTE_DAY")
    m.blocks = bytearray(blk("maps/Pokecenter1F.blk"))
    w1, w2 = m.warp(3, 7), m.warp(4, 7)
    outer_warp.dest = w1
    w1.dest = outer_warp
    w2.dest = outer_warp
    m.object_consts = ["NURSE"] + [f"NPC{i}" for i in range(len(texts))]
    m.scripts.append(f"{name}NurseScript:\n\tjumpstd PokecenterNurseScript\n")
    ns, npal = hub(g, "nurse", 0, "SPRITE_NURSE")
    m.obj(3, 1, ns, FACE["DOWN"], f"{name}NurseScript", pal=npal)
    spots = [(2, 3, "SPRITE_FISHER", "UP"), (8, 6, "SPRITE_GENTLEMAN", "UP"), (1, 6, "SPRITE_TEACHER", "RIGHT")]
    for i, t in enumerate(texts):
        x, y, sp, f = spots[i]
        sp, pal = hub(g, "pc", i, sp, "PAL_NPC_RED" if i != 1 else "0")
        m.scripts.append(f"{name}Npc{i}Script:\n\tjumptextfaceplayer {name}Npc{i}Text\n")
        m.scripts.append(t.emit(f"{name}Npc{i}Text"))
        m.obj(x, y, sp, FACE[f], f"{name}Npc{i}Script", pal=pal)
    g.add(m)
    return m


def mart_interior(g, name, outer_warp, landmark, mart_const, texts):
    m = MapDef(g.key, name, 6, 4, "TILESET_MART", "INDOOR", landmark, "MUSIC_CHERRYGROVE_CITY", pal="PALETTE_DAY")
    m.blocks = bytearray(blk("maps/Mart.blk"))
    w1, w2 = m.warp(2, 7), m.warp(3, 7)
    outer_warp.dest = w1
    w1.dest = outer_warp
    w2.dest = outer_warp
    m.object_consts = ["CLERK"] + [f"NPC{i}" for i in range(len(texts))]
    m.scripts.append(f"{name}ClerkScript:\n\topentext\n\tpokemart MART_{mart_const}\n\tclosetext\n\tend\n")
    cs, cpal = hub(g, "clerk", 0, "SPRITE_CLERK")
    m.obj(1, 3, cs, FACE["RIGHT"], f"{name}ClerkScript", pal=cpal)
    spots = [(7, 6, "SPRITE_COOLTRAINER_M", "LEFT"), (2, 5, "SPRITE_YOUNGSTER", "DOWN")]
    for i, t in enumerate(texts):
        x, y, sp, f = spots[i]
        sp, pal = hub(g, "mart", i, sp, "PAL_NPC_RED" if i else "0")
        m.scripts.append(f"{name}Npc{i}Script:\n\tjumptextfaceplayer {name}Npc{i}Text\n")
        m.scripts.append(t.emit(f"{name}Npc{i}Text"))
        m.obj(x, y, sp, FACE[f], f"{name}Npc{i}Script", pal=pal)
    g.add(m)
    return m


def house_interior(g, name, outer_warp, landmark, texts, music="MUSIC_VIOLET_CITY"):
    m = MapDef(g.key, name, 4, 4, "TILESET_HOUSE", "INDOOR", landmark, music, pal="PALETTE_DAY")
    m.blocks = bytearray(blk("maps/House1.blk"))
    w1, w2 = m.warp(2, 7), m.warp(3, 7)
    outer_warp.dest = w1
    w1.dest = outer_warp
    w2.dest = outer_warp
    spots = [(2, 3, "SPRITE_POKEFAN_M", "DOWN"), (5, 5, "SPRITE_BUG_CATCHER", "LEFT")]
    m.object_consts = [f"NPC{i}" for i in range(len(texts))]
    for i, t in enumerate(texts):
        x, y, sp, f = spots[i]
        sp, pal = hub(g, "house", i, sp, "PAL_NPC_GREEN" if i else "0")
        m.scripts.append(f"{name}Npc{i}Script:\n\tjumptextfaceplayer {name}Npc{i}Text\n")
        m.scripts.append(t.emit(f"{name}Npc{i}Text"))
        m.obj(x, y, sp, FACE[f], f"{name}Npc{i}Script", pal=pal)
    g.add(m)
    return m


def townhouse_interior(g, name, outer_warp, landmark, texts, variant=0, music="MUSIC_VIOLET_CITY"):
    """The inside of a townhouse (alpha 3.3): 6 by 6 blocks of the House tileset, a back room with the table and the shelves, a partition wall with a
    doorway, and a front room by the door; three people.  Three times the floor of a house (House1.blk is 4 by 4)."""
    W, H = 6, 6
    m = MapDef(g.key, name, W, H, "TILESET_HOUSE", "INDOOR", landmark, music, pal="PALETTE_DAY")
    rows = [
        [0x04, 0x05, 0x1e, 0x08, 0x1a, 0x04],  # back wall: shelf, window, television and map, window, shelves
        [0x0f, 0x0f, 0x0f, 0x0f, 0x0f, 0x0f],
        [0x0f, 0x0f, 0x0f, 0x0f, 0x0f, 0x0f],
        [0x03, 0x03, 0x0f, 0x0f, 0x03, 0x03],  # partition, the doorway in the middle
        [0x0f, 0x0f, 0x0f, 0x0f, 0x0f, 0x0f],
        [0x06, 0x0f, 0x0b, 0x0f, 0x0f, 0x07],  # plants, the doormat
    ]
    if variant % 2 == 0:  # a dining table in the back room, a reading corner in the front
        rows[1][1:3], rows[2][1:3] = [0x01, 0x02], [0x0c, 0x0d]
        rows[0] = [0x1a, 0x05, 0x1c, 0x08, 0x1e, 0x04]
        rows[4][3:5] = [0x01, 0x02]
        rows[5][3:5] = [0x0c, 0x0d]
        spots = [(8, 3, "SPRITE_POKEFAN_M", "LEFT"), (2, 2, "SPRITE_TEACHER", "DOWN"), (10, 8, "SPRITE_BUG_CATCHER", "LEFT")]
    else:  # shelves and a desk in the back room, a table in the front
        rows[0] = [0x04, 0x16, 0x1d, 0x08, 0x1a, 0x04]
        rows[1][4:6], rows[2][4:6] = [0x01, 0x02], [0x0c, 0x0d]
        rows[4][1:3] = [0x01, 0x02]
        rows[5][1:3] = [0x0c, 0x0d]
        rows[5][2] = 0x0f
        rows[5][3] = 0x0b
        spots = [(3, 3, "SPRITE_POKEFAN_M", "RIGHT"), (7, 2, "SPRITE_TEACHER", "DOWN"), (9, 9, "SPRITE_BUG_CATCHER", "LEFT")]
    m.blocks = bytearray(b for r in rows for b in r)
    mat = rows[5].index(0x0b)
    w1, w2 = m.warp(2 * mat, 11), m.warp(2 * mat + 1, 11)
    outer_warp.dest = w1
    w1.dest = outer_warp
    w2.dest = outer_warp
    m.object_consts = [f"NPC{i}" for i in range(len(texts))]
    for i, t in enumerate(texts):
        x, y, sp, f = spots[i]
        sp, pal = hub(g, "house", i % 2, sp, "PAL_NPC_GREEN" if i else "0")
        m.scripts.append(f"{name}Npc{i}Script:\n\tjumptextfaceplayer {name}Npc{i}Text\n")
        m.scripts.append(t.emit(f"{name}Npc{i}Text"))
        m.obj(x, y, sp, FACE[f], f"{name}Npc{i}Script", pal=pal)
    g.add(m)
    return m


# The three buildings of the Parish close beside the cathedral (alpha 3.3): each is a hall of 6 by 6 House blocks with its own furniture and people.
# rows are the block ids, spots (x, y, sprite, facing) the cells of the people; annex_interior checks every spot against the collision table.
ANNEX = {
    "rectory": dict(rows=[[0x04, 0x1a, 0x10, 0x11, 0x04, 0x1a],
                          [0x0f, 0x0f, 0x0f, 0x0f, 0x0f, 0x0f],
                          [0x06, 0x0f, 0x0f, 0x0f, 0x0f, 0x07],
                          [0x03, 0x03, 0x0f, 0x0f, 0x03, 0x03],
                          [0x0f, 0x01, 0x02, 0x0f, 0x0f, 0x0f],
                          [0x06, 0x0c, 0x0d, 0x0b, 0x0f, 0x07]],
                    spots=[(5, 2, "SPRITE_GENTLEMAN", "UP"), (9, 3, "SPRITE_TEACHER", "LEFT"), (9, 9, "SPRITE_BUG_CATCHER", "LEFT")], mat=3),
    "school": dict(rows=[[0x03, 0x29, 0x29, 0x29, 0x29, 0x03],
                         [0x0f, 0x0f, 0x0f, 0x0f, 0x0f, 0x0f],
                         [0x0f, 0x01, 0x02, 0x01, 0x02, 0x0f],
                         [0x0f, 0x0c, 0x0d, 0x0c, 0x0d, 0x0f],
                         [0x0f, 0x01, 0x02, 0x01, 0x02, 0x0f],
                         [0x06, 0x0c, 0x0d, 0x0b, 0x0d, 0x07]],
                   spots=[(6, 2, "SPRITE_TEACHER", "DOWN"), (3, 4, "SPRITE_BUG_CATCHER", "RIGHT"), (8, 4, "SPRITE_YOUNGSTER", "LEFT"),
                          (3, 8, "SPRITE_LASS", "RIGHT"), (8, 8, "SPRITE_BUG_CATCHER", "LEFT")], mat=3),
    "almshouse": dict(rows=[[0x04, 0x05, 0x26, 0x27, 0x08, 0x04],
                            [0x0f, 0x0f, 0x0f, 0x0f, 0x0f, 0x0f],
                            [0x0f, 0x01, 0x02, 0x0f, 0x01, 0x02],
                            [0x0f, 0x0c, 0x0d, 0x0f, 0x0c, 0x0d],
                            [0x0f, 0x0f, 0x0f, 0x0f, 0x0f, 0x0f],
                            [0x06, 0x0f, 0x0b, 0x0f, 0x0f, 0x07]],
                      spots=[(5, 2, "SPRITE_FISHER", "DOWN"), (2, 3, "SPRITE_POKEFAN_M", "RIGHT"), (7, 5, "SPRITE_TEACHER", "LEFT"),
                             (11, 5, "SPRITE_GENTLEMAN", "LEFT")], mat=2),
}


def annex_interior(g, name, outer_warp, landmark, kind, texts, music="MUSIC_VIOLET_CITY"):
    from .kits import load_collision
    spec = ANNEX[kind]
    m = MapDef(g.key, name, 6, 6, "TILESET_HOUSE", "INDOOR", landmark, music, pal="PALETTE_DAY")
    m.blocks = bytearray(b for r in spec["rows"] for b in r)
    mat = spec["mat"]
    w1, w2 = m.warp(2 * mat, 11), m.warp(2 * mat + 1, 11)
    outer_warp.dest = w1
    w1.dest = outer_warp
    w2.dest = outer_warp
    coll = load_collision("house")
    walk = lambda x, y: coll[m.get(x // 2, y // 2)][(x % 2) + 2 * (y % 2)] in ("FLOOR", "WARP_CARPET_DOWN")  # noqa: E731
    seen, stack = {(2 * mat, 10)}, [(2 * mat, 10)]
    while stack:
        x, y = stack.pop()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            c = (x + dx, y + dy)
            if 0 <= c[0] < 12 and 0 <= c[1] < 12 and c not in seen and walk(*c):
                seen.add(c)
                stack.append(c)
    assert len(texts) <= len(spec["spots"]), (name, len(texts))
    m.object_consts = [f"NPC{i}" for i in range(len(texts))]
    for i, t in enumerate(texts):
        x, y, sp, f = spec["spots"][i]
        assert (x, y) in seen, f"{name}: person {i} at {x},{y} is not on reachable floor"
        sp, pal = hub(g, "house", i % 2, sp, "PAL_NPC_GREEN" if i else "0")
        m.scripts.append(f"{name}Npc{i}Script:\n\tjumptextfaceplayer {name}Npc{i}Text\n")
        m.scripts.append(t.emit(f"{name}Npc{i}Text"))
        m.obj(x, y, sp, FACE[f], f"{name}Npc{i}Script", pal=pal)
    g.add(m)
    return m


def boutique_interior(g, name, outer_warp, landmark, mart_const, greet, texts, music="MUSIC_CHERRYGROVE_CITY"):
    """A shop in a living room (the House blocks, as the Pokemon games hide their odd shops): the clerk stands where the host would and
    says the shop's name before the counter opens; the second spot is a customer.  Sells MART_<mart_const> (the rare held items)."""
    m = MapDef(g.key, name, 4, 4, "TILESET_HOUSE", "INDOOR", landmark, music, pal="PALETTE_DAY")
    m.blocks = bytearray(blk("maps/House1.blk"))
    w1, w2 = m.warp(2, 7), m.warp(3, 7)
    outer_warp.dest = w1
    w1.dest = outer_warp
    w2.dest = outer_warp
    m.object_consts = ["CLERK"] + [f"NPC{i}" for i in range(len(texts))]
    m.scripts.append(f"{name}ClerkScript:\n\tfaceplayer\n\topentext\n\twritetext {name}GreetText\n\twaitbutton\n"
                     f"\tpokemart MART_{mart_const}\n\tclosetext\n\tend\n")
    m.scripts.append(greet.emit(f"{name}GreetText"))
    cs, cpal = hub(g, "mart", 1, "SPRITE_CLERK")
    m.obj(2, 3, cs, FACE["DOWN"], f"{name}ClerkScript", pal=cpal)
    spots = [(5, 5, "SPRITE_BUG_CATCHER", "LEFT")]
    for i, t in enumerate(texts):
        x, y, sp, f = spots[i]
        sp, pal = hub(g, "house", 1, sp, "PAL_NPC_GREEN")
        m.scripts.append(f"{name}Npc{i}Script:\n\tjumptextfaceplayer {name}Npc{i}Text\n")
        m.scripts.append(t.emit(f"{name}Npc{i}Text"))
        m.obj(x, y, sp, FACE[f], f"{name}Npc{i}Script", pal=pal)
    g.add(m)
    return m


# the gate hall of the GATE tileset (5x4 blocks: the two mats on the top and bottom rows, a counter at the sides); the vanilla map file is gone
GATE_BLOCKS = bytes([2, 2, 4, 2, 2, 9, 1, 1, 1, 8, 13, 1, 1, 1, 12, 20, 1, 10, 1, 20])


def gatehouse(g, name, lane_door, plaza_door, landmark, music, texts=()):
    """A north-south gate house (rift). The bottom mats lead back to lane_door (the door at the north end
    of the southern segment), the top mats lead to plaza_door (a door on the northern segment)."""
    m = MapDef(g.key, name, 5, 4, "TILESET_GATE", "GATE", landmark, music, pal="PALETTE_DAY")
    m.blocks = bytearray(GATE_BLOCKS)
    t1, t2 = m.warp(4, 0), m.warp(5, 0)
    b1, b2 = m.warp(4, 7), m.warp(5, 7)
    lane_doors = lane_door if isinstance(lane_door, (list, tuple)) else [lane_door]
    for d in lane_doors:
        d.dest = b1
    b1.dest = lane_doors[0]
    b2.dest = lane_doors[0]
    plaza_door.dest = t1
    t1.dest = plaza_door
    t2.dest = plaza_door
    m.object_consts = [f"NPC{i}" for i in range(len(texts))]
    spots = [(0, 4, "SPRITE_OFFICER", "RIGHT"), (6, 4, "SPRITE_YOUNGSTER", "LEFT")]
    for i, t in enumerate(texts):
        x, y, sp, f = spots[i]
        sp, pal = hub(g, "gate", i, sp, "PAL_NPC_RED")
        m.scripts.append(f"{name}Npc{i}Script:\n\tjumptextfaceplayer {name}Npc{i}Text\n")
        m.scripts.append(t.emit(f"{name}Npc{i}Text"))
        m.obj(x, y, sp, FACE[f], f"{name}Npc{i}Script", pal=pal)
    g.add(m)
    return m


HALL_BLOCKS = [
    0x04, 0x04, 0x17, 0x04, 0x04, 0x04, 0x04, 0x04,
    0x0f, 0x02, 0x02, 0x02, 0x02, 0x02, 0x02, 0x0f,
    0x03, 0x02, 0x02, 0x02, 0x02, 0x02, 0x02, 0x03,
    0x10, 0x02, 0x02, 0x12, 0x12, 0x02, 0x02, 0x10,
    0x03, 0x02, 0x02, 0x02, 0x02, 0x02, 0x02, 0x03,
    0x08, 0x08, 0x08, 0x0e, 0x08, 0x08, 0x08, 0x08,
]


def mansion_hall(g, name, boss_exits, landmark, music):
    """The rival's mansion hall (mansion tileset, 8x6 blocks): the exit mat leads back into the boss room, the
    door in the top wall to the bedroom. Returns (map, door warp). NPCs are added by the caller."""
    m = MapDef(g.key, name, 8, 6, "TILESET_MANSION", "INDOOR", landmark, music, pal="PALETTE_DAY")
    m.blocks = bytearray(HALL_BLOCKS)
    mat1, mat2 = m.warp(6, 11), m.warp(7, 11)
    door = m.warp(5, 0)
    boss_exits[0].dest = mat1
    boss_exits[1].dest = mat1
    mat1.dest = boss_exits[0]
    mat2.dest = boss_exits[0]
    g.add(m)
    return m, door


def mansion_bedroom(g, name, hall_door, landmark, music):
    """The bedroom (the player's room blocks of vanilla): the stairs go down to the hall."""
    m = MapDef(g.key, name, 4, 3, "TILESET_PLAYERS_ROOM", "INDOOR", landmark, music, pal="PALETTE_DAY")
    m.blocks = bytearray(blk("maps/PlayersHouse2F.blk"))
    stairs = m.warp(7, 0)
    stairs.dest = hall_door
    hall_door.dest = stairs
    g.add(m)
    return m


# Boss rooms use the Elite Four room blocks of vanilla (same tileset, the vanilla map files are gone), which already have the funnel
# shape, the mat at the bottom and a door at the top. The boss stands at the left edge of the last wide row, so every route from the
# funnel into the room crosses his line of sight.  template: (block bytes, row of the boss)
BOSS_TEMPLATES = {"karen": (bytes([20, 20, 20, 20, 20, 21, 21, 34, 21, 21, 21, 21, 1, 21, 21, 25, 45, 45, 45, 25, 23, 45, 45, 45, 23, 23, 25, 45, 25, 23, 23, 23, 45, 23, 23, 42, 42, 45, 42, 42, 45, 29, 28, 30, 45]), 10),
                  "will": (bytes([20, 20, 20, 20, 20, 21, 21, 34, 21, 21, 52, 52, 1, 52, 52, 31, 56, 56, 56, 31, 36, 56, 56, 56, 36, 36, 31, 56, 31, 36, 36, 36, 56, 36, 36, 42, 42, 45, 42, 42, 45, 29, 40, 30, 45]), 9),
                  "bruno": (bytes([20, 20, 20, 20, 20, 21, 21, 34, 21, 21, 52, 52, 1, 52, 52, 44, 56, 56, 56, 44, 43, 56, 56, 56, 43, 43, 44, 56, 44, 43, 43, 43, 56, 43, 43, 42, 42, 45, 42, 42, 45, 29, 28, 30, 45]), 9)}


def summit_room(g, w, name, outer_warp, landmark, music, boss, kit, story=0):
    """FINNEGAN's arena (alpha 3.3): not a hall but the rim of a burning volcano, like Red on the summit of Mt. Silver.  The way in is a narrow path of black
    rock between rock walls and pools of lava (the exit mat at the bottom), it opens to a plateau with lava on three sides, and FINNEGAN stands at the north edge
    with the crater behind him.  5x9 blocks of the Dis tileset (the blocks of the volcano are appended to it by art/disart.py), the same warps as the old room."""
    from art import disart
    t = disart.build()
    r, scn = t.roles, t.scn
    V, EN, EW, EE, MAT = scn["v_lava"], scn["v_edge_n"], scn["v_edge_w"], scn["v_edge_e"], scn["mat"]
    MASS, POOL = r["mass"][0], r["mass_rare"][0]
    rng = random.Random("summit:" + name)
    m = MapDef(g.key, name, 5, 9, kit.tileset, "ROUTE", landmark, music, border=kit.extra["border"], pal="PALETTE_DAY")

    def ground():
        return rng.choice(r["floor"] + r["floor"] + r["floor_rare"][:1])

    rows = [[V, V, V, V, V],
            [V, V, V, V, V],
            [V, EN, EN, EN, V],
            [EW, None, None, None, EE],
            [EW, None, None, None, EE],
            [EW, None, None, None, EE],
            [MASS, POOL, None, POOL, MASS],
            [MASS, MASS, None, MASS, MASS],
            [MASS, MASS, MAT, MASS, MASS]]
    for by, row in enumerate(rows):
        for bx, b in enumerate(row):
            m.set(bx, by, ground() if b is None else b)
    w1, w2 = m.warp(4, 17), m.warp(5, 17)
    outer_warp.dest = w1
    w1.dest = outer_warp
    w2.dest = outer_warp
    tid = w.trainer(boss["cls"], boss["name"], boss["party"])
    if story:
        w.story.append((boss["cls"], tid, story))
    flag = w.flag(f"EVENT_GEN_{m.const}_BOSS")
    n = name
    m.scripts.append(
        f"{n}BossScript:\n\ttrainer {boss['cls']}, {tid}, {flag}, {n}BossSeenText, {n}BossBeatenText, 0, {n}BossAfterScript\n\n"
        f"{n}BossAfterScript:\n\tendifjustbattled\n\topentext\n\twritetext {n}BossAfterText\n\twaitbutton\n\tclosetext\n\tend\n")
    m.scripts.append(boss["seen"].emit(f"{n}BossSeenText"))
    m.scripts.append(boss["beaten"].emit(f"{n}BossBeatenText"))
    m.scripts.append(boss["after"].emit(f"{n}BossAfterText"))
    m.obj(4, 5, boss["sprite"], FACE["DOWN"], f"{n}BossScript", pal=boss["pal"], otype="OBJECTTYPE_TRAINER", sight=5)
    g.add(m)
    return m, []


def boss_room(g, w, name, outer_warp, landmark, music, template, boss, item=None, open_exit=False, story=0, kit=None):
    """boss: dict(cls, sprite, pal, name, party, seen, beaten, after) with Text objects for the three texts.
    item: key item constant placed on a ball in the room (event flag generated).
    Returns (map, exit_warps); exit_warps is [] unless open_exit (then the two top warps, unlinked)."""
    if template == "summit":
        return summit_room(g, w, name, outer_warp, landmark, music, boss, kit, story=story)
    if template == "evidence":   # a room drawn as one picture (art/room.py), see handmade.py
        from . import handmade
        ids, bw, bh = handmade.room_blocks(template)
        col, row = handmade.ROOM_BOSS[template]
        m = MapDef(g.key, name, bw, bh, "TILESET_ROOM", "INDOOR", landmark, music, pal="PALETTE_DAY")
        m.blocks = bytearray(ids)
        w1, w2 = m.warp(4, 2 * bh - 1), m.warp(5, 2 * bh - 1)
    else:
        path, row = BOSS_TEMPLATES[template]
        col = 2
        m = MapDef(g.key, name, 5, 9, "TILESET_ELITE_FOUR_ROOM", "INDOOR", landmark, music, pal="PALETTE_DAY")
        m.blocks = bytearray(path)
        w1, w2 = m.warp(4, 17), m.warp(5, 17)
    outer_warp.dest = w1
    w1.dest = outer_warp
    w2.dest = outer_warp
    exits = []
    if open_exit:
        m.set(2, 1, 0x16)
        exits = [m.warp(4, 2), m.warp(5, 2)]
    tid = w.trainer(boss["cls"], boss["name"], boss["party"])
    if story:
        w.story.append((boss["cls"], tid, story))
    flag = w.flag(f"EVENT_GEN_{m.const}_BOSS")
    n = name
    m.scripts.append(
        f"{n}BossScript:\n\ttrainer {boss['cls']}, {tid}, {flag}, {n}BossSeenText, {n}BossBeatenText, 0, {n}BossAfterScript\n\n"
        f"{n}BossAfterScript:\n\tendifjustbattled\n\topentext\n\twritetext {n}BossAfterText\n\twaitbutton\n\tclosetext\n\tend\n")
    m.scripts.append(boss["seen"].emit(f"{n}BossSeenText"))
    m.scripts.append(boss["beaten"].emit(f"{n}BossBeatenText"))
    m.scripts.append(boss["after"].emit(f"{n}BossAfterText"))
    m.obj(col, row, boss["sprite"], FACE["RIGHT"], f"{n}BossScript", pal=boss["pal"], otype="OBJECTTYPE_TRAINER", sight=5)
    if template == "evidence":
        handmade.room_signs(m, template)
    if item:
        iflag = w.flag(f"EVENT_GEN_{m.const}_ITEM")
        m.scripts.append(f"{n}ItemBall:\n\titemball {item}\n")
        m.obj(7, 7, "SPRITE_POKE_BALL", "SPRITEMOVEDATA_STILL", f"{n}ItemBall", otype="OBJECTTYPE_ITEMBALL", flag=iflag)
    g.add(m)
    return m, exits
