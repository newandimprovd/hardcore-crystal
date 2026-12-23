"""People who look alive: some townspeople walk or turn on the spot, and only where that can never block the player.

The shares follow the Coral and Crystal towns (docs/CORAL_STUDY.md), where 40 to 60 of every 100 people do something other than face one way.
Only the idle townspeople (scripts Persona and Townie) are touched. Debaters already face each other, and quest givers, duelists, key bearers
and rivals stay where the player expects them. A walker is accepted only if the whole square it may roam can be treated as a wall without
cutting any other walkable cell off from the doors and exits. Accepted squares stay walls for the next test, so walkers cannot gang up."""
import random
import re
from collections import deque

from areamodel import WALKABLE, WARPTILE, tileset_collision

WHO = re.compile(r"(Persona|Townie)\d+$")
TRY_WALK = 0.45  # share of idle townspeople offered a walk, fewer get one because narrow spots are refused
TURN = 0.20  # share of the rest that turns on the spot
STYLES = (("SPRITEMOVEDATA_WANDER", (1, 1)), ("SPRITEMOVEDATA_WALK_LEFT_RIGHT", (1, 0)), ("SPRITEMOVEDATA_WALK_UP_DOWN", (0, 1)))


def grid(m):
    coll = tileset_collision(m.tileset.lower().replace("tileset_", ""))
    cells = {}
    for y in range(2 * m.h):
        for x in range(2 * m.w):
            cells[(x, y)] = coll[m.blocks[(y // 2) * m.w + x // 2]][(y % 2) * 2 + x % 2]
    return cells


def near(p):
    x, y = p
    return [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]


def reach(floor, start):
    seen = {p for p in start if p in floor}
    q = deque(seen)
    while q:
        for n in near(q.popleft()):
            if n in floor and n not in seen:
                seen.add(n)
                q.append(n)
    return seen


def entries(m, cells):
    """Cells the player comes in by: beside every warp and along every connected edge."""
    out = set()
    for w in m.warps:
        out.update(near((w.x, w.y)))
        out.add((w.x, w.y))
    for d in m.connections:
        xs, ys = range(2 * m.w), range(2 * m.h)
        if d == "north":
            out.update((x, 0) for x in xs)
        elif d == "south":
            out.update((x, 2 * m.h - 1) for x in xs)
        elif d == "west":
            out.update((0, y) for y in ys)
        else:
            out.update((2 * m.w - 1, y) for y in ys)
    return out


def enliven(m):
    cells = grid(m)
    people = {(o["x"], o["y"]) for o in m.objects}
    triggers = {(c[0], c[1]) for c in m.coords} | {(w.x, w.y) for w in m.warps}
    floor = {p for p, c in cells.items() if c in WALKABLE or c in WARPTILE} - people
    start = entries(m, cells)
    open_cells = reach(floor, start)
    rng = random.Random("life-" + m.name)  # its own source, so nothing else in the world moves
    walkers = turners = 0
    for o in m.objects:
        if o["otype"] != "OBJECTTYPE_SCRIPT" or not WHO.search(o["script"]) or not o["move"].startswith("SPRITEMOVEDATA_STANDING_"):
            continue
        roll, turn = rng.random(), rng.random()
        if roll < TRY_WALK:
            here = (o["x"], o["y"])
            for move, (rx, ry) in rng.sample(STYLES, len(STYLES)):
                area = {(here[0] + dx, here[1] + dy) for dx in range(-rx, rx + 1) for dy in range(-ry, ry + 1)}
                rest = area - {here}
                if not all(p in open_cells and cells[p] in WALKABLE for p in rest):
                    continue  # a wall, a door, another person or the map edge inside the square
                if any(q in triggers for p in area for q in [p] + near(p)):
                    continue  # never at a door or on a scripted tile
                left = floor - area
                if reach(left, start) != open_cells - area:
                    continue  # this square is the only way somewhere
                floor, open_cells = left, open_cells - area
                o["move"], o["rad"] = move, (rx, ry)
                walkers += 1
                break
            if o["rad"] != (0, 0):
                continue
        if turn < TURN:
            o["move"] = "SPRITEMOVEDATA_SPINRANDOM_SLOW"
            turners += 1
    return walkers, turners


def apply(w):
    walk = turn = 0
    for _, m in w.all_maps():
        if m.env != "TOWN":
            continue
        a, b = enliven(m)
        walk, turn = walk + a, turn + b
    print(f"town life: {walk} walk, {turn} turn on the spot")
