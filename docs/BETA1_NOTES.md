# Hardcore Crystal, Beta 1 (16 December 2026)

ROMs: `HardcoreCrystal_beta1.gbc` (the game), `HardcoreCrystal_beta1_sampler.gbc` (starts on Tithe Plaza 1 with a level 100 Cthuludon, the kills revealed and the key items in the bag) and `HardcoreCrystal_beta1_ending.gbc` (starts in Judecca with the story flags of the end, every Pokemon in the PC, the Pokedex complete and the player named Chris). The two test ROMs are for looking and not for judging balance. All 82 steps of `tools/hardcore/verify_all.sh` pass on this build (0 failures), run twice, once before and once after the build machine was rebuilt from scratch with RGBDS 1.0.4.

## What changed since alpha 3.5

Sprites. Every one of the 97 new species now has its own front and back picture (95 from the author's pictures, 2 drawn here). Lines imported since 3.5: Muk (Sludgelord, Superfund), Magnemite (Solenoid, Magnetron with three large eyes), Drowzee (Narcolept, Sandman), Ekans (Kingcobra, Basilisk), Growlithe (Hellhound, Gatehound), Hoothoot (Professowl, Emeritus), Spearow (Dreadbeak, Doomtalon) and Nosferatu (Zubat line, fourth stage). Sizes follow the ladder, every line grows by stage. All pictures fit the 49 tile budget.

Title screen. Original HARDCORE CRYSTAL logo, an ADULTS ONLY plate, a MADE WITH CLAUDE line and a hooded runner in place of Suicune. The crystal gem is still the vanilla one.

Dialogue. The ordinary trainers of all five areas now speak in a class voice about their own world, which they live in as everyday life and do not find strange: three clocks and thirty hour Parish Sundays in Tithe City, the Four Valleys and the Wheel in the Commune, skew tickets and genetic grades in the Union, the endless Season in the Lotus Coast, the Stillness and the Queue in Dis. Each class has before fight, beaten and after fight lines (about 750 new lines), drawn once each and never twice. Coverage is partial: about 92 of 126 fighters in Tithe City and about 57 to 66 of 125 in each of the other four areas speak a class voice. The rest still draw from the older shared pools, which do not mention the mangled world.

## Checks

82 of 82 verification steps pass (build, text width, repetition, roster of 248 species, battle budget 633 of 650, rules, AI, nurse, story, crater, ending, walks through all five areas and the side paths). The ending ROM passes the full Pokedex test and every Pokemon in it has Chris as original trainer. `check_names` still reports 21 long name and class combinations, the engine prints the name alone for those.

## Not done, said plainly

* Half of the ordinary fighters in Areas 2 to 5 still use the old shared lines.
* Townsfolk, hermits and signs were not rewritten in the world voice in this build, and kill text is not yet unique per trainer.
* The six winged haloed back picture (`imports/unassigned/togepi_line_lvl75_back.png`) has no species.
* The 39 battle animation sheets are vanilla. Overworld bots, the shade and Finnegan are still older generated drawings. A few vanilla overworld sprites remain in New Bark, Cherrygrove, Route 29, the rival and Mr. Pokemon's house.
* Engine deviations from the Gen 8 target remain open (8 bit damage scaling, rounding order, recoil cap, Struggle recoil, one ply AI), as does the Alleycat leg raise animation.

## Building from a clean clone

A fresh clone needs the palettes built before the first full `make`, otherwise make picks the catch all graphics rule for the Pokemon pictures and stops at Sandshrew. Build `normal.gbcpal` for every species first (`make gfx/pokemon/<name>/normal.gbcpal`), then `make crystal11`.
