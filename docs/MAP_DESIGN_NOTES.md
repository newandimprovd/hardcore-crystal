# Map design notes (Alpha 3)

Why: the alpha-1 feedback said the maps were boxes. Corridors ran straight north, every town was the same plaza, the ground was flat and bare. This file lists the old-school
techniques the rework uses, where each one lives in the generator, and what is still open. Everything is generated (tools/hardcore/areas/*), nothing is hand placed.

## Techniques taken from the classic games

| Technique (where the classics did it) | What it does here | Code |
|---|---|---|
| **S-bends and a wide/narrow rhythm** (Routes 29/30/31, Mt. Moon, Viridian Forest) | Every road lane is a walk of 2..3 corridor segments that shifts sideways by 2..4 blocks and swells into a clearing every few rows. The corridor stays 3 blocks wide where trainers stand, so sight lines still cover it. | `areas/trail.py walk()` |
| **Tree line along the road, scenery behind it** (Route 30/31 borders, Ilex Forest) | The edge of the lane is a wall of tree blocks, the space behind it is landscaped: ponds with shores, fenced meadows, flower beds, groves. The player sees the landscape and is not allowed into it, which is what makes the road feel like it passes through something. | `trail.landscape()`, `art/scenery.py` |
| **Side-path rewards behind a one-block mouth** (item balls in Route 32/33 grass, Cherrygrove's hidden corners) | Glades hang off the road through a one-block mouth. Each holds the item ball of the lane, a hermit who talks (about 80 percent of lanes) and a hidden item (a bg event, no object slot). Pockets are dead ends on purpose: a detour can never skip a fight. | `trail.glade()`, `builder.pickup()`, `builder.furnish_lane()` |
| **A town is a hub with districts** (Goldenrod, Cianwood, Olivine) | `plaza2` builds an S-shaped main street, then districts, each with a landmark (fountain, park, market, garden, terrace, lake). Pokecenter, Mart and houses stand in a shuffled skyline along the street, trees close the town edges. Every town differs from the next in layout and decor. | `areas/town.py` |
| **Ledges as one-way terraces** (Route 29/30/31/32) | One hop-down block exists in every tileset. Used as terraces at the town edge. | `scenery.ledge`, `town.decorate` |
| **Fences and ponds that shape the path** (Route 34, Azalea, Cherrygrove) | Rails, pond blocks with nine shore pieces and a round pool block. No Surf in this hack, so water is pure scenery and a wall. | `scenery.py` |
| **Route, then gate hall, then town** (Route 29 gate, Route 35 gate) | Tithe Road ends in the checkpoint gate hall; plain connections between different tilesets crashed the game, so only same tileset maps are connected. | `areas/a1.py` |
| **Every checkpoint special** | Each area has its own palette, tileset art (five tilesets) and decor mix. A town is guaranteed reachable: the generator retries until every door front, the exit and a grass cell are connected (`layout.reach`). | `town.plaza2` |
| **Doormat exits for open air rooms** | The Amphitheater is a 9x9 outdoor room. A DOOR tile on the last row steps the player off the map on arrival (the engine walks you down out of a door), which reset the game. Open air rooms now exit over a warp carpet block, as vanilla interiors do. | `scenery.mat`, `cameos.amphitheater` |

## Numbers
- Tilesets: 168..188 of 192 tiles used, 62 blocks each (19 scenery blocks plus the mat, about 33 tiles per tileset).
- Maps: 267 generated maps, 639 generated trainers: 500 mandatory (100 per area, Tithe 99 plus Timmy), 15 bosses, 49 scripted duels, Purgatorio 58 (total 622 of 650, areas/counts.py). The tidal wave news is kill 400, the crater is the rival's fall (kill 412).
- Block rule: (w+6)(h+6) <= 1300 for every map; at most 15 objects per map; at most 23 distinct outdoor sprites per group.

## Tests
- `tools/hardcore/spawn.py` and `spawns.json` give the tests the real spawn cell, street cell and grass cell of every plaza, so tests follow the generated geometry.
- `walk_all.sh N` walks area N with a god-mode test ROM (areamodel.py plans over the emitted maps, PyBoy drives it). Soft blocks are detours around item balls and fallen
  trainers. A walk that never reaches a door can be a **game reset**, not a slow fight: check `wMapGroup` after the last step (0 or 255 means reset).

## Buildings, gates and directions (Alpha 3)
- **Whole buildings only.** A house is a roof row over a front row (blocks 0x18/0x19 over 0x1a/0x11 in the Johto tileset), a gate house the brown plank roof (0x08/0x09) over the same front.
  The single row strips (0x14/0x15) read as half sprites when they were strung along an edge and are not used for buildings any more (`areas/kits.py HOUSES`).
- **Directional continuity.** The way out of a map is the opposite side of the way into the next one: a south exit leads to a north entrance and a north exit to a south entrance, the heading
  is kept over the warp. Plaza 1 is entered at its south edge over a lamp post doormat (`town.plaza2 south="gate"`), the gate hall has its mats at both ends. Tested by `test_gates.py`.
- **The T junction outside Cherrygrove** (`areas/opening.py`): the stem comes up from Cherrygrove, the band runs west to Joyce and Tithe Road and east to the cave door of Purgatorio. The first rival fight is in the stem.
- **Guarded exits.** The plazas with a key bearer (`areas/named.py`) have a trigger across the top of the street that sends the player back one step until the prize is in the bag.

## Audit against Crystal, Emerald and HeartGold/SoulSilver (alpha 3.4)
`tools/hardcore/map_metrics.py [ROOT] [--maps] [--json OUT]` measures any pokecrystal tree (ours, `pret_ref` for vanilla Crystal) and, with the sparse clones of
pokeemerald and pokeheartgold kept under `/home/claude/refs`, the same questions were asked of Hoenn and of the HGSS maps (object events, warps, trainers per map).

| per map, mean | routes ours | routes Crystal | towns ours | towns Crystal | dungeons ours | dungeons Crystal |
|---|---|---|---|---|---|---|
| trainers | 3.96 | 3.69 | 0.03 | 0.00 | 5.00 | 0.54 |
| trainers per 100 blocks | 2.14 | 1.60 | 0.01 | 0.00 | 1.42 | 0.44 |
| warps (doors, stairs, gates) | 0.3 | 2.1 | 4.7 | 8.3 | 2.3 | 3.8 |
| objects | 5.6 | 6.2 | 10.0 | 6.7 | 10.8 | 3.5 |

What the numbers say, and what a player feels from them:
- **Fights between two heals.** Crystal has a median of 6 trainers between two towns (27 chains, mean 1.7 maps each); our streets run 14 between plazas (32 chains of
  3.9 maps) and 16 when counted by the whole streets of a stretch.  The 500 mandatory kills cannot shrink, so the distance between heals has to.
- **Streets are uniform.** Crystal routes have two doors on average (gate houses, houses, cave mouths, a berry house); our streets have 0.3 warps, so a street is a
  corridor with trainers and a glade, never a place with buildings along it.  The generated ones are also 1.3 times as dense in trainers per block.
- **Dungeons are not dungeons.** Crystal's dungeon maps carry 0.54 trainers on average (HeartGold and SoulSilver about the same, 0.5 to 0.6); ours carry 5 each.
- **Towns are fine in size** (313 blocks against 287) but have 4.7 doors where Crystal's have 8.3, and nobody lives behind most of them.

### Done in 3.4
- **Waystations** (`areas/waystations.py`): the 15 streets of an area lie in six stretches between seven plazas (`STRETCHES`); the first street of each stretch whose glade
  has room for a house and is not turned gets its hut as a Pokecenter (`<Area>Street<n>Pokecenter`, a nurse like every nurse outside Cherrygrove: 40 gold per level plus
  200).  The door is a respawn point (`SPAWN_<AREA>_WAY<n>`, `data/maps/area_spawn_points.asm`), so a whiteout brings the player back to the road, not to the last town.
  all 30 stretches have one and the 15 stretches of three streets (about 20 fights) get a second where a glade has room: 40 in all (turned streets too, see "Houses on turned streets"
  below, and 16 block wide streets).  Heal to heal, the median of the forced fights goes from 16.0 to 7.0, the mean is 7.0 and the maximum 16.5 (Crystal: median 6).  `check_waystations.py` and `nurse_waystation` test it.
- **Bigger maps, same kills** (author's rule: the 500 mandatory kills stay, the maps grow): `counts.GAP` 2 to 3 block rows between trainer rows, so a street is 22 blocks long
  where it was 17 (mean 218 blocks, Crystal's routes 231; trainers per 100 blocks 2.14 to 1.82, Crystal 1.60).  The Purgatorio floors (`purg.FLOOR_W/H/H2`) are 28 x 28 and
  28 x 30 instead of 20 x 20 and 20 x 28 (mean dungeon map 619 blocks, trainers per 100 blocks 1.42 to 0.87; Crystal 0.44); they also reach their 8 trainers now, where the small
  floors had room for 6 or 7, so the budget is 640 of 650 battles (500 mandatory unchanged).  `emit.py` cuts a group's block data into several ROM sections once one bank is full.
- The generator is deterministic now: `party.item_for` iterated a set of type names, so the held items of two-type Pokemon changed with the hash seed of every run.

- **Roadside homes with dialogue** (`areas/homes.py`, `areas/lines4_homes.py`): a glade house that is not a waystation is now mostly a home (`HOME_SHARE` 0.6): one resident, in 40 of 100
  homes a second person, who only talk, in the voice of the area (the parish counts, the commune shares, the state sorts, the shore forgets, the ice remembers).  A lane may have a
  second house in another glade.  Each area has 9 to 10 resident lines and 5 kin lines in a shuffled deck.  27 homes and 5 hermit rooms came out (`<Street>Home`, `<Street>Home1`)
  next to the 30 waystations.  Doors per route map went from 0.3 to 0.7, Crystal has 2.1.
  `check_variety` has a category for them (limit 10 percent repeats, now 0 of 11), `test_home.py` walks in, reads the first words of the resident from the screen and walks out.
- `emit.py` removes generated map files that are no longer generated (50 stale ones were still in `maps/gen`, and the checkers read the directory).

- **Houses on turned streets** (`trail.stamp_house_turned`): `turn.rotate` moves the blocks of a lane one by one, so a house stamped upright came out with its roof beside its front and
  the door facing a wall.  For a lane that is turned `rot` quarter turns afterwards the four blocks are now put where the turn makes them a roof over a front, the door warp is the cell
  the turn maps to the door cell, and the block in front of the door must be open ground that can be reached from the mouth of the glade (breadth first search; the glade stays a
  meadow when there is no such place).  A waystation's respawn cell is moved with the lane (`m.cell_refs`).  This is what took the waystations from 20 to 29 and the homes from 9 to 18.

- **Wider streets**: `counts.STREET_W` 12 to 16 blocks (`trail`, `turn.bend` and the turned runs read it).  A street is 289 blocks now (Crystal 231; trainers per 100 blocks 1.37, Crystal 1.60), and most
  lanes have room for a second glade, which is what gave the last stretch its waystation and took the homes from 18 to 30.

### Not done (in the order it would help)
1. (done in 3.4: every stretch has a waystation)
2. More doors on the streets (0.7 per route map, Crystal 2.1): classic gate houses on the road (`trail` can draw one, `north="door"`, but no lane uses it and a lane would need a door at its south end too).
3. Dungeon floors: bigger floors thin the trainers out (0.87 per 100 blocks); the 1 to 2 trainers of a Crystal cave floor would need more floors (each costs ROM and a ladder pair).
4. (partly done in 3.5: 31 side paths branch off streets, `areas/spur.py`) Street shape variety (width, ledges, a fork that rejoins the road) as in Hoenn routes, not one cw 3 corridor with glades.
5. More buildings you can enter in the plazas that nobody lives behind (towns have 4.7 doors against 8.3).

## No pointless places (27 December 2026)

The order: pointless places are zero, and what stays adds to the story.

* A map that leads nowhere else has to give the player something to do: a fight, a shop, a nurse, a present or a scene. `tools/hardcore/check_places.py` fails on any that does not. The bedroom where the game ends is the one room that exists to be read.
* A road carves a pocket only when it has a job. Every open pocket holds an item ball, checked by an assert in `areas/builder.py`.
* Side paths, roadside homes, gift huts, talk-only town houses and the three parish halls are gone. Their lines are heard through the windows of solid house fronts (`areas/fronts.py`), and the three story scenes that sat in houses now stand in their squares.
* A house gets a door only when something is behind it.

## Open
- Townsfolk crowds (`builder.crowd`) exist but hermits are 18 of 30 lanes.
- Area-theme songs and the HC sprites of the map pass.
