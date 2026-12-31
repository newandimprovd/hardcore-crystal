"""Shared building blocks for the five areas: acts (a run of lanes ending in a plaza), town interiors, bosses."""
import random

from .flags import flag_once
from . import boutique as shops
from .layout import (FACE, boss_room, chain, gatehouse, boutique_interior, lane, mart_interior, plaza, pokecenter_interior)
from .town import plaza2
from .lines3 import AREA as L3
from .lines3_hermits import HERMIT_NEW
from . import fronts, lines4_homes
from .wayfolk import GIFT, GIFT_AFTER, GIFT_HERMITS, GIFT_ITEMS, HERMIT, TOWNIE, TOWNIE2
from . import persona
from .trail import trail
from . import hollows
from . import turn
from .party import make_party
from . import utility_lines
from .text import Text


class BossSpec:
    """A boss at the end of an act. level is the highest level of the party, size the party size."""

    def __init__(self, room, name, cls, sprite, pal, level, size, seen, beaten, after, template="karen",
                 item=None, theme=None, landmark=None, music="MUSIC_GYM", open_exit=False, story=0, climb=False):
        self.room, self.name, self.cls, self.sprite, self.pal = room, name, cls, sprite, pal
        self.level, self.size = level, size
        self.seen, self.beaten, self.after = seen, beaten, after
        self.template, self.item, self.theme = template, item, theme
        self.landmark, self.music, self.open_exit = landmark, music, open_exit
        self.climb = climb  # cave floors between the plaza door and the boss room (purg.climb)
        self.story = story  # 2 = the rival (the crater), 3 = the final boss: scripts in engine/hardcore/story.asm


class ActSpec:
    """lanes lanes of `trainers` fighters each, then a plaza (Pokecenter, Mart, a house, the boss door)."""

    def __init__(self, tag, lanes, kit, landmark, music, trainers=13, gate=None, boss=None, houses=1,
                 mart=None, texts=None, plaza_width=13, lane_names=None, split=None, pal="PALETTE_DAY", rift=False,
                 split_houses=1, boutique=None, grand=None):
        self.grand = grand  # the end plaza is built round a landmark building (town.build_plaza: 'cathedral')
        self.index = 0  # the act's place in its area (0..2), set by build_area
        self.spec = None  # the area spec (level range), set by build_area
        self.boutique = boutique  # 0..2: the mid-act plaza gets the rare held-item boutique of this act (areas/boutique.py)
        self.pal = pal
        self.rift = rift  # the end plaza of this act gets a door to PURGATORIO (it needs a plaza width of 15)
        self.split_houses = split_houses
        self.tag, self.lanes, self.kit, self.landmark, self.music = tag, lanes, kit, landmark, music
        self.split = split  # a second, smaller plaza (Pokecenter, Mart, house) after this many lanes
        self.trainers, self.gate, self.boss, self.houses = trainers, gate, boss, houses
        self.mart, self.texts, self.plaza_width = mart, texts or {}, plaza_width
        self.lane_names = lane_names


# plazas that keep one more house with a door, because something is put behind it later: the Amphitheater (cameos.py)
SPARE_DOORS = {("Grove", 2)}

# TMs come in a fixed order, weak and handy ones first, so the player keeps finding better ones as the world opens up.
TM_ORDER = [
    "HEADBUTT", "ROCK_SMASH", "DOUBLE_TEAM", "SWAGGER", "SNORE", "SLEEP_TALK", "REST", "DEFENSE_CURL", "MUD_SLAP",
    "DETECT", "ENDURE", "PROTECT", "FURY_CUTTER", "ATTRACT", "THIEF", "ROLLOUT", "SWIFT", "FIRE_PUNCH", "ICE_PUNCH",
    "THUNDERPUNCH", "ICY_WIND", "SWEET_SCENT", "SUNNY_DAY", "RAIN_DANCE", "SANDSTORM", "IRON_TAIL", "STEEL_WING",
    "DRAGONBREATH", "GIGA_DRAIN", "CURSE", "TOXIC", "NIGHTMARE", "DREAM_EATER", "ROAR", "PSYCH_UP", "DIG",
    "SLUDGE_BOMB", "SOLARBEAM", "SHADOW_BALL", "PSYCHIC_M", "THUNDER", "FIRE_BLAST", "BLIZZARD", "EARTHQUAKE",
    "ZAP_CANNON", "HIDDEN_POWER", "FRUSTRATION", "RETURN", "DYNAMICPUNCH", "HYPER_BEAM",
]
# What the other pickups are, by how far through the game the lane is (global lane counter).
PICKUPS = [
    ["POTION", "ANTIDOTE", "POKE_BALL", "PARLYZ_HEAL", "AWAKENING", "ETHER"],
    ["SUPER_POTION", "GREAT_BALL", "BURN_HEAL", "ICE_HEAL", "REVIVE", "ETHER", "REPEL"],
    ["HYPER_POTION", "ULTRA_BALL", "FULL_HEAL", "REVIVE", "MAX_REPEL", "ELIXER", "MAX_ETHER"],
]


def pickup(w, m, reserve=0, total_lanes=75):
    """Put one item ball in lane m: a TM on three lanes out of four (in TM_ORDER), else a consumable by progress.
    Uses its own random generator so the existing layout stays exactly as it was."""
    import random
    if len(m.objects) + reserve + 1 > 15:  # no room: trainers are added after this call, so they are counted in `reserve`
        return None
    rnd = random.Random("pickup:" + m.name)
    n = getattr(w, "pickups", 0)
    w.pickups = n + 1
    idx = n // 4 * 3 + n % 4
    if n % 4 != 3 and idx < len(TM_ORDER):
        item = "TM_" + TM_ORDER[idx]
    else:
        tier = min(2, n * 3 // total_lanes)
        item = rnd.choice(PICKUPS[tier])
    a, cw = m.a, m.cw
    taken = {(o["x"], o["y"]) for o in m.objects}
    cells = [(x, y) for y in range(5, 2 * m.h - 8, 2) for x in range(2 * a + 1, 2 * (a + cw) - 1)
             if (x, y) not in taken]
    if hasattr(m, "corridor"):
        cells = [(x, 2 * r + dy) for r in range(2, m.h - 3) for dy in (0, 1) for x in range(2 * m.corridor[r] + 1, 2 * (m.corridor[r] + cw) - 1)
                 if (x, 2 * r + dy) not in taken]
    gl = [cl for gd in open_pockets(m) for cl in gd["cells"] if cl not in taken]
    if gl:  # the ball is the reward for leaving the road: it lies in a pocket
        cells = gl
    x, y = rnd.choice(cells)
    flag = w.flag(f"EVENT_GEN_{m.const}_PICKUP")
    m.scripts.append(f"{m.name}Pickup:\n\titemball {item}\n")
    m.obj(x, y, "SPRITE_POKE_BALL", "SPRITEMOVEDATA_STILL", f"{m.name}Pickup", otype="OBJECTTYPE_ITEMBALL", flag=flag)
    return item


HIDDEN = [["ETHER", "ANTIDOTE", "REVIVE", "AWAKENING"], ["ETHER", "ELIXER", "REVIVE", "PP_UP"], ["MAX_ETHER", "ELIXER", "MAX_REVIVE", "PP_UP"]]
NPC_PALS = ["PAL_NPC_BROWN", "PAL_NPC_GREEN", "PAL_NPC_BLUE", "PAL_NPC_RED", "PAL_NPC_PINK"]


def people_sprites(g):
    """The overworld sprites a group's outdoor maps can show (its sprite list) that are people."""
    return [sp for sp in g.sprites if sp not in ("SPRITE_POKE_BALL", "SPRITE_ROCK", "SPRITE_BOULDER", "SPRITE_FRUIT_TREE")]


def fresh_line(w, tag, kind, lines):
    """The next line of the area's shuffled pool for `kind` (townies, hermits): no line is spoken twice before the pool is used up."""
    pools = w.__dict__.setdefault("line_pools", {})
    pool = pools.get((tag, kind))
    if not pool:
        pool = list(lines)
        random.Random(f"lines:{tag}:{kind}").shuffle(pool)
        pools[(tag, kind)] = pool
    return pool.pop()


def area_tag(m):
    return next(t for t in ("Tithe", "Grove", "Axiom", "Lotus", "Dis") if m.name.startswith(t))


def open_pockets(m):
    """The pockets off the road that are not spoken for: not the waystation's and not the one that hides the way elsewhere."""
    return [gd for gd in getattr(m, "glades", []) if gd.get("kind") != "hut" and not gd.get("secret") and gd["cells"]]


def furnish_lane(w, g, m, reserve, total_lanes=75):
    """The waystation behind the door of a road, and what the pockets off the road hold: every open pocket has an item ball in plain
    sight, one of them also a hidden item under the ground (a bg event, which costs no object) and a hermit who talks, if the lane
    has an object left.  No pocket is left empty and there are no other rooms.  Own random generator, seeded by the map name."""
    import random
    from .people import plain_npc
    R = random.Random("furnish:" + m.name)
    for door in getattr(m, "huts", []):  # the only house on a road is its waystation, a Pokecenter (areas/waystations.py)
        assert getattr(m, "way", False), (m.name, "a house on a road that is not a waystation")
        tag_ = area_tag(m)
        pool = HERMIT[tag_] + persona.HERMIT_MORE[tag_] + HERMIT_NEW[tag_]
        pokecenter_interior(g, f"{m.name}Pokecenter", door, m.landmark, [Text(fresh_line(w, tag_, "hermit", pool))])
        ref = list(getattr(door, "front", (door.x, door.y + 1)))  # turn.rotate moves it with the lane
        m.cell_refs = getattr(m, "cell_refs", []) + [ref]
        w.spawns.append((f"{tag_.upper()}_WAY{m.name[len(tag_) + 6:]}", m, ref))
    pockets = open_pockets(m)
    if not pockets:
        return
    w.hidden = getattr(w, "hidden", 0)
    tier = min(2, w.hidden * 3 // total_lanes)
    taken = {(o["x"], o["y"]) for o in m.objects}
    balls = {(o["x"], o["y"]) for o in m.objects if o.get("otype") == "OBJECTTYPE_ITEMBALL"}
    for i, gd in enumerate(pockets):
        cells = [cl for cl in gd["cells"] if cl not in taken]
        if not balls & set(gd["cells"]):  # a pocket the lane's own ball did not fall in gets one of its own
            assert cells and len(m.objects) + reserve + 1 <= 15, (m.name, "a pocket off the road would be left with nothing in it")
            x, y = R.choice(cells)
            cells.remove((x, y))
            taken.add((x, y))
            item = R.choice(PICKUPS[tier])
            flag = w.flag(f"EVENT_GEN_{m.const}_POCKET{i}")
            m.scripts.append(f"{m.name}Pocket{i}:\n\titemball {item}\n")
            m.obj(x, y, "SPRITE_POKE_BALL", "SPRITEMOVEDATA_STILL", f"{m.name}Pocket{i}", otype="OBJECTTYPE_ITEMBALL", flag=flag)
    cells = [cl for gd in pockets for cl in gd["cells"] if cl not in taken]
    if cells:
        x, y = R.choice(cells)
        cells.remove((x, y))
        item = R.choice(HIDDEN[tier])
        flag = w.flag(f"EVENT_GEN_{m.const}_HIDDEN")
        m.scripts.append(f"{m.name}Hidden:\n\thiddenitem {item}, {flag}\n")
        m.bg(x, y, "BGEVENT_ITEM", f"{m.name}Hidden")
        w.hidden += 1
    if len(m.objects) + reserve + 1 <= 15 and cells:
        x, y = R.choice(cells)
        tag = area_tag(m)
        sp = R.choice(people_sprites(g))
        queue = gift_queue(w)[tag]
        lane = int(m.name[len(tag) + 6:]) if m.name.startswith(tag + "Street") else 0
        if queue and queue[0][0] <= lane:  # a hermit with a present is due in this area: this pocket's hermit is him
            _, item, speech, after = queue.pop(0)
            gift_hermit(w, m, x, y, sp, R.choice(NPC_PALS), R.choice(["LEFT", "RIGHT", "UP", "DOWN"]), f"{m.name}GiftHermit", item, speech, after)
        else:
            plain_npc(m, x, y, sp, R.choice(NPC_PALS), R.choice(["LEFT", "RIGHT", "UP", "DOWN"]), f"{m.name}Hermit",
                      fresh_line(w, tag, "hermit", HERMIT[tag] + persona.HERMIT_MORE[tag] + HERMIT_NEW[tag]))


def gift_queue(w):
    """The gift hermits still to be placed, per area, in lane order (areas/wayfolk.py GIFT_HERMITS); emit.py checks that none is left over."""
    if not hasattr(w, "gift_hermits"):
        w.gift_hermits = {t: [] for t in ("Tithe", "Grove", "Axiom", "Lotus", "Dis")}
        for tag, lane, item, speech, after in GIFT_HERMITS:
            w.gift_hermits[tag].append((lane, item, speech, after))
        for q in w.gift_hermits.values():
            q.sort(key=lambda e: e[0])
    return w.gift_hermits


def gift_hermit(w, m, x, y, sprite, pal, face, label, item, speech, after):
    """A hermit in a glade who hands over one item (a charm or a stat item) without a fight, once."""
    flag = w.flag(f"EVENT_GEN_{m.const}_HGIFT")
    m.scripts.append(
        f"{label}:\n\tfaceplayer\n\topentext\n\tcheckevent {flag}\n\tiftrue .Done\n\twritetext {label}Text\n\twaitbutton\n"
        f"\tverbosegiveitem {item}\n\tiffalse .NoRoom\n\tsetevent {flag}\n"
        f".Done:\n\twritetext {label}AfterText\n\twaitbutton\n\tclosetext\n\tend\n\n"
        f".NoRoom:\n\twritetext {label}NoRoomText\n\twaitbutton\n\tclosetext\n\tend\n")
    m.scripts.append(Text(speech).emit(f"{label}Text"))
    m.scripts.append(Text(after).emit(f"{label}AfterText"))
    m.scripts.append(Text(utility_lines.line(m, "room")).emit(f"{label}NoRoomText"))
    m.obj(x, y, sprite, FACE[face], label, pal=pal)


def crowd(w, g, m, n=9, plaza_no=1):
    """Townsfolk for a plaza: n talkers on its free floor cells (from the front of the seeded list; cameos take from the end).  The first
    is the plaza's gift-giver (areas/wayfolk.py GIFT: a named stranger who hands over one item, once), the rest plain talkers."""
    import random
    from .people import plain_npc
    R = random.Random("crowd:" + m.name)
    tag = area_tag(m)
    if not hasattr(m, "npc_cells"):  # the box plaza of the Johto road has no seeded cell list
        return
    if debate_pair(m, g, tag, plaza_no):
        n -= 2  # the debaters are two of the plaza's talkers
    n = min(n, 15 - len(m.objects) - 3)  # three object slots stay free for the cameos
    lines = list(TOWNIE[tag]) + list(TOWNIE2[tag])
    # the recurring named people of this area who stand in this plaza (areas/persona.py) take the places after the gift-giver, always with
    # the same sprite and colours, so that the player knows them again; the other places get a line nobody has said yet in this area
    sprites = people_sprites(g)
    cast = persona.due(tag, plaza_no)[:max(0, n - 1)]
    for i, (x, y) in enumerate(m.npc_cells[:n]):
        sp = R.choice(sprites)
        pal = R.choice(NPC_PALS)
        face = R.choice(["LEFT", "RIGHT", "UP", "DOWN"])
        if i == 0:
            gi = (plaza_no - 1) % len(L3[tag].GIVER)  # one giver of his own for each of the seven plazas of an area
            giver(w, m, x, y, sp, pal, face, f"{m.name}Giver", L3[tag].GIVER[gi], GIFT_ITEMS[(plaza_no - 1) % len(GIFT_ITEMS)], L3[tag].GIVER_AFTER[gi])
        elif cast:
            k, name, line = cast.pop(0)
            plain_npc(m, x, y, sprites[(k * 5 + 2) % len(sprites)], NPC_PALS[(k * 3 + 1) % len(NPC_PALS)], face, f"{m.name}Persona{k}",
                      f"{name}: {line}")
        else:
            plain_npc(m, x, y, sp, pal, face, f"{m.name}Townie{i}", fresh_line(w, tag, "townie", lines))
    m.npc_cells = m.npc_cells[n:]


def debate_pair(m, g, tag, plaza_no):
    """Two townsfolk who stand side by side facing each other and argue (areas/debates.py: seven pairs per area, the plaza number picks one)."""
    import random
    from .debates import DEBATES
    from .people import plain_npc
    if 15 - len(m.objects) - 3 < 5:
        return False
    cells = set(m.npc_cells)
    pair = next(((x, y) for (x, y) in m.npc_cells if (x + 1, y) in cells), None)
    if not pair:
        return False
    x, y = pair
    R = random.Random("debate:" + m.name)
    left, right = DEBATES[tag][(plaza_no - 1) % len(DEBATES[tag])]
    for (cx, cy, face, text, tail) in ((x, y, "RIGHT", left, "A"), (x + 1, y, "LEFT", right, "B")):
        plain_npc(m, cx, cy, R.choice(people_sprites(g)), R.choice(NPC_PALS), face, f"{m.name}Debate{tail}", text)
    m.npc_cells = [c for c in m.npc_cells if c not in ((x, y), (x + 1, y))]
    return True


def giver(w, m, x, y, sprite, pal, face, label, gift, item, after):
    """A stranger who introduces himself with a name built like a Pokemon's (a pun and what it is made of) and gives one item, once."""
    name, etym, offer = gift
    flag = w.flag(f"EVENT_GEN_{m.const}_GIFT")
    m.scripts.append(
        f"{label}:\n\tfaceplayer\n\topentext\n\tcheckevent {flag}\n\tiftrue .Done\n\twritetext {label}Text\n\twaitbutton\n"
        f"\tverbosegiveitem {item}\n\tiffalse .NoRoom\n\tsetevent {flag}\n"
        f".Done:\n\twritetext {label}AfterText\n\twaitbutton\n\tclosetext\n\tend\n\n"
        f".NoRoom:\n\twritetext {label}NoRoomText\n\twaitbutton\n\tclosetext\n\tend\n")
    m.scripts.append(Text(f"I'm {name}. {etym} {offer}").emit(f"{label}Text"))
    m.scripts.append(Text(after).emit(f"{label}AfterText"))
    m.scripts.append(Text(utility_lines.line(m, "room")).emit(f"{label}NoRoomText"))
    m.obj(x, y, sprite, FACE[face], label, pal=pal)


def make_plaza(g, name, kit, rng, *, index=0, width=None, grand=None, **kw):
    """The street town of the area tilesets (town.py); the old box plaza for the vanilla tilesets (the Johto road)."""
    if kit.extra.get("scn"):
        return plaza2(g, name, kit, rng, index=index, grand=grand, **kw)
    kw.pop("open_doors", None)
    kw.pop("ports", None)
    return plaza(g, name, kit, rng, width=width or 13, **kw)


def pick(lst, i):
    return Text(lst[i % len(lst)]) if lst else None


def town(w, g, tag, n, p, doors, kit, landmark, spawn_const, mart_items, texts, martconst, reminders=None, boutique=None):
    """Pokecenter, Mart and house interiors for plaza p (doors from layout.plaza). texts: dict of lists.
    reminders: optional (pokecenter text, mart text) that replace the random picks, used for the rules reminders."""
    w.spawns.append((spawn_const, p, *p.spawn_cell))
    w.marts.append((martconst, f"Mart{tag}{n}", mart_items))
    # no line is spoken twice in an area before its pool is used up (the old pools of aN_text.py plus the new people of lines3_<area>.py)
    new = L3[tag]
    cpool, mpool, hpool = texts.get("center", []) + new.INTERIOR_CENTER, texts.get("mart", []) + new.INTERIOR_MART, texts.get("house", []) + new.INTERIOR_HOUSE + lines4_homes.RESIDENT[tag] + lines4_homes.KIN[tag]
    center = [Text(fresh_line(w, tag, "in_center", cpool))]
    if reminders:
        center = [Text(reminders[0])]
    pokecenter_interior(g, f"{tag}Pokecenter{n}", doors["center"], landmark, [t for t in center if t])
    mart = [Text(fresh_line(w, tag, "in_mart", mpool))]
    if reminders:
        mart = [Text(reminders[1])]
    mart_interior(g, f"{tag}Mart{n}", doors["mart"], landmark, martconst, [t for t in mart if t])
    # the only houses with a door are the ones with something behind it: the shop, and one kept for the Amphitheater (cameos.py)
    w.__dict__.setdefault("spare_doors", {})
    open_ = list(doors["houses"])
    if boutique:
        w.marts.append((f"{martconst}B", f"Mart{tag}{n}Boutique", boutique["items"]))
        boutique_interior(g, f"{tag}Boutique{n}", open_.pop(), landmark, f"{martconst}B", boutique["greet"],
                          [Text(fresh_line(w, tag, "in_house", hpool))])
    for hd in open_:
        w.spare_doors[(tag, n)] = hd
    fronts.voices(w, p, lambda: fresh_line(w, tag, "in_house", hpool),
                  parish=new.PARISH if getattr(p, "grand", None) == "cathedral" else None)
    crowd(w, g, p, plaza_no=n)


def boss_party(roster, rng, boss, theme):
    return make_party(roster, rng, boss.level, boss.size, boss.theme or theme)


def turn_plan(w, act):
    """{lane index: 'E' or 'W'}: the lanes of this act that run sideways (alpha 3.2 point 19, widened in 3.3 after 'the map always goes north').
    Runs of one to three lanes in the same direction, each followed by at least one vertical lane, about half the lanes of an act.  Never the first
    lane (it carries the gate), never the lane of a hidden portal (Purgatorio, the Undercroft), and a run never reaches over a mid-act plaza.
    East and west alternate through the world, so a road that went east in one act comes back west in the next."""
    if act.lanes < 3 or not act.kit.extra.get("scn"):
        return {}
    gone = set()
    if act.rift:
        gone.add(act.lanes - 1)
    if act.tag == "Axiom" and not act.rift:
        gone.add(act.lanes - 2)
    R = random.Random("turn:" + act.tag + str(getattr(w, "turn_count", 0)) + str(act.lanes))
    plan = {}
    i = 1
    while i < act.lanes:
        if i in gone or R.random() > 0.72:
            i += 1
            continue
        n = R.choice((1, 2, 2, 3))
        d = "EW"[getattr(w, "turn_count", 0) % 2]
        w.turn_count = getattr(w, "turn_count", 0) + 1
        j = i
        while j < act.lanes and j - i < n and j not in gone and not (j > i and act.split and j == act.split):
            plan[j] = d
            j += 1
        i = j + 1  # a vertical lane after every run
    if not plan:  # every act with lanes enough has at least one
        ok = [i for i in range(1, act.lanes) if i not in gone]
        if ok:
            plan[R.choice(ok)] = "EW"[getattr(w, "turn_count", 0) % 2]
            w.turn_count = getattr(w, "turn_count", 0) + 1
    return plan


def turned_run(w, g, rng, act, below, lanes_no, trainers, direction, swung=0):
    """A run of lanes (lanes_no: their numbers, trainers: their fighter counts) that all run east ('E') or west ('W'), with a bend map before the
    first and one after the last that join it to the vertical road.  Returns ([(lane, trainer slots)], the last bend), all connected."""
    from . import counts
    kit, tag = act.kit, act.tag
    k = 1 if direction == "E" else 3
    cw, W, BH = 3, counts.STREET_W, 14
    east = direction == "E"
    lane_side_in = "W" if east else "E"
    first = lanes_no[0]
    R = random.Random("turnlane:" + f"{tag}Street{first}")
    # the bend before: the road comes up from below on the column the previous map ends on and turns to the lane's side
    a1 = max(1, min(W - cw - 1, turn.edges_of(below)[1][1]))
    b1 = turn.bend(g, f"{tag}BendA{first}", kit, kind="R" if east else "L", a=a1, r_t=R.randint(2, 4), landmark=act.landmark,
                   music=act.music, cw=cw, pal=act.pal)
    furnish_lane(w, g, b1, reserve=0)
    turn.rotate(b1, [], kit, 0, R)
    turn.join(below, b1)
    prev, out = b1, []
    for no, trs in zip(lanes_no, trainers):
        # the lane, built like any other and then turned: its entry (west for an eastbound lane) meets the exit row of the map before it
        name = f"{tag}Street{no}"
        rows = trs - trs // 3
        H = rows * counts.GAP + 7
        a_lane = turn.arg_for(lane_side_in, prev.exit[1], cw, W, H, k)
        m, s = trail(g, name, kit, rng, trainers=trs, landmark=act.landmark, a=a_lane, music=act.music, neck=0, gate=None, w=w,
                     pal=act.pal, raw=True, rot=(k + swung) % 4)
        m.entry, m.exit = ("S", m.a), ("N", m.a_out)
        pickup(w, m, reserve=len(s))
        furnish_lane(w, g, m, reserve=len(s))
        turn.rotate(m, s, kit, k, R)
        assert m.entry[0] == lane_side_in, (name, m.entry)
        turn.join(prev, m)
        out.append((m, s))
        prev = m
    # the bend after: from the last lane's far side back to the vertical road
    k2 = 1 if east else 3
    a2 = turn.arg_for("W" if east else "E", prev.exit[1], cw, W, BH, k2)
    b2 = turn.bend(g, f"{tag}BendB{lanes_no[-1]}", kit, kind="L" if east else "R", a=a2, r_t=R.randint(2, 4), landmark=act.landmark,
                   music=act.music, cw=cw, pal=act.pal)
    furnish_lane(w, g, b2, reserve=0)
    turn.rotate(b2, [], kit, k2, R)
    assert b2.exit[0] == "N", (b2.name, b2.exit)
    turn.join(prev, b2)
    return [(b1, [])] + out + [(b2, [])], out, b2


def build_act(w, g, rng, roster, act, prev, plaza_no, lane_no, area_theme, stocks):
    """Builds act.lanes lanes north of `prev` (a plaza), a mid-act plaza after act.split lanes if asked, then the
    final plaza with its interiors and boss room. stocks: Mart item lists, one per plaza built here.
    Returns (lanes, plaza, doors, boss_info, next lane number, next plaza number)."""
    kit, tag = act.kit, act.tag
    lanes = []
    stocks = list(stocks)
    turns = turn_plan(w, act)
    hollow = hollows.lanes_for(act, turns)  # lanes that hide a hollow behind a gap in the tree line (areas/hollows.py)

    # One stretch runs from a square to the next.  It is drawn heading north from a stand-in for the square it leaves, then swung
    # to its own heading and joined at both ends (turn.swing).  plaza_no - 2 is the number of the stretch.
    def open_stretch(square):
        way = turn.heading(tag, plaza_no - 2)
        col = square.a_out
        return way, square, turn.Start(col), []

    def close_stretch(square):
        """Swings the stretch and joins it on to `square`."""
        if chain:
            turn.swing(chain, kit, way)
            turn.join(left, chain[0][0])
            turn.join(chain[-1][0], square)
        else:
            turn.join(left, square)

    way, left, below, chain = open_stretch(prev)
    i = 0
    while i < act.lanes:
        if i in turns:  # a run of lanes that all go the same way sideways
            run = [i]
            while run[-1] + 1 in turns and turns[run[-1] + 1] == turns[i] and not (act.split and run[-1] + 1 == act.split):
                run.append(run[-1] + 1)
            trs = [act.trainers[j] if isinstance(act.trainers, (list, tuple)) else act.trainers for j in run]
            maps, out, below = turned_run(w, g, rng, act, below, [lane_no + n for n in range(len(run))], trs, turns[i],
                                          swung=turn.QUARTERS[way])
            chain += maps
            lanes += out
            lane_no += len(run)
            i_last = run[-1]
        else:
            first = i == 0
            gate = act.gate if first else None
            tr = act.trainers[i] if isinstance(act.trainers, (list, tuple)) else act.trainers
            swung = turn.QUARTERS[way]
            if kit.extra.get("scn"):
                m, s = trail(g, f"{tag}Street{lane_no}", kit, rng, trainers=tr, landmark=act.landmark, a=turn.edges_of(below)[1][1],
                             music=act.music, neck=2 if gate else 0, gate=gate, w=w, pal=act.pal,
                             rift=bool(act.rift) and i == act.lanes - 1,
                             vault=(tag == "Axiom" and not act.rift and i == act.lanes - 2 and not hasattr(w, "vault_door")),
                             hollow=i in hollow, raw=bool(swung), rot=swung)
            else:
                la = rng.choice((1, 2, 3, 4))  # the road drifts sideways from lane to lane, so it winds instead of running straight north
                m, s = lane(g, f"{tag}Street{lane_no}", kit, rng, trainers=tr, landmark=act.landmark, a=la, right=6 - la,
                            music=act.music, neck=2 if gate else 0, gate=gate, w=w, pal=act.pal)
            if getattr(m, "hollow_door", None) is not None:
                hollows.register(w, act, i, hollow[i], m)
            if getattr(m, "vault_door", None) is not None:
                w.vault_door = m.vault_door  # the hidden portal to the Undercroft (areas/vault.py), found in a glade
            pickup(w, m, reserve=len(s))
            furnish_lane(w, g, m, reserve=len(s))
            turn.join(below, m)
            chain.append((m, s))
            lanes.append((m, s))
            below = m
            lane_no += 1
            i_last = i
        if act.split and i_last + 1 == act.split:
            nh = act.split_houses + (1 if act.boutique is not None else 0)
            ports = (turn.OPP[way], turn.heading(tag, plaza_no - 1))
            pm, dm = make_plaza(g, f"{tag}Plaza{plaza_no}", kit, rng, landmark=act.landmark, music=act.music,
                                houses=nh, width=max(act.plaza_width, 2 * (2 + nh) + 9), pal=act.pal, index=plaza_no,
                                open_doors=(act.boutique is not None) + ((tag, plaza_no) in SPARE_DOORS), ports=ports)
            close_stretch(pm)
            town(w, g, tag, plaza_no, pm, dm, kit, act.landmark, f"{tag.upper()}_{plaza_no}", stocks.pop(0), act.texts,
                 f"{tag.upper()}_{plaza_no}", boutique=shops.spec(tag, act.boutique) if act.boutique is not None else None)
            plaza_no += 1
            way, left, below, chain = open_stretch(pm)
        i = i_last + 1
    ports = (turn.OPP[way], turn.heading(tag, plaza_no - 1))
    p, doors = make_plaza(g, f"{tag}Plaza{plaza_no}", kit, rng, landmark=act.landmark, music=act.music,
                          houses=act.houses, extra=1 if act.boss else 0, width=act.plaza_width, pal=act.pal,
                          index=plaza_no, grand=act.grand, ports=ports)
    close_stretch(p)
    if act.rift:
        # the way into Purgatorio is the hidden portal in a glade of the last lane before the plaza, not a door in the town
        hidden = lanes[-1][0]
        door = hidden.rift_door
        short = "A" + g.key[-1]
        flag = flag_once(w, f"EVENT_PURG_OPEN_{short}")
        hidden.coords.append((door.x, door.y + 1, -1, f"{hidden.name}PurgFlagScript"))
        hidden.scripts.append(f"{hidden.name}PurgFlagScript:\n\tsetevent {flag}\n\tend\n")
        if not hasattr(w, "purg_doors"):
            w.purg_doors = {}
        w.purg_doors[short] = door
    town(w, g, tag, plaza_no, p, doors, kit, act.landmark, f"{tag.upper()}_{plaza_no}", stocks.pop(0), act.texts,
         f"{tag.upper()}_{plaza_no}")
    plaza_no += 1
    info = None
    if act.boss:
        b = act.boss
        party = boss_party(roster, rng, b, area_theme)
        boss = dict(cls=b.cls, sprite=b.sprite, pal=b.pal, name=b.name, party=party, seen=Text(b.seen),
                    beaten=Text(b.beaten), after=Text(b.after))
        door = doors["extra"][0]
        if b.climb:
            from . import purg
            door = purg.climb(g, w, roster, door, b.landmark or act.landmark, "MUSIC_HC_DIS")
        room, exits = boss_room(g, w, b.room, door, b.landmark or act.landmark, b.music, b.template,
                                boss, item=b.item, open_exit=b.open_exit, story=b.story, kit=kit)
        info = (room, boss, exits)
    return lanes, p, doors, info, lane_no, plaza_no


def start_plaza(w, g, rng, kit, tag, landmark, music, texts, stock, entry_doors, gate_name, gate_text, pal="PALETTE_DAY"):
    """First plaza of an area (south side closed), reached through a gate house from the unlinked doors
    `entry_doors` of the previous area's last boss room. Returns the plaza."""
    p, d = make_plaza(g, f"{tag}Plaza1", kit, rng, landmark=landmark, music=music, houses=1, south="gate", pal=pal, index=1,
                      ports=("S", turn.heading(tag, 0)))
    gatehouse(g, gate_name, entry_doors, d["south"], landmark, music, [Text(gate_text)])
    town(w, g, tag, 1, p, d, kit, landmark, f"{tag.upper()}_1", stock, texts, f"{tag.upper()}_1")
    return p


class AreaCfg:
    """Everything that makes one area different. Acts are built three at a time: boss1 gives the key item for
    the gate of act 2, boss2 the one for the gate of act 3, boss3 ends the area."""

    def __init__(self, key, tag, spec, kit, pal, landmarks, music, texts, tiers, bosses, gates, splits,
                 gate_name, gate_text, stock_ix=(0, 0, 1, 1, 2, 2, 2), lanes=(5, 5, 5), trainers=(13, 13, 13),
                 split_houses=(1, 1, 1), purg=True):
        self.split_houses = split_houses
        self.purg = purg  # the end plaza of act 2 gets a door into PURGATORIO
        self.trainers = trainers  # per act: one number for every lane, or a list with one number per lane
        self.key, self.tag, self.spec, self.kit, self.pal = key, tag, spec, kit, pal
        self.landmarks, self.music, self.texts, self.tiers = landmarks, music, texts, tiers
        self.bosses, self.gates, self.splits = bosses, gates, splits
        self.gate_name, self.gate_text, self.stock_ix, self.lanes = gate_name, gate_text, stock_ix, lanes


def build_area(w, roster, rng, cfg, entry_doors):
    """Builds a whole area behind entry_doors (unlinked exit warps of the previous area's last boss room).
    Returns (group, exits of the last boss room, if it was built with open_exit)."""
    from .populate import populate
    spec = cfg.spec
    g = w.group(cfg.key, spec.sprites)
    g.hub = getattr(spec, "hub", {})
    w.pools[spec.pool] = dict(seen=spec.T.SEEN, beaten=spec.T.BEATEN, after=spec.T.AFTER)
    lms = []
    for const, x, y, name in cfg.landmarks:
        w.landmarks.append((const, x, y, name))
        lms.append("LANDMARK_" + const)
    items = [cfg.tiers[i] for i in cfg.stock_ix]
    p1 = start_plaza(w, g, rng, cfg.kit, cfg.tag, lms[0], cfg.music, cfg.texts, items[0], entry_doors,
                     cfg.gate_name, cfg.gate_text, pal=cfg.pal)
    acts = []
    for k in range(3):
        acts.append(ActSpec(cfg.tag, cfg.lanes[k], cfg.kit, lms[k], cfg.music, trainers=cfg.trainers[k], boutique=k,
                            boss=cfg.bosses[k], texts=cfg.texts, split=cfg.splits[k], gate=cfg.gates[k], pal=cfg.pal,
                            plaza_width=15 if (k == 1 and cfg.purg) else 13, rift=(k == 1 and cfg.purg),
                            split_houses=cfg.split_houses[k]))
    for k, act in enumerate(acts):
        act.index, act.spec = k, spec
    all_lanes = []
    prev, lane_no, plaza_no = p1, 1, 2
    exits = []
    for k, act in enumerate(acts):
        lanes, prev, doors, info, lane_no, plaza_no = build_act(
            w, g, rng, roster, act, prev, plaza_no, lane_no, spec.theme, items[2 * k + 1:2 * k + 3])
        all_lanes += lanes
        exits = info[2]
    total = sum(len(s) for _, s in all_lanes)
    done = 0
    for m, s in all_lanes:
        n = len(s)
        populate(w, m, s, spec, rng, roster, done / total, (done + n) / total)
        done += n
    return g, exits
