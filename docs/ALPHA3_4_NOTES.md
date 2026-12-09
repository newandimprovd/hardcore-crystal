# Hardcore Crystal, alpha 3.4 (map audit, waystations, roadside homes, engine passes, imported sprites)

This file has spoilers on purpose and is written for the author. It says what was built, how it was checked, and what was not done or only half done.

The ROMs are `HardcoreCrystal_alpha3_4.gbc` (the game), `HardcoreCrystal_alpha3_4_sampler.gbc` (starts on Tithe Plaza 1 with a level 100 Cthuludon, the kills revealed and the key items in the bag) and `HardcoreCrystal_alpha3_4_ending.gbc` (starts in Judecca with the story flags of the end, every Pokemon in the PC, the Pokedex complete and the player named Chris). The two test ROMs are for looking and not for judging balance. The generator and 71 automatic checks (`tools/hardcore/verify_all.sh`) pass on this build.

## Maps (the part to test first)

I compared our maps with vanilla Crystal (`tools/hardcore/map_metrics.py`, numbers in `docs/MAP_DESIGN_NOTES.md`). The 500 mandatory kills stay, so the maps grew instead of the fights shrinking.
- Streets are 16 blocks wide (12 before) and a quarter longer. A street is 289 blocks on average (Crystal routes 231) and has 1.37 trainers per 100 blocks (Crystal 1.60, ours was 2.14).
- Purgatorio floors are 28 x 28 or 28 x 30 blocks (20 x 20 before). The whole game is 640 of the 650 battles you allowed.
- Waystations: a Pokecenter in a glade house on the road. Every stretch between two plazas has one and the stretches of three streets have two where there is room, 40 in all. They charge like every nurse outside Cherrygrove (40 gold per level plus 200) and the door is a respawn point, so a whiteout puts you back on the road. Fights between two places to heal: median 7 (was 16, Crystal 6), worst stretch 16.
- Roadside homes: 27 glade houses with one or two people who only talk, in the voice of their area (71 new lines in five voices). 5 glade houses are still hermit rooms with a gift.
- Houses on streets that turn a corner work now (the turn used to scramble the house blocks).
- The generator is deterministic now: held items of two type trainers' Pokemon used to change on every run.

## Battle engine (three passes, Showdown rules as the oracle)

Pass 1 and 1b: critical hits, burn, paralysis, sleep, confusion, freeze, Protect, sandstorm, priority order, Hidden Power, Waterfall flinch and 51 moves follow Generation 8. Pass 2: the enemy AI plays fair (no peeking). Pass 3: Spikes with three layers, Rapid Spin raises Speed and clears every layer, recoil as 1/4 or 1/3 rounded to the nearest HP, Flare Blitz and the three Fangs (separate status and flinch rolls), trapping moves do 1/8 for four or five turns.

## Sprites

97 new species in all (`All 97 new Pokemon` doc). The pictures of the author's Gemini sheets are imported for the lines listed in `docs/GEMINI_SPRITE_LIST.md`; about 18 species (36 pictures) are still generated placeholders and the 18 fourth stages wait for the author's fronts. The back pictures of the imported forms are derived by script from the fronts, not drawn. Kris, the female player, has her own art, and the 92 trainer classes have full figure battle pictures. I did not look at Kris or the trainer pictures in the running game, so check those.

## What is not done or only partly done

- Doors: a route map has 0.7 doors against 2.1 in Crystal. Classic gate houses on the road would add some, but a street would need a door at its south end too.
- Dungeons: 0.87 trainers per 100 blocks, Crystal 0.44. Fewer fights per floor would need more floors.
- Engine deviations left: damage is still scaled to 8 bits when a stat is above 255, the order of random roll, STAB and type rounding differs from Showdown by at most a point or two, recoil is not capped by the target's remaining HP, Struggle recoil, and the AI looks one move ahead only.
- Grimer's third stage is smaller than Muk.
- `docs/SPRITE_DESIGN.md` is not updated.
