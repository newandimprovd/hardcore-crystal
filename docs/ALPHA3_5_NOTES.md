# Hardcore Crystal, alpha 3.5 (Judecca climb, side paths)

Spoilers on purpose, written for the author. This answers the playtest of alpha 3.4: "we need a dungeon similar to Mount Silver leading to Finnegan, Judecca is not a proper town but a dungeon" and "maps seldom branch off to an eastern or western exit". The third point of that message, the overworld sprites, is NOT done (see the end).

ROMs: `HardcoreCrystal_alpha3_5.gbc` (the game), `_sampler.gbc` (Tithe Plaza 1, level 100 Cthuludon, kills revealed, key items), `_ending.gbc` (Judecca summit, every Pokemon in the PC, Chris, story 2). Same spawn settings as 3.4.

## Judecca is a dungeon now
- Behind the boss door of the last Dis camp (DisPlaza7, which keeps its Pokecenter and Mart as the foot camp) three cave floors lead up to the volcano rim where Finnegan stands: `JudeccaCave1` to `3`.
- Each floor is a big Purgatorio style cave (28 blocks, nine chambers, ladders), two or three item balls (Full Restore, Max Revive, Max Elixer, Rare Candy, PP Up), no trainers and no hermits: like Mt. Silver, the danger is the wild Pokemon. Wild tables of stage 2 and 3 forms at levels 97 to 100 with a stage 4 in the rare slot, encounter rate 8 on any floor tile.
- The kill count and the battle budget did not move (640 of 650 battles, no trainer added).
- The third act of the streets is now called PTOLOMEA (the frozen field before Judecca). JUDECCA is the climb and the summit, drawn as a dot on the town map, not a town square.
- Tests: `climb` walks DisPlaza7 to JudeccaCentre through all three floors in the emulator (19 wild fights on the way), check_wild knows cave floors.

## Side paths (maps branch east and west)
- 31 streets (5 to 7 in every area, never two in a row, none on a gate street or a hidden portal street) have a two block gap in the wall that is a map edge. You walk off the road into a side path: east or west on a street that runs north, north or south on a street that runs sideways. Nothing joins the road again, so no side path skips a fight.
- A side path is a small map: a path with a sign at its mouth (40 new sign lines in the voice of each area, never repeated inside an area), a glade with an item ball (a vitamin, PP Up, or a rarer item in the later areas) and, often, a hidden item, a hermit or a house with a person in it (19 new interiors: hermit rooms and homes).
- Tests: `check_spurs.py` (counts, spacing, reciprocal connection, aligned opening, sign and ball, no trainer, no repeated sign) and four emulator walks, one for each direction (north, south, east, west), in and back out. check_continuity and map_reach pass on the 445 generated maps.

## Numbers
- 445 generated maps (405 before), 82 verify steps, all pass. Battles 640 of 650, kills 500.
- Route maps now average 0.6 warps (spur maps hold almost no doors), so the door deficit against Crystal (2.1) is NOT fixed.

## What is not done or only partly done
- Overworld sprites (12 to 13 December): you said trainers and NPCs both, and pointed at the sprites of your other game as the example. I studied how it uses its 16 by 16 pixels (big head, hair in its own colour, eyes, hands) and drew an original chibi kit in that proportion (`art/chibi.py`, `art/chibi_cast.py`). It replaces the drawing of 61 of the 69 figures; the bots, the shade and Finnegan keep the old one. The cast grew from 69 to 83 figures: 14 look-alike variants of the commonest roles (elder, beggar, imp, damned, nun, cop, serf, doctor, lifeguard, elder woman, kid, sailor, choir, suit), applied to 271 NPC lines by a fixed hash so no map layout or random draw changed. The id space limits the cast to 83 ($68 to $ba), because Pokémon sprites now start at $bb and the special values sit at $e0. `art/owimport.py` still lets your own pictures override any figure. See `docs/OVERWORLD_SPRITES.md`.
- Branching is side paths only: no fork that rejoins the road (a loop could skip a trainer) and no map with a real second exit onward. A spur dead-ends.
- A side path has no wild grass or trainers by design.
- Doors and buildings along the streets (0.6 against 2.1), fewer trainers per dungeon floor, the engine deviations of 3.4 (8 bit damage scaling, rounding order, recoil cap, Struggle recoil, one ply AI) and Grimer's third stage size are still open.
- Every new species now has your front and back picture (14 December). The graphics the sprite audit found still vanilla were the title screen (Pokémon logo, Suicune, the 2001 copyright line) and the 39 battle animation sheets.
- Title screen (14 December): the vanilla Pokémon logo, the running Suicune (a legendary, which the game removed) and the copyright line are replaced by an original HARDCORE CRYSTAL logo, an ADULTS ONLY plate, a hooded figure running with red eyes and the line MADE WITH CLAUDE. `tools/hardcore/title/gen_title.py` draws them into `gfx/title/logo.png` and `suicune.png` (the file keeps its old name because the code loads it by that name). The purple crystal behind the logo is still vanilla Crystal's.
