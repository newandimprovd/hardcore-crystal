"""Winding trails: the forced-fight corridor of a lane drawn like an old-school route instead of a straight pipe.

Techniques taken from the Game Boy era route maps (Routes 29, 30, 31, 32, 38 of Crystal, the Viridian Forest and Mt. Moon mazes):
  * S-bends: the corridor drifts one block sideways per row for a few rows, then runs straight (a stagger, never a long diagonal).
  * wide/narrow rhythm: three blocks of corridor while the trainers watch it, a breather clearing near the exit where nobody does.
  * the walls are a landscape, not a box: a dense tree line or building row along the corridor with lakes, groves, gardens and
    meadows set into it, each reached through a one block mouth and a dead end, so a detour never skips a fight.
  * what a glade holds is the reward for leaving the road: the lane's item ball, a hidden item, a hermit who talks.
  * every glade is different (pond, orchard, garden, meadow) and sits on a different side and height in every lane.

Contract with the rest of the generator (see layout.lane, which this replaces for the area tilesets): the corridor is `cw` blocks wide in
every row, trainers stand on its edge cells so their sight line crosses all of it, the bottom `neck` rows are a one block neck with the item
gate, and the map records m.a (corridor column at the bottom edge), m.a_out (at the top edge) and m.cw for chain().  Layout choices come from
a random source of their own (seeded by the map name), so the parties and flags of the rest of the world stay where they were."""
import random

from . import counts
from . import handmade
from .layout import Slot, autotile, gate_objects, reach
from .model import MapDef
from .waystations import way_mark, way_wanted

ROW0 = 5  # first block row (from the top) of trainers; rows above it are the breather
KINDS_WILD = ["pond", "orchard", "meadow", "garden"]
KINDS_URBAN = ["garden", "pond", "orchard", "meadow"]


def walk(R, H, W, cw, a):
    """Corridor column of every block row (0 = top): straight stub at the bottom, a few bends, straight stub at the top."""
    lo, hi = 1, W - cw - 1
    a = max(lo, min(hi, a))
    c = [a] * H
    pos, r = a, H - 4
    while r >= 2:
        if R.random() < 0.3:
            dc = 0
        else:
            left, right = pos - lo, hi - pos
            dc = -1 if (left > right) != (R.random() < 0.25) else 1
            if (dc < 0 and left == 0) or (dc > 0 and right == 0):
                dc = -dc
        for _ in range(R.randint(2, 4)):
            if r < 2:
                break
            pos = max(lo, min(hi, pos + dc))
            c[r] = pos
            r -= 1
    c[0] = c[1] = c[2]
    return c


def find_spot(lo, hi, W, H, used, R, side_used=(), min_h=3):
    """A rectangle of blocks beside the corridor for a glade: (side, x0, x1, r0, r1, mouth row, lim) or None.
    lo/hi: first and last corridor block of every row."""
    best = None
    for _ in range(40):
        h = R.choice((3, 4, 5, 5) if min_h < 4 else (4, 5, 5))
        r0 = R.randint(4, H - 3 - h + 1)
        r1 = r0 + h - 1
        if any(r in used for r in range(r0 - 1, r1 + 2)):
            continue
        for side in ("L", "R"):
            if any((r, side) in side_used for r in range(r0 - 1, r1 + 2)):
                continue
            if side == "L":
                lim = min(lo[r] for r in range(r0, r1 + 1))
                width = lim - 2
                x0, x1 = 1, lim - 2
                edge = lambda r: lo[r] == lim
            else:
                lim = max(hi[r] + 1 for r in range(r0, r1 + 1))
                width = W - 2 - lim
                x0, x1 = lim + 1, W - 2
                edge = lambda r: hi[r] + 1 == lim
            if width < 3:
                continue
            gw = min(width, 6)
            if side == "L":
                x0 = x1 - gw + 1
            else:
                x1 = x0 + gw - 1
            score = gw * h + R.random()
            mouths = [r for r in range(r0, r1 + 1) if edge(r)]
            if mouths and (best is None or score > best[0]):
                best = (score, side, x0, x1, r0, r1, R.choice(mouths), lim)
    return best[1:] if best else None


def pick_fork(R, lo, hi, W, H, used, side_used, ys, tunnel=3):
    """A side exit for a lane (alpha 3.5, areas/spur.py): two block rows where the wall between the corridor and the map edge is at least `tunnel` blocks
    long, clear of the glades (used), the stretches that line the road (side_used) and the trainers' rows (ys).  Returns (side E or W, first row) or None."""
    found = []
    for r in range(4, H - 5):
        rows = (r, r + 1)
        if any(q in used for q in rows) or any(q == y for q in rows for y in ys):
            continue
        for side in ("E", "W"):
            sd = "R" if side == "E" else "L"
            if any((q, sd) in side_used for q in rows):
                continue
            room = min(W - 1 - hi[q] for q in rows) if side == "E" else min(lo[q] for q in rows)
            if room >= tunnel:
                found.append((side, r))
    return R.choice(found) if found else None


def put(m, x, y, b):
    if 0 <= x < m.w and 0 <= y < m.h:
        m.set(x, y, b)


def stamp_house_turned(m, kit, R, spot, rot):
    """A house for a glade of a lane that will be turned `rot` quarter turns clockwise (areas/turn.py rotates blocks one by one, so a house stamped in the
    upright frame would come out with its roof beside its front).  The four blocks go where the turn makes them a roof over a front, the door is the cell the
    turn maps to the door cell of the front block, and the block in front of the door (below it after the turn) must be open and reachable from the mouth.
    Returns (the door warp, the cells in front of the door, in the upright frame) or None when the glade has no such place."""
    from .turn import turn_pt
    side, x0, x1, r0, r1, mr, lim = spot
    hs, hr = kit.extra["house"], kit.extra["house_roof"]
    W, H = m.w, m.h
    inside = {(x, y) for x in range(x0, x1 + 1) for y in range(r0, r1 + 1)}
    entry = (x1 if side == "L" else x0, mr)
    inv_b = {turn_pt(x, y, W, H, rot)[:2]: (x, y) for x in range(W) for y in range(H)}
    inv_c = {turn_pt(x, y, 2 * W, 2 * H, rot)[:2]: (x, y) for x in range(2 * W) for y in range(2 * H)}
    anchors = [(ax, ay) for ax in range(x0, x1) for ay in range(r0, r1)]
    R.shuffle(anchors)
    for ax, ay in anchors:
        house = [(ax, ay), (ax + 1, ay), (ax, ay + 1), (ax + 1, ay + 1)]
        fp = {b: turn_pt(b[0], b[1], W, H, rot)[:2] for b in house}
        fx, fy = min(p[0] for p in fp.values()), min(p[1] for p in fp.values())
        front = inv_b.get((fx, fy + 2))  # the block below the front row's left block, after the turn
        free = inside - set(house)
        if front not in free or entry not in free:
            continue
        seen, stack = {entry}, [entry]
        while stack:
            bx, by = stack.pop()
            for nb in ((bx + 1, by), (bx - 1, by), (bx, by + 1), (bx, by - 1)):
                if nb in free and nb not in seen:
                    seen.add(nb)
                    stack.append(nb)
        if front not in seen:
            continue
        for b in house:
            dx, dy = fp[b][0] - fx, fp[b][1] - fy
            m.set(b[0], b[1], hr[dx] if dy == 0 else hs[dx])
        cx, cy = kit.door_cell(fx, fy + 1, hs[0])  # the door cell in the turned frame
        door = m.warp(*inv_c[(cx, cy)])
        door.front = inv_c[(cx, cy + 1)]  # the cell in front of the door after the turn (where a respawn puts the player)
        m.huts = getattr(m, "huts", []) + [door]
        return door, {inv_c[(cx + d, cy + 1)] for d in (-1, 0, 1) if (cx + d, cy + 1) in inv_c}
    return None


def glade(m, kit, S, R, spot, force_kind=None, rot=0):
    """Carve and dress one glade. Returns its floor cells (cell coordinates) for the item, the hermit and the hidden item."""
    side, x0, x1, r0, r1, mr, lim = spot
    ground = kit.extra.get("ground", kit.floor)  # what a glade or a clearing is floored with (the road kit: grass, not the path)
    floor = set(kit.floor) | set(ground)
    gw, gh = x1 - x0 + 1, r1 - r0 + 1
    for y in range(r0, r1 + 1):
        for x in range(x0, x1 + 1):
            m.set(x, y, R.choice(ground))
    mx = lim - 1 if side == "L" else lim
    m.set(mx, mr, R.choice(ground))
    flowers = S["flowers"]
    kinds = list(KINDS_WILD if kit.extra["style"] == "wild" else KINDS_URBAN)
    if gw < 4 or gh < 4:
        kinds = [k for k in kinds if k != "pond"]
    kind = force_kind or R.choice(kinds)
    front_cells = None
    if kind == "hut" and rot % 4:  # a lane that is turned afterwards: the house is stamped so that the turn makes it right (stamp_house_turned)
        res = stamp_house_turned(m, kit, R, spot, rot)
        if res is None:
            kind = "meadow"
        else:
            hut_door, front_cells = res
    # blocks that stay open for the walk: the mouth and the block beside it
    keep = {(x1 if side == "L" else x0, mr)}
    if kind == "pond":  # the pond fills the glade but for a one block ring of shore, which carries the path from the mouth
        px0, px1, py0, py1 = x0 + 1, x1 - 1, r0 + 1, r1 - 1
        for yy in range(py0, py1 + 1):
            for xx in range(px0, px1 + 1):
                top, bot = yy == py0, yy == py1
                lef, rig = xx == px0, xx == px1
                role = ("pond_nw" if lef else "pond_ne" if rig else "pond_n") if top else \
                       ("pond_sw" if lef else "pond_se" if rig else "pond_s") if bot else \
                       ("pond_w" if lef else "pond_e" if rig else "pond_c")
                m.set(xx, yy, S[role])
    elif kind == "orchard":
        for yy in range(r0, r1 + 1):
            for xx in range(x0, x1 + 1):
                if (xx - x0) % 2 == 1 and (yy - r0) % 2 == 1 and (xx, yy) not in keep:
                    m.set(xx, yy, S["tree"])
    elif kind == "hut" and front_cells is not None:
        pass  # stamped above
    elif kind == "hut":  # a house in the top rows of the glade, on the side away from the mouth, its door facing the open ground (alpha 3.3: a place to enter)
        hs, hr = kit.extra["house"], kit.extra["house_roof"]
        hx = x0 if side == "L" else x1 - 1
        m.set(hx, r0, hr[0])
        m.set(hx + 1, r0, hr[1])
        m.set(hx, r0 + 1, hs[0])
        m.set(hx + 1, r0 + 1, hs[1])
        hut_door = m.warp(*kit.door_cell(hx, r0 + 1, hs[0]))
        m.huts = getattr(m, "huts", []) + [hut_door]
    elif kind == "garden":
        for xx in range(x0, x1 + 1):  # a rail across the top row of the glade, beds below
            if (xx, r0) not in keep:
                m.set(xx, r0, S.get("fence_h", S["pool"]))  # a rail, or a row of boulders where the tileset has no rail
        for yy in range(r0 + 1, r1 + 1):
            for xx in range(x0, x1 + 1):
                if (xx, yy) not in keep and R.random() < 0.55:
                    m.set(xx, yy, R.choice(flowers))
    else:  # meadow
        for yy in range(r0, r1 + 1):
            for xx in range(x0, x1 + 1):
                if (xx, yy) not in keep and R.random() < 0.4:
                    m.set(xx, yy, R.choice(flowers))
        for cx, cy in ((x0, r0), (x1, r1)):
            if (cx, cy) not in keep and R.random() < 0.7:
                m.set(cx, cy, S["tree"])
    cells = []
    for yy in range(r0, r1 + 1):
        for xx in range(x0, x1 + 1):
            b = m.get(xx, yy)
            if b in floor or b in flowers:
                for dx in (0, 1):
                    for dy in (0, 1):
                        cells.append((2 * xx + dx, 2 * yy + dy))
    mouth_cells = {(2 * mx + dx, 2 * mr + dy) for dx in (0, 1) for dy in (0, 1)}
    cells = [cl for cl in cells if cl not in mouth_cells and abs(cl[0] - (2 * mx + 1)) + abs(cl[1] - (2 * mr + 1)) > 2]
    if kind == "hut" and front_cells is not None:
        cells = [cl for cl in cells if cl not in front_cells]
    elif kind == "hut":  # nothing stands in front of the door
        dx_, dy_ = hut_door.x, hut_door.y + 1
        cells = [cl for cl in cells if not (cl[1] == dy_ and abs(cl[0] - dx_) <= 1)]
    return dict(kind=kind, cells=cells, mouth=(mx, mr), side=side, rows=(r0, r1))


# ---------------------------------------------------------------------------------------------------------------------------------- biomes
# What the player sees of a street is the corridor and the one or two blocks beside it, so a street is told apart by what lines the road: dense forest,
# a river that the road crosses on a causeway, a lakeshore, the ruins of a hamlet (wild areas), a canal, a park, plain building fronts (the city areas).
# The sequence is walked lane by lane, so no two neighbouring streets are of one kind, and every area starts somewhere else in it.
BIOMES = {"wild": ["forest", "river", "lakeshore", "hamlet", "forest", "lakes", "river", "hamlet"],
          "urban": ["avenue", "canal", "park", "avenue", "park", "canal"]}


def biome_for(name, style):
    stem = name.rstrip("0123456789")
    digits = name[len(stem):]
    if not stem.endswith("Street") or not digits:
        return "forest" if style == "wild" else "avenue"
    seq = BIOMES[style]
    return seq[(int(digits) + sum(map(ord, stem))) % len(seq)]


def water_roles(mask, W, H):
    """pond block role of every cell of a water mask: the shore faces the land beside it (outside the map counts as water)."""
    out = {}
    for (x, y) in mask:
        def land(dx, dy):
            nx, ny = x + dx, y + dy
            return 0 <= nx < W and 0 <= ny < H and (nx, ny) not in mask
        n, s_, e, w_ = land(0, -1), land(0, 1), land(1, 0), land(-1, 0)
        v = ("n" if n else "s" if s_ else "") + ("w" if w_ else "e" if e else "")
        out[(x, y)] = "pond_" + (v or "c")
    return out


def plan_stretches(biome, style, H, R, lo, hi):
    """[(kind, side, r0, r1)]: kind water or wall or trees; side L, R or B (both: a crossing).  Rows stay clear of the exit clearing at the top and of the entry at the bottom."""
    top, bot = 5, H - 6
    out = []
    if bot - top < 4:
        return out
    def span(h):
        r0 = R.randint(top, max(top, bot - h + 1))
        return r0, min(bot, r0 + h - 1)
    if biome in ("river", "canal"):
        r0, r1 = span(3)
        out.append(("water", "B", r0, r1))
    elif biome == "lakeshore":
        r0, r1 = span(R.randint(5, 7))
        out.append(("water", R.choice("LR"), r0, r1))
    elif biome == "lakes":
        a0, a1 = span(R.randint(4, 5))
        out.append(("water", "L", a0, a1))
        for _ in range(20):
            b0, b1 = span(R.randint(4, 5))
            if b0 > a1 + 1 or b1 < a0 - 1:
                out.append(("water", "R", b0, b1))
                break
    elif biome == "hamlet":
        a0, a1 = span(R.randint(5, 6))
        side = R.choice("LR")
        out.append(("wall", side, a0, a1))
        for _ in range(20):
            b0, b1 = span(R.randint(4, 6))
            if b0 > a1 + 1 or b1 < a0 - 1:
                out.append(("wall", "R" if side == "L" else "L", b0, b1))
                break
    elif biome == "park":
        a0, a1 = span(R.randint(5, 7))
        out.append(("trees", R.choice("LR"), a0, a1))
        if H > 18:
            for _ in range(20):
                b0, b1 = span(R.randint(4, 5))
                if b0 > a1 + 1 or b1 < a0 - 1:
                    out.append(("trees", "L" if out[0][1] == "R" else "R", b0, b1))
                    break
    return out


def apply_stretches(m, kit, S, R, stretches, carved, lo, hi):
    """Lay the planned stretches over whatever the landscape put beside the corridor (never on a carved block)."""
    W, H = m.w, m.h
    walls = list(kit.wall)
    for kind, side, r0, r1 in stretches:
        cells = set()
        depth = 3 if kind == "wall" else W  # a hamlet is a row of houses beside the road, not a field of roofs to the map edge
        for y in range(r0, r1 + 1):
            if side in "LB":
                cells |= {(x, y) for x in range(max(0, lo[y] - depth), lo[y]) if (x, y) not in carved}
            if side in "RB":
                cells |= {(x, y) for x in range(hi[y] + 1, min(W, hi[y] + 1 + depth)) if (x, y) not in carved}
        if kind == "water":
            for (x, y), role in water_roles(cells, W, H).items():
                m.set(x, y, S[role])
        elif kind == "wall":
            for (x, y) in cells:
                m.set(x, y, R.choice(walls))
        else:
            for (x, y) in cells:
                m.set(x, y, S["tree"])


def landscape(m, kit, S, R, base, protect):
    """Lakes, clearings and groves behind the tree line / building row, never reachable: each sits on blocks that are all plain
    base fill and keep one block of base fill between them and any block of the corridor or a glade (`protect`)."""
    style = kit.extra["style"]
    flowers = S["flowers"]
    ground = kit.extra.get("ground", kit.floor)
    base_set = {base} if base is not None else set(kit.wall)
    made = 0
    # open ground and a thinner forest / more courtyards between the features: the margins are not a solid wall
    for y in range(m.h):
        for x in range(m.w):
            if (x, y) in protect:
                continue
            r = R.random()
            if style == "wild":
                if r > 0.58:
                    m.set(x, y, R.choice(ground) if r < 0.85 else R.choice(flowers))
            elif r > 0.82:
                m.set(x, y, R.choice(ground) if r < 0.92 else S["tree"] if r < 0.97 else R.choice(flowers))
    for _ in range(80):
        if made >= 7:
            break
        kind = R.choice(("lake", "lake", "clearing", "clearing", "grove"))
        w_, h_ = R.randint(2, 4), R.randint(2, 4)
        if kind == "lake" and (w_ < 2 or h_ < 2):
            continue
        x0, y0 = R.randint(0, m.w - w_), R.randint(0, m.h - h_)
        if any((x, y) in protect for x in range(x0 - 1, x0 + w_ + 1) for y in range(y0 - 1, y0 + h_ + 1)):
            continue
        if any(m.get(x, y) not in base_set for x in range(x0, x0 + w_) for y in range(y0, y0 + h_)):
            continue
        for y in range(y0, y0 + h_):
            for x in range(x0, x0 + w_):
                if kind == "lake":
                    top, bot, lef, rig = y == y0, y == y0 + h_ - 1, x == x0, x == x0 + w_ - 1
                    role = ("pond_nw" if lef else "pond_ne" if rig else "pond_n") if top else \
                           ("pond_sw" if lef else "pond_se" if rig else "pond_s") if bot else \
                           ("pond_w" if lef else "pond_e" if rig else "pond_c")
                    m.set(x, y, S[role])
                elif kind == "clearing":
                    m.set(x, y, R.choice(flowers) if R.random() < 0.5 else R.choice(ground))
                else:  # grove: a checker of trees on open ground (urban: a pocket park)
                    m.set(x, y, S["tree"] if (x + y) % 2 == 0 else R.choice(ground))
        made += 1


def trail(g, name, kit, rng, *, trainers, a, landmark, music, cw=3, gate=None, neck=0, w=None, pal="PALETTE_DAY", W=counts.STREET_W, north="open", rift=False, vault=False, raw=False, hollow=False, rot=0, fork=False):
    S = kit.extra["scn"]
    style = kit.extra["style"]
    rows = trainers - trainers // 3
    pairs = trainers - rows
    gap = counts.GAP  # block rows between two trainer rows: fewer fighters, the same long lane
    H = rows * gap + 7
    if name in handmade.ROADS:  # laid out by hand (handmade.py)
        return handmade.road(g, name, kit, trainers=trainers, landmark=landmark, music=music, w=w, pal=pal)
    R = random.Random("trail:" + name)
    m = MapDef(g.key, name, W, H, kit.tileset, "ROUTE", landmark, music, border=kit.extra["border"], pal=pal)
    base = S["tree"] if style == "wild" else None
    wall_pick = (lambda: base) if base is not None else (lambda: R.choice(kit.wall))
    for y in range(H):
        for x in range(W):
            m.set(x, y, wall_pick())
    c = walk(R, H, W, cw, a)
    lo, hi = list(c), [x + cw - 1 for x in c]
    # the clearing before the exit: two rows one block wider on each side, with an island of its own in the middle
    island = None
    if H >= 12:
        for r in (2, 3):
            lo[r], hi[r] = max(1, lo[r] - 1), min(W - 2, hi[r] + 1)
        mid = (lo[2] + hi[2]) // 2
        island = (mid, 2 + R.randint(0, 1))
    carved = set()
    for y in range(H):
        for x in range(lo[y], hi[y] + 1):
            if y >= H - neck and x != c[y] + cw // 2:
                continue
            m.set(x, y, R.choice(kit.floor))
            carved.add((x, y))
    if island:
        ix, iy = island
        m.set(ix, iy, R.choice((S["tree"], S["pool"], S["pool"], R.choice(S["flowers"]))))
    if gate:
        assert neck >= 2, "a gate needs a neck"
        gate_objects(m, gate, w, 2 * (c[H - neck] + cw // 2), 2 * (H - neck))
    door = None
    fixed = set()  # blocks of the gate house: landscape() must leave them alone
    if north == "door":  # the road ends at a classic gate house: brown plank roof over a pink front with the door (Route 35), two blocks wide
        dx = c[0] + cw // 2
        roof, front = kit.extra["gate_roof"], kit.extra["gate_front"]
        for y in (0, 1):
            for x in range(lo[y], hi[y] + 1):
                m.set(x, y, base)
                carved.discard((x, y))
        for k in range(2):
            m.set(dx + k, 0, roof[k])
            m.set(dx + k, 1, front[k])
        door = m.warp(*kit.door_cell(dx, 1, front[0]))
        m.set(dx, 2, R.choice(kit.floor))
        carved.add((dx, 2))
        fixed = {(dx, 0), (dx + 1, 0), (dx, 1), (dx + 1, 1)}
    # trainers: one block row each (a pair on some), on the cells at the two edges of that row of the corridor
    ys = [H - 3 - i * gap for i in range(rows)]
    assert ys[-1] >= ROW0, (name, ys)
    pair_rows = set(R.sample(range(rows), pairs))
    slots, side = [], 0
    for i, r in enumerate(ys):
        cx0, cx1 = 2 * c[r], 2 * (c[r] + cw) - 1
        y = 2 * r
        if i in pair_rows:
            slots.append(Slot(cx0, y, "RIGHT", cx1 - cx0))
            slots.append(Slot(cx1, y, "LEFT", cx1 - cx0))
        else:
            slots.append(Slot(cx0 if side == 0 else cx1, y, "RIGHT" if side == 0 else "LEFT", cx1 - cx0))
            side ^= 1
    # what lines the road (see BIOMES): planned before the glades so that they take the other side, laid down after the landscape
    biome = "forest" if (rift or vault or hollow or gate or north == "door") else biome_for(name, style)
    stretches = plan_stretches(biome, style, H, random.Random("biome:" + name), lo, hi)
    used, glades = set(), []
    side_used = set()
    want_way = not (rift or vault or hollow) and way_wanted(w, name)  # a waystation is due in this stretch (areas/waystations.py)
    # a glade house (a waystation, a home or a hermit's room) is wanted on most lanes: the first glade is then asked to be tall enough for one
    want_hut = not (rift or vault or hollow) and (want_way or biome in ("hamlet", "park") or random.Random("hut:" + name).random() < 0.75)
    for kind, side, r0, r1 in stretches:
        for r in range(r0 - 1, r1 + 2):
            for sd in ("LR" if side == "B" else side):
                side_used.add((r, sd))
    fork_at = None
    if fork:  # a side exit: a two block gap from the corridor to the map edge, planned before the glades so that they keep clear of it (own random generators)
        fork_at = pick_fork(random.Random("fork:" + name), lo, hi, W, H, used, side_used, ys)
        if fork_at:
            fside, fr = fork_at
            FR = random.Random("forkfloor:" + name)
            for yy in (fr, fr + 1):
                for xx in (range(hi[yy] + 1, W) if fside == "E" else range(0, lo[yy])):
                    m.set(xx, yy, FR.choice(kit.floor))
                    carved.add((xx, yy))
            used.update(range(fr - 1, fr + 3))
    rift_door = None
    for k in range(3):
        spot = find_spot(lo, hi, W, H, used, R, side_used, min_h=4 if want_hut else 3)
        if not spot:
            break
        side_, x0, x1, r0, r1, mr, lim = spot
        if (rift or vault or hollow) and k == 0:
            # The way into Purgatorio is hidden: the portal stands in the back wall of the first glade, at the far end from its mouth, and
            # the mouth is a one block gap in the tree line that nothing on the road points at.  The glade is a meadow, so the block in
            # front of the portal is open.
            glades.append(glade(m, kit, S, R, spot, force_kind="meadow"))
            if side_ == "L":
                px = x0
            else:
                px = x1
            rb = kit.extra["rift"]
            m.set(px, r0, rb)
            m.set(px, r0 + 1, R.choice(kit.extra.get("ground", kit.floor)))
            rift_door = m.warp(*kit.door_cell(px, r0, rb))  # for a vault the same hidden portal leads to the Undercroft instead
            glades[-1]["cells"] = [cl for cl in glades[-1]["cells"] if abs(cl[0] - (2 * px + 1)) + abs(cl[1] - (2 * (r0 + 1) + 1)) > 1]
        else:
            fits = (spot[2] - spot[1] + 1) >= 3 and (spot[4] - spot[3] + 1) >= 4
            n_huts = len(getattr(m, "huts", None) or [])
            # the first house is a waystation, a hermit's room or a home; a second glade holds one more home (a house with a person who talks, areas/homes.py)
            hut = fits and want_hut and (n_huts == 0 or (n_huts == 1 and random.Random("home2:" + name).random() < 0.8))  # the odds were 0.4 before alpha 3.4: most of them are homes now (areas/homes.py)
            if hut and want_way and n_huts == 0:  # the first house of the lane only: a second glade holds a home
                way_mark(w, name)
                m.way = True
            glades.append(glade(m, kit, S, R, spot, force_kind="hut" if hut else None, rot=rot))
        used.update(range(r0 - 1, r1 + 2))
        for yy in range(r0, r1 + 1):
            for xx in range(x0, x1 + 1):
                carved.add((xx, yy))
        carved.add(glades[-1]["mouth"])
    protect = {(x + dx, y + dy) for (x, y) in carved for dx in (-1, 0, 1) for dy in (-1, 0, 1)}
    protect |= carved | fixed
    landscape(m, kit, S, R, base, protect)
    # rails along the corridor's long edges instead of tree line (wild areas)
    if base is not None and "fence_v" in S:
        for (x, y) in sorted(carved):
            if (x, y) in {(gd["mouth"]) for gd in glades}:
                continue
            for dx, role in ((-1, "fence_v"), (1, "fence_vl")):
                nx = x + dx
                if (nx, y) in carved or not (1 <= nx < W - 1) or m.get(nx, y) != base:
                    continue
                if (nx, y - 1) in carved or (nx, y + 1) in carved or R.random() > 0.3:
                    continue
                if m.get(nx + dx, y) == base:
                    m.set(nx, y, S[role])
    apply_stretches(m, kit, S, random.Random("lay:" + name), stretches, carved, lo, hi)
    if not raw:  # raw: the lane is turned afterwards (areas/turn.py), which picks the building fronts in its own frame
        autotile(m, kit, R)
    r = reach(m, kit, (2 * c[H - 1] + 1, 2 * H - 1))
    assert ((door.x, door.y + 1) if door else (2 * c[0] + 1, 0)) in r, (name, "exit not reachable")
    for gd in glades:
        gd["cells"] = [cl for cl in gd["cells"] if cl in r]
    g.add(m)
    m.a, m.a_out, m.cw = c[H - 1], c[0], cw
    m.glades = glades
    m.door = door
    m.rift_door = rift_door if rift else None
    m.vault_door = rift_door if vault and not rift else None
    m.hollow_door = rift_door if hollow and not rift and not vault else None  # a hidden hollow (areas/hollows.py)
    if rift or vault or hollow:
        assert rift_door is not None and (rift_door.x, rift_door.y + 1) in r, (name, "the hidden portal cannot be reached")
    m.corridor = c
    m.biome = biome
    m.fork = fork_at  # (E or W, first of the two block rows) in the frame of the lane; turn.rotate turns it
    return m, slots
