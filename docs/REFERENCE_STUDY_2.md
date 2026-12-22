# Reference study 2: how other hacks design maps, encounters and overworld sprites

Written 21 to 22 December 2026 at the user's request ("research the other ROMs on how to design an exciting map and encounters, and how overworld sprites animate and look"). Research only: no game file was changed. Pictures made from the ROMs stay in `/home/claude/scratch/refs`, never in the repo.

Section 1 says how far the numbers can be trusted. Sections 2 to 4 are measured facts. Section 5 lists what was not measured. Section 6 is suggestions for Hardcore Crystal and is clearly opinion, not measurement.

## 1. Method and trust

* Maps are found by structure, not by name: a 12 byte Crystal map attribute record (border, height, width, blocks bank and pointer, script bank and pointer, events pointer, connection flags) whose events block starts with `00 00` and parses cleanly (warps 5 bytes, coord events 8, signs and hidden items 5, objects 13). Object and warp coordinates count tiles, two per block.
* Validation on vanilla Crystal Rev 1: 386 of its 388 maps are found, every record's blocks equal a vanilla map file, zero false hits. A first version compared tile coordinates with the size in blocks and wrongly dropped most big outdoor maps (a status note sent to the user on 21 December said Ambrosia had 119 new layouts; the corrected figure is 214).
* "Layout not in vanilla" means the block bytes are not equal to any vanilla `.blk` file (read from a shallow clone of pret/pokecrystal kept outside the repo). It includes vanilla maps that were edited, so it counts new and changed maps together.
* Map pictures were drawn from the ROM's own tilesets (LZ decompressed) in four grays, so layout can be judged but colours cannot.
* Object type is the low nibble of object byte 7 (0 script or talker, 1 item ball, 2 trainer). Movement code is object byte 3.

## 2. What the ROMs hold

| ROM | maps found | layouts not in vanilla | map area (blocks) |
|---|---|---|---|
| Vanilla Crystal Rev 1 | 386 | 0 | 36,740 |
| Digimon Crystal | 386 | 0 | 36,740 |
| crystal16-bit | 394 | 38 (10 towns, 18 routes, 8 caves, 2 indoor) | 38,230 |
| Ambrosia v3.2.0 | 405 | 214 (23 towns, 59 routes, 27 caves, 11 dungeons, 93 indoor, 1 gate) | 49,335 (+34 % over vanilla) |
| Coral demo v1.2 | 257, read later | not measured | its map format is Polished Crystal's, see `CORAL_STUDY.md` |

So Digimon Crystal has nothing to teach about maps (every layout is vanilla's), crystal16-bit changed a small part, and Ambrosia replaced every town and nearly every route.

## 3. Map design, measured

Vanilla (all 23 towns and 54 routes) against Ambrosia's new towns (23) and routes (59). Reproduce with `python3 tools/hardcore/refstudy/outdoor_stats.py`.

| | vanilla towns | Ambrosia towns | vanilla routes | Ambrosia routes |
|---|---|---|---|---|
| median size (blocks) | 360 | 360 | 180 | 234 |
| maps with an east or west connection | 82 % | 82 % | 57 % | 55 % |
| maps with a north or south connection | 73 % | 69 % | 57 % | 57 % |
| maps with 3 or more exits | 8 | 8 | 3 | 4 |
| objects per map | 6.1 | 9.7 | 6.1 | 10.2 |
| objects per 100 blocks | 2.2 | 3.4 | 2.6 | 3.9 |
| talkers per map | 5.7 | 9.2 | 2.2 | 6.5 |
| trainers per map | 0.2 | 0.3 | 3.2 | 3.2 |
| standing still | 44 % | 44 % | 67 % | 36 % |
| moving (wander, spin, walk) | 48 % | 32 % | 24 % | 15 % |
| movement codes outside vanilla's range | 0 % | 21 % | 0 % | 42 % |
| distinct sprites per map | 4.4 | 5.8 | 3.6 | 4.5 |
| scripted trigger tiles per map | 0.52 | 2.30 | 0.30 | 0.93 |
| maps with at least one trigger tile | 26 % | 78 % | 18 % | 30 % |
| warps per map | 7.3 | 7.7 | 2.3 | 3.0 |

What this says, in order of how clear it is:

1. The shape of Ambrosia's world graph is vanilla's. Its towns and routes have the same share of east and west exits and the same number of junction towns. The difference is not in how maps connect.
2. The difference is what happens on each map. Ambrosia's towns carry 4.4 times as many scripted trigger tiles as vanilla's, and 78 % of them have at least one against 26 %. Its routes carry three times as many talkers, far fewer standing NPCs and 42 % of route objects use movement codes vanilla does not have.
3. Trainer density did not change: 3.2 per route in both, 73 to 74 % of routes with at least one trainer. Sight range is similar (mean 2.5 against 2.7). More Ambrosia trainers do something other than stand still (53 % against 32 %).
4. Ambrosia's extra movement behaviours are a real engine change. Vanilla defines 37 movement codes (0 to 36). Ambrosia's table keeps those 37 entries byte for byte and adds 31 more (codes 37 to 67). 29 of the 31 added entries share one movement function id (28) and differ only in facing, flags and palette bits, which points to variants of one new behaviour. What function 28 does was not determined, because its code was not disassembled.

Maps seen as pictures (half scale, grayscale):

* The three largest new towns are three different shapes: a tall 33 by 15 town whose path winds along a cliff or water edge with houses strung along it, an 18 by 20 forest village whose dirt paths wander between masses of trees, and an 18 by 20 dense grid city with a plaza and what looks like a rail or bridge line. Vanilla towns are mostly one clearing with buildings around it.
* Two of the biggest "routes" are not ordinary routes: a 30 by 30 outdoor area with no connections and 17 warps (clusters of small buildings around open plazas, reached by warp), and a 54 by 10 long route with terrain bands and ledges.

Coral (first look in play; the full study is now in `CORAL_STUDY.md`): the intro passes with about 740 presses of A and Start and ends with the player in the bedroom (the Start presses then open the pause menu, which B closes). From the bedroom start position the way out is right 4, up 2, right 3, up 1 to the stairs. After pressing A through the scene downstairs, it is down 3, left 2, down 4 to the door. The first town is called SUNSET BAY and shows a landmark banner. At about one screen in each direction it is dense with props: houses with blue roofs and flower boxes on their corners, wide pink brick plazas, picket fences, street lamps, flower beds, trees, a brown earth strip with a dark rail edge, and NPCs in several colours. One building seen from inside has a pink carpet entrance and potted plants. Only a few screens were walked.

## 4. Encounters and sprites, measured

Trainers and talkers are in the table above. Beyond that:

* Trainers per route: vanilla mean 3.2, median 3, max 10; Ambrosia mean 3.2, median 3, max 8. Trainer sight range of 4 or more: 20 % against 17 %. Sight range of 1 or 2: 36 % against 50 %.
* Overworld sprites: vanilla's table has 102 entries (74 walking, 12 standing, 16 still). Ambrosia has 106 (82, 12, 12) and crystal16-bit has 108 (82, 10, 16). In Ambrosia 56 sprites are byte for byte vanilla's and 50 are new or edited. In crystal16-bit 9 are new or edited.
* The frame budget did not change. Walking sprites are 24 tiles (six 16 by 16 frames: down, up and left standing, then the walk frames) and the table loads 12 tiles for 94 of Ambrosia's 106 entries, the same as vanilla.
* What changed is the drawing. In the grayscale contact sheet of Ambrosia's 50 changed sprites the heads and hair are individual (spiked hair, tied back hair, twin buns, hats), outfits and silhouettes differ from one NPC to the next, and several characters read as distinct people from the head alone, still inside the 16 by 16 frame. Colours were not examined.

## 5. Not measured

* Wild encounter tables. A scan produced mixed results (real grass tables and other data in the same runs), so no species or level figures are reported.
* Trainer party contents, and how trainer teams are built.
* What Ambrosia's added movement function does, and how its NPCs actually behave in play.
* Coral's trainers and encounters. Its maps, tilesets and sprites were decoded afterwards (`CORAL_STUDY.md`).
* Sprite colours and palettes, and animation timing in play (no emulator capture of the sprite attributes was taken for the new ROMs).
* crystal16-bit and Grandia were not restudied: crystal16-bit's maps are 90 % vanilla, and Grandia was covered in `docs/GRANDIA_ENGINE_STUDY.md`.

## 6. Suggestions for Hardcore Crystal (opinion, not measurement)

These follow from the numbers above and from what the user said about repeated places, branching and "interesting encounters".

1. Spend the effort on per-map content, not on a different graph. Ambrosia reads as livelier because each map carries scripted events and moving, distinct NPCs, while its graph is vanilla's. A target worth testing is about two scripted trigger tiles per town and about one per route, with most towns holding at least one scene.
2. Branching will not appear by itself. Neither vanilla nor Ambrosia branches more than about 55 to 57 % of routes east or west, so the "seldom branches east or west" complaint needs deliberate design in our generator, for example junction towns with three or more exits (35 % of towns in both references) and routes that leave the screen in a direction other than the way the player entered.
3. Give towns different shapes. Ambrosia's three largest towns are a cliff edge strip, a forest village and a grid city. Our repeated places problem is a shape problem as much as a tile problem.
4. Use unconnected set piece areas reached by warp (Ambrosia's 30 by 30 area with 17 warps) for the dungeon style places the user asked for, such as the Mount Silver style approach to Finnegan.
5. Make routes less static. Ambrosia's routes have 36 % standing NPCs against 67 % in vanilla. For the Hardcore Crystal trainers the user's feedback was about conversation and personality, so movement should serve that and not add count.
6. Take Coral's prop density as the art target for the 3D look the user asked for: lamp posts, fences, flower boxes, coloured paths. This is from a few screens of one town.
7. Keep the 6 frame sprite budget and spend the sprite effort on silhouettes (hair, headwear, build), as Ambrosia did for half its roster.

## 7. Reproduce

* `python3 tools/hardcore/refstudy/outdoor_stats.py` prints the section 2 and 3 numbers (needs `git clone --depth 1 https://github.com/pret/pokecrystal /home/claude/scratch/pret-vanilla`, or set `VANILLA_MAPS`).
* `tools/hardcore/refstudy/mapscan.py` finds and parses maps, `maprender.py` finds map headers and the tileset table and draws maps, `sprites_scan.py` finds the sprite table, `sprite_sheet.py` draws the sprites that differ from vanilla.
