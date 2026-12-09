"""Roadside homes (alpha 3.4, map audit): a Crystal route has two doors on average, ours had 0.3.  Most of the glade houses of the streets are now somebody's home
instead of a gift giving hermit's room: one resident, sometimes a second person, who only talk.  The lines are drawn from shuffled pools per area (builder.fresh_line),
so none is spoken twice in an area before the pool is used up (areas/lines4_homes.py)."""
import random

from .layout import FACE, MapDef, blk, hub
from .text import Text

HOME_SHARE = 0.6  # of the glade houses that are not waystations; the rest stay hermit rooms with a gift (areas/huts.py)
SECOND_SHARE = 0.4  # of the homes that have a second person in them


def is_home(name):
    return random.Random("home:" + name).random() < HOME_SHARE


def has_second(name):
    return random.Random("homeof2:" + name).random() < SECOND_SHARE


def home_interior(g, name, outer_warp, landmark, people):
    """people: [(speech, sprite, palette)], one or two.  The same 4 by 4 room as a house."""
    m = MapDef(g.key, name, 4, 4, "TILESET_HOUSE", "INDOOR", landmark, "MUSIC_VIOLET_CITY", pal="PALETTE_DAY")
    m.blocks = bytearray(blk("maps/House1.blk"))
    w1, w2 = m.warp(2, 7), m.warp(3, 7)
    outer_warp.dest = w1
    w1.dest = outer_warp
    w2.dest = outer_warp
    spots = [(2, 3, "DOWN"), (5, 5, "LEFT")]
    m.object_consts = [f"NPC{i}" for i in range(len(people))]
    for i, (speech, sp, pal) in enumerate(people):
        x, y, f = spots[i]
        m.scripts.append(f"{name}Npc{i}Script:\n\tjumptextfaceplayer {name}Npc{i}Text\n")
        m.scripts.append(Text(speech).emit(f"{name}Npc{i}Text"))
        m.obj(x, y, sp, FACE[f], f"{name}Npc{i}Script", pal=pal)
    g.add(m)
    return m
