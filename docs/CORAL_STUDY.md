# Coral study: what the Coral demo does that Hardcore Crystal could use

Written 22 December 2026 at the user's request ("have you studied pokemon coral?" then "do that, since you know makeup of a typical pokemon game, go through that part. Find things you feel we can implement in our work"). Research only. No game file was changed. Pictures made from the ROM stay in `/home/claude/scratch/refs/coral`.

This replaces the Coral rows of `REFERENCE_STUDY_2.md`, written before the map format was known.

## How far to trust this

* The ROM is the 2022 demo v1.2 in `research/roms`. It is a fan made game, marked not for sale.
* Its maps, tilesets and overworld sprites use the formats of **Polished Crystal** by Rangi (github.com/Rangi42/polishedcrystal, read at commit dbdc7cefb of 30 December 2022). That is why the Crystal scanner of study 2 found almost nothing.
* 257 maps were read, with 1172 objects, 726 warps and 136 edge connections. All 257 block streams unpack to exactly height times width. 243 maps are linked to the start by warps and connections. That is a fact about the data and not proof that a player can walk to them.
* Only the opening and the first town were played. The other maps were seen by repointing a door warp in the emulator's memory, letting the game load the target map, and drawing the whole map from the tiles and palettes it had loaded (19 towns, 16 routes, 20 interiors, without people). That renderer is a scratch script and is not in the repo.
* The numbers come from `tools/hardcore/refstudy/coral_compare.py`, which reads vanilla Crystal, Coral and our Beta 1 build the same way.
* Not studied: wild encounters, trainer parties, battles (no party was obtained), dialogue text, anything past the opening in play.

## Numbers

Means per map unless said otherwise. "Coral" counts only the linked maps.

| towns | vanilla | Coral | Hardcore |
|---|---|---|---|
| maps | 23 | 21 | 38 |
| median size in blocks | 360 | 418 | 315 |
| with an east or west edge exit | 82% | 71% | 5% |
| with a north or south edge exit | 73% | 47% | 94% |
| warps (doors, stairs, gates) | 7.3 | 7.9 | 4.6 |
| objects | 6.1 | 11.5 | 10.2 |
| signs and hidden items | 6.4 | 5.5 | 0.6 |
| objects standing still | 44% | 39% | 98% |
| distinct sprites | 4.4 | 6.9 | 6.9 |
| trigger scripts | 0.48 | 1.67 | 0.47 |

| routes | vanilla | Coral | Hardcore |
|---|---|---|---|
| maps | 54 | 28 | 158 |
| median size in blocks | 180 | 356 | 224 |
| with an east or west edge exit | 57% | 46% | 67% |
| with 3 or more edge exits | 3 | 4 | 31 |
| warps (doors, stairs, gates) | 2.3 | 1.7 | 0.6 |
| trainers | 3.2 | 2.0 | 3.2 |
| signs and hidden items | 2.1 | 1.8 | 1.0 |
| objects standing still | 67% | 55% | 99% |
| trigger scripts | 0.28 | 0.54 | 0.08 |

## The parts of the game, one by one

### Opening and home
Coral shows a fan game notice, a logo, a demo note, a long professor scene with a Munchlax, a custom name entry screen, a rival with his own sprite and a redecorated bedroom. Going downstairs starts a scene, then the door leads to the first town with a landmark banner. It is the classic order. I found nothing here that we need to copy.

### Towns
This is where Coral is strongest. In the renders most towns have **one idea that shapes the whole map**: a harbour with piers and boats, a lighthouse cape, canals with bridges, a railway station with its train, an airfield, a ring road between high rises, a snow town, a mall with its car park. They also tend to differ in roof colour and street material, and water, cliffs or forest make an irregular frame.

Ours are not one plain template. `areas/town.py` builds an S shaped street, free standing buildings, districts (park, market, garden, terrace, lake, orchard, cloister, avenue, maze, fountain) and tall grass, and one Tithe town is built around a cathedral. But the districts only fill the rectangles left over after the buildings, so in the renders they read as small decorations inside a rectangle of trees or walls. Apart from the cathedral, no town has a feature that the streets must go around.

### Buildings
Coral interiors have a purpose you can see (mall with shop fronts, library, airport terminal, train carriage, cafés, caves). Our towns have 4.6 warps against 7.9 in Coral and 7.3 in Crystal. `MAP_DESIGN_NOTES.md` already listed more enterable buildings as not done.

### Routes
Coral routes are long, bend often and usually have a set piece (waterfall and bridge, lake with islands, harvest fields, snowfield, runway with a plane, desert camp), with trainers at bends and narrow places and items in side pockets. Our routes already bend east and west, fork (31 maps with three or more exits) and have glades, hollows and huts. The gap left is the set piece that makes one stretch memorable.

### People
The frame budget is the same as Crystal's (16x96 for a walker, 16x48 for a stander). Coral spends it on very individual figures with hats, hair, beards and capes. 160 overworld sprites are in its table, and 77 of them match neither the Polished checkout nor vanilla Crystal byte for byte (first 12 tiles compared). In Coral's towns 59% of objects move, against 1% in ours. I found no note saying why ours stand still.

### Signs, items and events
Coral towns have about nine times as many signs and hidden items as ours. Coral also runs more trigger scripts per town. Our figure is level with vanilla Crystal's, so this is a place to add and not a fault.

### Trainers
Coral routes average 2.0 trainers against our 3.2. There is nothing to add here.

### Menu, bag and movement
The Start menu showed Pack, PokéGear, Save, Options and Exit (no party yet). The bag has six colour coded pocket tabs (items, medicine, balls, TMs, berries, key items). Ours is Crystal's four pocket screen. Holding B runs, which we already have.

### Wild encounters and battles
Not studied. Polished Crystal's `FEATURES.md` lists a Fairy type, newer moves and stats, a physical and special split, natures, unlimited TMs and more. That is Polished's documentation and none of it was checked in Coral.

## Suggestions for Hardcore Crystal (opinion, best value first)

1. **Signs.** Add readable signs and notices to every town and route. A sign is a background event, so it costs no object slot. Put on walls and fences that are already solid, it cannot block anyone. It also suits the dark comedy voice.
2. **One town shaping feature per town.** Extend the `grand` idea in `town.py` beyond the cathedral. A river with two bridges or a shoreline can use the pond blocks we already have, and water is already a wall in this hack.
3. **Break the rectangle frame.** Let water or a thick irregular mass of trees replace part of the straight border.
4. **Some people who walk.** Only in open ground. A wanderer in a one tile gap could trap the player, so every changed town needs the walk tests.
5. **More doors with someone behind them.** We have the room. The free space measured today is 604 KB.
6. **One set piece per road stretch**, built from blocks we already have where possible.
7. **A before and after version of a town.** Coral reuses one layout for two maps with different objects (two cases found). This would suit the tidal wave story.
8. **East and west town exits.** The biggest difference in the numbers and the most work. Only maps with the same tileset can be connected, the guarded exits sit across the top of the street, and the walk tests follow the current shape.

Smaller ideas: object sprites used as moving scenery (Coral's boats), and colour coded bag tabs.

Limits to plan around: at most 15 objects per map, at most 23 distinct outdoor sprites per group, and little tile room. The five area tileset images hold 157 to 184 distinct tiles out of 192, so large new art such as a train or a ship is unlikely to fit without giving something up.

Not worth copying: compressed block data (Coral gets it down to 66%, but we are not short of ROM), extra sprite frames, more route trainers.

## Using their work

Ideas and layout principles are free to learn from. Polished Crystal has no licence file, and its `CREDITS.md` asks to be told about uncredited or unwanted use. Before any of its code or art, or Coral's, goes into Hardcore Crystal, the authors should be asked and credited. Nothing has been copied.
