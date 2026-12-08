"""Waystations (alpha 3.4): a Pokecenter in a glade of a street, so a stretch of road between two plazas is cut by a place to heal.

The map audit (tools/hardcore/map_metrics.py, docs/MAP_DESIGN_NOTES.md section "Audit against Crystal, Emerald and HeartGold/SoulSilver") found a
median of 14 forced fights between two towns where Crystal has 6.  The 500 mandatory kills stay where they are; what changes is where the player can
heal.  The 15 streets of an area lie in six stretches between its seven plazas (STRETCHES) and every stretch gets one waystation: the first street of
the stretch whose glade has room for a house and that is not turned (areas/turn.py cannot turn a house front), so a few stretches have none.
It is the glade hut of the street (areas/trail.py forces one on that lane) with a Pokecenter room behind the door instead of the hermit's room; the
nurse charges like every nurse outside Cherrygrove (engine/hardcore/nurse.asm) and the door is a respawn point."""
import re

STRETCHES = ((1, 2, 3), (4, 5), (6, 7), (8, 9, 10), (11, 12, 13), (14, 15))


def stretch_of(name):
    """(area tag, stretch number) of a street map name such as GroveStreet9, or None for any other map."""
    m = re.fullmatch(r"(Tithe|Grove|Axiom|Lotus|Dis)Street(\d+)", name)
    if not m:
        return None
    no = int(m.group(2))
    for i, st in enumerate(STRETCHES):
        if no in st:
            return m.group(1), i
    return None


def way_wanted(w, name):
    """True while the stretch of this street has no waystation yet."""
    key = stretch_of(name)
    return key is not None and w is not None and key not in getattr(w, "way_done", set())


def way_mark(w, name):
    w.way_done = getattr(w, "way_done", set()) | {stretch_of(name)}
