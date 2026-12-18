# Pre-release notes: the Beta 1 candidate (NOT released)

Beta 1 is not released. The first candidate ROM (built 16 December) was withdrawn from this branch on 18 December on request, because the battle animations and the unique NPC dialogue were not done. Its files remain on the backup branch claude/work. What follows describes that candidate, then the source changes made since.

ROMs: `HardcoreCrystal_beta1.gbc` (the game), `HardcoreCrystal_beta1_sampler.gbc` (starts on Tithe Plaza 1 with a level 100 Cthuludon, the kills revealed and the key items in the bag) and `HardcoreCrystal_beta1_ending.gbc` (starts in Judecca with the story flags of the end, every Pokemon in the PC, the Pokedex complete and the player named Chris). The two test ROMs are for looking and not for judging balance. All 82 steps of `tools/hardcore/verify_all.sh` pass on this build (0 failures), run twice, once before and once after the build machine was rebuilt from scratch with RGBDS 1.0.4.

## What changed since alpha 3.5 (from the 21 commits between `bbfb2059` and Beta 1)

Measured against alpha 3.5: 783 files changed. 311 of them are Pokemon pictures, 80 are overworld sprite sheets, 210 are generated map files. The battle engine, rules and map layouts are unchanged. The only code change is 14 lines of overworld sprite entries and new sprite constants.

Pokemon pictures (11 to 14 Dec). The 17 fourth stage pictures were imported and the earlier stages shrunk to keep the size ladder. Poliwraith, the Venomoth line (Candlemoth, Pyremoth), the Muk line (Sludgelord, Superfund), Solenoid, Narcolept and Sandman, the Ekans line (Kingcobra, Basilisk), the Growlithe line (Hellhound, Gatehound), the Hoothoot line (Professowl, Emeritus), the Spearow line (Dreadbeak, Doomtalon), Nosferatu (Zubat line, fourth stage) and Foxfire's back came from the author's pictures. Magnetron has the author's six magnet front with three large eyes painted on and the author's pixel picture as its back. 59 painted back views were generated for stage 3 and 4 forms and Typhoneus' back was wired in. At alpha 3.5, 77 species had no back picture of their own. Now every one of the 97 new species has its own front and back (95 from the author's pictures, 2 drawn here). All pictures fit the 49 tile budget and every line still grows by stage.

Overworld sprites (12 Dec). An importer for the author's trainer and NPC pictures, hooded figures with faces, the shade with lit eyes, coloured hair on the long haired figures, and a chibi kit for 61 figures with 14 look alike variants (83 figures in all). Variants are chosen by map, so neighbouring towns do not repeat faces. Object events in the generated maps changed to use them.

Title screen (14 Dec). Original HARDCORE CRYSTAL logo, an ADULTS ONLY plate, a MADE WITH CLAUDE line and a hooded runner in place of Suicune. The crystal gem is still the vanilla one.

Dialogue (15 Dec). The ordinary trainers of all five areas now speak in a class voice about their own world, which they live in as everyday life and do not find strange: three clocks and thirty hour Parish Sundays in Tithe City, the Four Valleys and the Wheel in the Commune, skew tickets and genetic grades in the Union, the endless Season in the Lotus Coast, the Stillness and the Queue in Dis. Each class has before fight, beaten and after fight lines (about 750 new lines), drawn once each and never twice. Coverage is partial: about 92 of 126 fighters in Tithe City and about 57 to 66 of 125 in each of the other four areas speak a class voice. The rest still draw from the older shared pools, which do not mention the mangled world.

## Where the earlier builds are

On GitHub (`newandimprovd/hardcore-crystal`) the `releases/` folder of branch `claude/work` holds every earlier ROM, including alpha 3.5 and 3.5b. Branch `hardcore-crystal` holds alpha 1 to 3.4 and Beta 1. The Beta 1 build is the commit `c22237eb`.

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

## Source changes after Beta 1 (17 to 18 December, in no ROM yet)

Beta 1 is not to be treated as released until the battle animations and the NPC dialogue are done, so the work below is source only until a ROM is commanded.

Battle animations. The 39 Gen 8 moves that reused an older move's animation now have their own (`data/moves/animations_hc.asm`, 41 recoloured effect objects from `tools/hardcore/anim_objs_variants.py`, the BG effect code moved into its own ROM bank to make room). `tools/hardcore/test_move_anims.py` plays a move in the emulator from either side and saves its frames. All 39 were played and looked at frame by frame, eight were redone after that. Hurricane, Gunk Shot, Poison Jab and Aura Sphere are plain but acceptable. The vanilla effect sheets themselves were not redrawn, and the HP bars and text boxes were left as they are.

Battle screens. The move list now carries one marker per damaging move in its last free column: `!` super effective, `▼` not very effective, `×` no effect, nothing for neutral and status moves (`engine/hardcore/move_hint.asm`, called from `MoveSelectionScreen`). It reads the same type chart as the damage code, including the Foresight rows, against the foe's current types, and ignores weather, items and Hidden Power. The up arrow cannot be used because its tile is the HP label during a battle. The move info box still sits on the player's Pokemon, as it does in vanilla Crystal, there is no free space for it elsewhere. The intro slide of both pictures now moves 3 pixels a frame instead of 2 (48 frames instead of 72, same distance, same end positions); the transition swirls themselves are vanilla. Checked in the emulator (`test_battle_ui.py` passes, markers verified with swapped-in moves).

Townsfolk, hermits and signs. About 920 talk scripts and signs now say a second thing that depends on how far the killings have gone. `HC_WorldTier` (`engine/hardcore/story.asm`) returns 0 before 50 kills, 1 from 50 kills, 2 after the tidal wave. At 0 the person says only his own line. At 1 and 2 he adds an event sentence about his area's everyday world, which is neutral enough for anyone to say, and a reaction in the voice of his kind (beggar, choir, suit, clergy, cop, street in Tithe City; hippie, bather, elder, forager, kid, fisher, shaman, birder in the Commune; serf, bot, enforcer, exec, doctor, matchmaker in the Union; tourist, sailor, sunbather, forgotten, lifeguard, waiter, clinician, swimmer in the Lotus Coast; the nine kinds of Dis, which only shows the late tier because Dis is reached through the crater). Hermits have their own reactions in every area. Named recurring people get the event only. Signs get a posted or scrawled addition. The sentences are in `tools/hardcore/areas/world_<area>.py`, dealt per map without repeats (`areas/world.py`, shared text in `data/hardcore/world_text.asm`). 1,331 distinct event and reaction pairs across the 1,677 second boxes, none twice in one map. Checked in the emulator with `tools/hardcore/test_world_remarks.py` on a Tithe talker, a Dis talker and a Dis hut dweller (no extra box at 0 kills, one at 50 and after the wave, only after the wave in Dis).

The "your bag is full", "a prize for the winner" and "another day" lines of hermits, givers and duellists were one sentence each repeated up to 42 times. They are now built from two halves in the voice of each area (`areas/utility_lines.py`), 64 different bag full lines and 36 prize and refusal lines per area. Repeated texts among talkers and signs fell from 326 to 113, mostly the Purgatorio hermit pools and the item use messages of the route gates.

Fighters. Every class voice was shorter than the number of fighters of that class (14 hikers, 7 lines), so the later fighters of a class fell back to the shared pools, which do not mention the world. 533 new before fight and defeat lines in the class voices (`areas/voices_<area>_more.py`, merged by `populate.py`) close the gap in all five areas: 634 ordinary fighters now draw their own class's lines, 630 different before fight texts and 617 different defeat texts. The after fight lines were not extended, because a beaten fighter dies once the killings are known and the line is only heard in the first fights.

Still open: a kill narration unique to each trainer (the death scene is still the quiet or random cause line, bosses have their own) and a look at every kill tier in play.
