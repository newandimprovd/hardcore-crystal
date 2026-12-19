# Hardcore Crystal Beta 1: changelog

Build: `HardcoreCrystal_beta1.gbc`, 2 MB, built from the source tree at commit `05ecc897` of branch `hardcore-crystal` (the commit was `535aa3a5` before the history rewrite of 19 December). Compared against Alpha 3.5, 1,028 files changed: 311 Pokemon pictures, 80 overworld sprite sheets, 424 generated map files, 190 generator and test files, and 10 engine and data files. The battle rules, the roster of 248 species and the map layouts are unchanged from Alpha 3.5.

The first Beta 1 candidate (built 16 December) was deleted on 19 December, including its sampler and ending ROMs and its place in the git history of both branches. This build replaces it.

## Battle

* **Own animations for 39 moves.** The 39 Gen 8 moves that reused an older move's animation now play their own (`data/moves/animations_hc.asm`, 41 recoloured effect objects). Every one was played in the emulator and looked at frame by frame, eight were redone after that. Hurricane, Gunk Shot, Poison Jab and Aura Sphere are plain but acceptable.
* **Effectiveness markers in the move list.** Each damaging move shows `!` when it is super effective against the foe, `▼` when it is not very effective and `×` when it has no effect. Neutral moves and status moves show nothing. It reads the same type chart as the damage code, including Foresight, against the foe's current types. It does not know about weather or items, and Hidden Power shows nothing.
* **Faster intro.** The two pictures slide in at 3 pixels a frame instead of 2, so the entry takes 48 frames instead of 72 and lands in the same place.

## Dialogue

* **Townsfolk, hermits and signs change with the killings.** About 920 talk scripts and signs say a second thing after 50 kills and a different one after the tidal wave. Each is an event of that area's everyday world followed by a reaction in the voice of that kind of person. Before 50 kills nobody says anything new. There are 1,331 distinct pairs and none repeats within one map. Dis only shows the late tier, because it is reached through the crater.
* **Fighters speak for their own class.** 533 new before fight and defeat lines close the gap where a class had fewer lines than fighters. All 634 ordinary fighters now draw from their class voice: 630 different before fight texts and 617 different defeat texts.
* **Bag full, prize and refusal lines are no longer one sentence repeated.** They are built from two halves per area, 64 bag full lines and 36 prize and refusal lines each. Repeated talker and sign texts fell from 326 to 113.
* **The world is mentioned as everyday life.** Ordinary trainers talk about their own mangled timelines as something they live in and do not find strange: three clocks and thirty hour Sundays in Tithe City, the Four Valleys and the Wheel in the Commune, skew tickets in the Union, the endless Season on the Lotus Coast, the Stillness and the Queue in Dis.

## Graphics (since Alpha 3.5)

* **Pokemon pictures.** All 97 new species now have their own front and back picture (95 from your pictures, 2 drawn here). The 17 fourth stage pictures are in and the earlier stages were shrunk to keep the size ladder. Every picture fits the tile budget and every line still grows by stage.
* **Overworld sprites.** Importer for your trainer and NPC pictures: hooded figures with faces, the shade with lit eyes, coloured hair, and a chibi kit for 61 figures with 14 look alike variants (83 figures in all), chosen by map so neighbouring towns do not repeat faces.
* **Title screen.** Original HARDCORE CRYSTAL logo, an ADULTS ONLY plate, a MADE WITH CLAUDE line and a hooded runner in place of Suicune. The crystal gem is still the vanilla one.

## Checks

All 83 steps of `tools/hardcore/verify_all.sh` pass with 0 failures on this source: the build, text width and repetition, the roster, the battle budget (633 of 650), rules, AI, nurse, story, crater, ending, hut and home, the Pokedex test, and walks through all five areas and their side paths. The run was cut in two by a pause (steps 1 to 35, then 36 to 83, both on the same source). The battle screen test passed on the build with the markers and the faster slide. One check is informational only: six physical or special split moves (Drain Punch, Brick Break, Bullet Punch, Ice Shard, Aqua Jet, Shadow Claw) were not observed in its random sample.

## Not done

* The move info box still covers your Pokemon in the move list, as in vanilla Crystal, because there is no free space for it elsewhere. The HP bars, the text boxes and the transition swirls are vanilla, and the vanilla effect sheets were not redrawn.
* The death scene is still the quiet or random cause line for ordinary trainers (bosses have their own). A kill narration unique to each trainer is not built.
* After fight lines were not extended. A beaten fighter dies once the killings are known, so the line is only heard in the first fights.
* About 34 Purgatorio talker texts still repeat.
* Overworld bots, the shade and Finnegan are still older generated drawings. A few vanilla overworld sprites remain in New Bark, Cherrygrove, Route 29, the rival's room and Mr. Pokemon's house.
* The six winged haloed back picture (`imports/unassigned/togepi_line_lvl75_back.png`) has no species.
* Engine deviations from the Gen 8 target are still open: 8 bit damage scaling, rounding order, recoil cap, Struggle recoil and the one ply AI.

## Building from a clean clone

A fresh clone needs the palettes built before the first full `make`, otherwise make picks the catch all graphics rule for the Pokemon pictures and stops at Sandshrew. Build `normal.gbcpal` for every species first (`make gfx/pokemon/<name>/normal.gbcpal`), then `make crystal11`.
