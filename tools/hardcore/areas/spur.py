"""Side paths (alpha 3.5, playtest point 22: "maps seldom branch off to an eastern or western exit").

A street used to be a corridor with closed glades beside it.  Now about every second street of an area has a side exit as well: a two block gap in the
tree line or the building row (trail.pick_fork carves it, in the frame the lane is built in; turn.rotate turns it with the lane), which is a map edge, so the
player walks off the road to the east or west (north or south on a lane that runs sideways) into a small map of its own: a path, a sign at the mouth, a
glade with an item ball, a hidden item and sometimes a house with somebody in it (a hermit's room or a home).

  * Nothing in a side path is a fight and none of them joins the road again, so no side path skips a trainer and the kill count does not move.
  * The side path is built in the frame of an eastbound exit (opening on its west edge) and turned by turn.rotate to face the street.
  * Its reward is a vitamin, PP Up or a rarer item by the area, never a TM: those lie on the road, and a player who explores gets more, not different.
"""
import random

from . import turn
from .layout import reach
from .model import MapDef
from .people import ball, sign
from .trail import glade, landscape
from .lines5_spurs import SIGNS

TAGS = ("Tithe", "Grove", "Axiom", "Lotus", "Dis")
SW, SH = 15, 11  # blocks, in the frame of an exit on the west edge
SPUR_ITEMS = [
    ["PP_UP", "HP_UP", "PROTEIN", "IRON", "CARBOS", "CALCIUM"],
    ["PP_UP", "HP_UP", "PROTEIN", "IRON", "CARBOS", "CALCIUM", "MAX_ETHER"],
    ["PP_UP", "MAX_ELIXER", "MAX_REVIVE", "HP_UP", "PROTEIN", "CALCIUM"],
    ["PP_UP", "MAX_ELIXER", "MAX_REVIVE", "NUGGET", "STAR_PIECE"],
    ["PP_UP", "MAX_ELIXER", "MAX_REVIVE", "BIG_PEARL", "NUGGET", "STAR_PIECE"],
]
# the quarter turns that take a west-edge opening to the side facing the street's side exit
K_FOR = {"E": 0, "S": 1, "W": 2, "N": 3}


def wanted(w, tag, no, rift=False, vault=False, hollow=False, gate=False):
    """Does street `no` of area `tag` get a side exit?  At most one lane in two (the lane after a side exit has none), at most eight an area (the area's deck of
    signs), never the lane with the gate, a hidden portal or a hollow: those have their own secret."""
    if rift or vault or hollow or gate or no < 2:
        return False
    last = getattr(w, "fork_last", {})
    return no - last.get(tag, -9) >= 2 and getattr(w, "fork_n", {}).get(tag, 0) < 8


def build(w, g, street, tag, no, kit, line, furnish):
    """The side path behind the side exit of `street` (street.fork = (side, block position along that side), in the street's final frame).
    line(kind, pool) draws the next line of a deck, furnish(w, g, m, reserve) is builder.furnish_lane.  Returns the new map."""
    side, pos = street.fork
    k = K_FOR[side]
    name = f"{tag}Spur{no}"
    R = random.Random("spur:" + name)
    S = kit.extra["scn"]
    style = kit.extra["style"]
    m = MapDef(g.key, name, SW, SH, kit.tileset, "ROUTE", street.landmark, street.music, border=kit.extra["border"], pal=street.pal)
    base = S["tree"] if style == "wild" else None
    for y in range(SH):
        for x in range(SW):
            m.set(x, y, base if base is not None else R.choice(kit.wall))
    sp = R.randint(3, SH - 5)  # the opening: block rows sp and sp+1 on the west edge
    lim = R.randint(3, 5)  # the block that is the mouth of the glade
    carved = set()
    for y in (sp, sp + 1):
        for x in range(0, lim):
            m.set(x, y, R.choice(kit.floor))
            carved.add((x, y))
    h = R.choice((5, 6, 7))
    mr = R.choice((sp, sp + 1))
    r0 = R.randint(max(1, mr - h + 1), min(mr, SH - 1 - h))  # a glade of h block rows that holds the row of the mouth
    r1 = r0 + h - 1
    assert r0 <= mr <= r1 <= SH - 2, (name, r0, r1, mr)
    x0, x1 = lim + 1, SW - 2
    spot = ("R", x0, x1, r0, r1, mr, lim)
    hut = R.random() < 0.55 and (x1 - x0 + 1) >= 3
    gl = glade(m, kit, S, R, spot, force_kind="hut" if hut else None, rot=k)
    m.glades = [gl]
    for y in range(r0, r1 + 1):
        for x in range(x0, x1 + 1):
            carved.add((x, y))
    carved.add(gl["mouth"])
    protect = {(x + dx, y + dy) for (x, y) in carved for dx in (-1, 0, 1) for dy in (-1, 0, 1)} | carved
    landscape(m, kit, S, R, base, protect)
    m.cw = 2
    m.entry = m.exit = ("W", sp)
    from .turn import cell_of
    r = reach(m, kit, cell_of("W", sp, 2, SW, SH))
    gl["cells"] = [c for c in gl["cells"] if c in r]
    assert gl["cells"], (name, "no reachable ground in the glade")
    # the sign at the mouth of the path: on the block above the corridor, read from the path below it
    sx = R.randint(1, max(1, lim - 2))
    sign(m, 2 * sx + 1, 2 * sp - 1, f"{name}Sign", line("spursign", SIGNS[tag]))
    # the reward: an item ball on the far side of the glade
    far = sorted(gl["cells"], key=lambda c: -abs(c[0] - 2 * lim) + R.random())
    bx, by = R.choice(far[:8])
    tier = TAGS.index(tag)
    ball(w, m, bx, by, R.choice(SPUR_ITEMS[tier]), "Spur")
    gl["cells"] = [c for c in gl["cells"] if c != (bx, by)]
    furnish(w, g, m, 1)  # a hidden item, a hermit and the house, as in any glade
    g.add(m)
    turn.rotate(m, [], kit, k, R)
    ss, ps = m.entry
    assert ss == turn.OPP[side], (name, side, ss)
    off = pos - ps
    street.connect(turn.CONN[side], m, off)
    m.connect(turn.CONN[ss], street, -off)
    m.spur_of = street.name
    w.fork_last = {**getattr(w, "fork_last", {}), tag: no}
    w.fork_n = {**getattr(w, "fork_n", {}), tag: getattr(w, "fork_n", {}).get(tag, 0) + 1}
    return m
