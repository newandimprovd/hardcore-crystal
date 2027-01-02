# Where things stand (1 January 2027, read this before the rest)

Newest work is on `batch/13-tithe-maps` (stacked on 07 to 12). Commit and push after every small step: the user is on the free plan and asked that work be saved before the usage limit cuts it off.

The user's words, 31 December: "Again all the screens still go South to North. The map is not bending between areas. Purgatorio is like the oldwalls in Tyranny."

## Done: the roads bend

* Every stretch between two squares now has a heading (`HEADINGS` in `areas/turn.py`). It is drawn going north and turned as one piece, and the squares open on the matching sides.
* Each city went from a strip 3 to 5 times taller than wide to a shape about as wide as tall or wider. `/home/claude/scratch/world/layout.py` draws this from the connection data (scratch folder, rewrite it if gone).
* Tithe City's second square (the debtors' market) now leaves east.
* Cities still join each other through boss room doors, not by road.
* `test_walk.py` follows roads that turn south and opens a gate from whichever side the road arrives.
* Boxes overlap a little on paper in Tithe, Axiom and Lotus. It cannot be seen in play because each road only loads its neighbour. Change `HEADINGS` and walk again if it ever matters.
* All five cities were walked from first square to last in the emulator on 1 January (Tithe from its second square, the first stretch is unchanged), and all 15 hidden doorways entered and left.
* `test_retry.py` loses four story duels on turned squares and goes back. It found that Crowley's chase never replayed after a loss (beta review point 8). Fixed in `flight_duel`.
* The full verification has not been run. Some older tests in it start at fixed spawn points or may assume travel goes north, so expect to repair a few at the next compile.

## The compile gate

Compile only once all 19 points in `docs/BETA1_REVIEWS.md` are done (author, 1 January 2027). Each point has a status line there. Batches 05 and 06 are already merged into batch 13.

## Next, in this order (the 19 points first, point 17 now)

1. Point 17, screen tearing and objects vanishing on a screen change.
2. Points 11, 14, 15, guilt, clashes between people, upset people who move.
3. Points 10, 3, 18, the dialogue rewrite and the pacing.
4. Points 2, 9, 16, maps, events and discovery. This includes redrawing the other Tithe City squares and roads (`areas/handmade.py` is the model).
5. Points 4, 7, 19, a check of every overworld sprite.

Done: points 1, 5, 6, 8, 12, 13.

The corkboard (point 5) is `areas/cork.py` (people, pins and the hooks into talkers), `engine/hardcore/corkboard.asm` (the screen) and `test_cork.py`. Moving the cursor redraws the whole list and its portrait, so a second press made during the redraw can be lost.

Asked for on 31 December and not among the 19: Purgatorio as one old walled network under all the areas, like the Oldwalls in Tyranny (its spires fly the player to any area exit already found, which stands in for Fly), and Ambrosia style invaders.

# Handoff: Hardcore Crystal after Beta 1 (21 December 2026)

Written at the end of the chat that built Beta 1, for the next chat that works on the beta players' reviews. Read this first, then `docs/PROGRESS.md` (older log), `docs/BETA1_CHANGELOG.md` (what is in the build) and `docs/Hardcore_Crystal_complete_idea.md` (the design and the standing rules).

## State

* Game: a hardcore dark comedy total conversion of Pokemon Crystal (Rev 1), clean source edits on pret/pokecrystal at base commit 3bc8daa. Repo: `newandimprovd/hardcore-crystal` on GitHub.
* Branch `hardcore-crystal` is the source of truth, at `6d6ba9ea`. Branch `claude/work` (`a166571f`) is the snapshot backup and holds the release ROMs in `releases/`.
* Beta 1 was compiled and sent to the user on 19 December: `HardcoreCrystal_beta1.gbc`, built from the tree at `05ecc897`, sha256 `7fb1f2001816a848b3f5847cff93ca8d7c0daf781bea498ca8d7618b8b863b93`. It is on `claude/work` with its symbol file. It is NOT in `releases/` on `hardcore-crystal`, because the user has not said to release it there.
* The first Beta 1 candidate (16 December) was deleted by the user's order on 19 December: its files were removed from the history of both branches by rewriting history and force-pushing. Do not bring it back. GitHub may still serve the old commits by hash until it cleans them up, and clones made before then still hold them.
* Full `tools/hardcore/verify_all.sh` passed (83 steps, 0 failures) on the source of Beta 1. Only docs, `verify_all.sh` and `probe_move_menu.py` changed since.
* The user now has beta players' reviews and will give them to the next chat. Triage those first.

## Rules from the user (never break)

* **Never build, deliver or release a ROM unprompted.** Wait for the command ("compile", "compile when finished"). Local test builds with `testbuild.sh` are fine and nothing is sent. Ask before compiling when the user has said to.
* Do not push a ROM into `releases/` on `hardcore-crystal` until the user says it is released.
* Be honest about what is built, skipped and half done. Two corrections already owed and made: the trainer portraits are NOT smaller than vanilla (median 51 px against 54 px), and Cthuspawn and Cthuludon came from the user's Gemini designs, redesigned slightly for the game (the in-game pixel pictures are code drawn from that, see `tools/hardcore/sprites/cthu.py`).
* Never run `gen_roster.py`, `gen_moves.py` or `vanilla.py` again: they overwrite hand work. `gen_areas.py` is safe (about 110 s, regenerates `maps/gen/*.asm` and `data/hardcore/*`).
* Never push to pret. The Grandia: Parallel Trippers pictures must stay out of the repo.
* Commit messages end with the two lines `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>` and `Claude-Session: <the session link of that chat>`.
* `unexpected_TitheJunction_18_12.png` is a tracked test artifact that the tests modify. Run `git checkout -- unexpected_TitheJunction_18_12.png` before committing and never commit it.
* The user is on the free plan with a small window. Work sequentially and economically, no parallel agents, short status messages when asked.
* The user's standing design requests are in the memory file `/areas/pokemon-crystal-hardcore-hack.md`. Key ones: 500 mandatory kills, at most 650 battles, tsunami at kill 400; level bands 5 to 25, 25 to 50, 50 to 75, 75 to 100, 100; free healing only in Cherrygrove; Gen 8 battle feel with Showdown as the oracle; dialogue of substance with each person speaking in their own voice about their own mangled timelines as everyday life; variety of towns, maps and dialogue matters more than NPC count; crude humor stays text only.

## Set up first (two minutes, before any work)

* Run `tools/hardcore/bootstrap.sh check` (and `install` when something is missing). It reports and, with `install`, sets up the folders, both clones, RGBDS 1.0.4, the Python packages, the PATH line, the palette pre-step and a first build. If the container is new, clone the repo first: `git clone -b hardcore-crystal https://github.com/newandimprovd/hardcore-crystal /home/claude/pokecrystal`, then run the script from it. The script was tested by installing everything from scratch in a throwaway folder (clones, RGBDS build, first build, about 4 minutes), and the ROM it built was byte for byte the delivered Beta 1 (same sha256), so builds are reproducible.
* Load the chat tools you will need up front with ToolSearch (`select:Name1,Name2`), for those not callable yet: `SendUserMessage` (short status messages, the user wants one whenever the system says they have not heard from you), `SendUserFile` (ROMs and docs, files in `/home/claude/deliverables/` are not shown automatically), `TaskCreate`, `TaskUpdate`, `TaskGet`, `TaskList` (task list widget), `AskUserQuestion`, and the memory tools `mcp__memory__memory_read`, `memory_append`, `memory_str_replace`. The plan has no browser or scheduled tasks.
* New work goes into batches, see `docs/BATCH_RULES.md` and `tools/hardcore/batch.sh`. Nothing is merged or compiled until the user commands a compile.

## Environment (a fresh container needs all of this)

* Paths are hard coded in the scripts: the working repo at `/home/claude/pokecrystal` (clone branch `hardcore-crystal`), the backup clone at `/home/claude/hardcore-crystal`, scratch at `/home/claude/scratch`, tools in `/home/claude/bin`. Every new shell needs `export PATH=/home/claude/bin:$PATH`.
* RGBDS 1.0.4 (build gbdev/rgbds tag v1.0.4 with cmake, copy rgbasm, rgblink, rgbfix and rgbgfx to `/home/claude/bin`). PyBoy 2.x with pip. Showdown data from the npm package `@pkmn/dex` (already dumped to `tools/hardcore/showdown_moves.json`).
* Clean clone quirk: build `gfx/pokemon/<name>/normal.gbcpal` for every species before the first full `make crystal11`, otherwise make stops at Sandshrew.
* Tool calls over about 120 s time out. Run builds and test runs with `nohup ... &` and poll with `sleep` of at most about 105 s. Background jobs die during long pauses: the Beta 1 verification run was killed twice that way.
* Do not edit the source while `verify_all.sh` runs.

## Commands

* Real ROM: `make -j2 crystal11` gives `pokecrystal11.gbc` (2 MB).
* Test ROM in a scratch copy (takes about 100 s): `tools/hardcore/testbuild.sh NAME TEST_MAP=... TEST_X=.. TEST_Y=.. TEST_MON=.. TEST_LEVEL=.. TEST_STORY=0|1|2|3 TEST_REVEALED=1 TEST_ITEMS=1 TEST_NAME=CHRIS TEST_FULLDEX=1` writes `/home/claude/scratch/NAME.gbc`. Spawn points: `python3 tools/hardcore/spawn.py MapName grass`.
* Full verification: `tools/hardcore/verify_all.sh` (83 steps, 15 to 30 minutes, summary in `/home/claude/scratch/verify/summary.txt`). After a pause killed it, resume with `FROM=step_name tools/hardcore/verify_all.sh`; the test ROMs of the earlier steps must still be in the scratch folder, otherwise start over.
* Backup to GitHub: `tools/hardcore/backup.sh "message" [/ABSOLUTE/path/to/rom]` snapshots the tree onto `claude/work` (a relative ROM path breaks it). Source goes to `hardcore-crystal` with an ordinary `git push origin hardcore-crystal`.
* Emulator tests use PyBoy through `tools/hardcore/gbtest.py` (class `T`: `poke`, `mem`, `tick`, `shot`, symbol lookup). Examples: `test_battle_ui.py` (battle screens, `SHOTS=dir`, `SAVESTATE=file`), `probe_move_menu.py` (move menu markers with swapped in moves), `test_world_remarks.py ROM FACING` (kill-tier remarks), `test_walk.py`, `test_move_anims.py`.
* Text and data checks: `check_text.py` (line width, repeats), `check_variety.py`, `check_names.py`, `check_spurs.py`, `audit_npc_lines.py` (how many scripts have the kill-tier branch, repeated texts), `battle_budget.py`.

## How the game is built (map of the source)

* Engine changes: `engine/hardcore/*.asm` (story, kill counter, trainer death in `trainer_death.asm`, `story.asm` with `HC_WorldTier` and `HC_StoryDispatch`, `move_hint.asm` for the move list markers). Battle changes in `engine/battle/core.asm`, `effect_commands.asm`, `sliding_intro.asm`. Move animations: `data/moves/animations_hc.asm`, `bg_effects.asm`, `tools/hardcore/anim_objs_variants.py`.
* Maps and text are generated: `tools/hardcore/gen_areas.py` runs the modules in `tools/hardcore/areas/` (`builder.py`, `named.py`, `huts.py`, `purg.py`, `specials.py`, `populate.py`, `emit.py`) and writes `maps/gen/*.asm`, `data/hardcore/area_text.asm` and `data/hardcore/world_text.asm`. Edit the generator and rerun, never the generated files.
* Fighter voices: `areas/populate.py` (`VOICES` per area and class) merges `areas/voices_<area>_more.py`. Utility lines (bag full, prize, refusal): `areas/utility_lines.py`.
* Kill-tier remarks: `areas/world.py` rewrites talker and sign scripts to call `HC_WorldTier` (0 below 50 kills, 1 from 50 kills, 2 after the tidal wave) and picks event plus reaction text pairs from `areas/world_<area>.py` (`EVENTS`, `REACT`, `SIGNS`, `GROUPS`). There is no `ifgreater` in this ROM's script macros, only `ifequal`.
* Roster: `tools/hardcore/roster/` (`roster_data.py`, `roster_out.json`; entry flag `new` marks the 97 new species, `name` is the species and `gfx` the reused vanilla slot name). Types are by the roster design (for example Oddish is mono Grass on purpose). Pictures: `tools/hardcore/sprites/` with the user's imports in `sprites/imports/`.
* Research ROMs (Ambrosia, Digimon Crystal, Coral demo, plus vanilla, crystal16-bit and Grandia): `research/README.md` with the catalog, the tools (`refstudy/survey_rom.py`, `locate_routines.py`, `boot.py`) and a study queue. Their pictures stay out of the repo.
* Docs worth knowing: `WORLD_BIBLE.md`, `ROSTER.md`, `SPRITE_RULES.md`, `SPECIAL_ENCOUNTERS.md`, `BATTLE_ENGINE_STUDY.md`, `DEBUGGING_NOTES.md`, `MAP_DESIGN_NOTES.md`.
* Gotchas learned: `text_asm` blocks must preserve bc and return hl; a text string needs `@` before `text_asm`; tile $61 (the up arrow) is the HP label during battle, so it cannot be drawn in the move list; fragment labels shared across objects need `::`; the map objects need deleting and recopying after a change; the death scene is `trainer_death.asm` (ordinary trainers die quietly 6 in 7, bosses have a class keyed script).

## Open items (from the changelog and the chat)

* A kill narration unique to each trainer is not built. Design idea: a table keyed by trainer class and id, text made from the class's manner and the area's coda with the name inserted, printed through a far text or a wram buffered text from `HC_DeathMode`; needs about 560 short lines.
* After fight lines were not extended: a beaten fighter dies once the killings are known, so the line is only heard in the first fights.
* About 34 Purgatorio talker texts still repeat (mostly hermit pools).
* The move info box covers the player's Pokemon in the move list (vanilla placement, no free room). HP bars, text boxes and transition swirls are vanilla; the vanilla effect sheets were not redrawn.
* Overworld bots, the shade and Finnegan are older generated drawings; a few vanilla overworld sprites remain in New Bark, Cherrygrove, Route 29, the rival's room and Mr. Pokemon's house. The winged haloed back picture `imports/unassigned/togepi_line_lvl75_back.png` has no species.
* Engine deviations from the Gen 8 target: 8 bit damage scaling, rounding order, recoil cap, Struggle recoil, one ply AI.
* Informational only: the physical or special split moves Drain Punch, Brick Break, Bullet Punch, Ice Shard, Aqua Jet and Shadow Claw were not observed in the split test's sample.

## Suggested start for the next chat

1. `tools/hardcore/bootstrap.sh install`, `git fetch && git status` in `/home/claude/pokecrystal`, check that `make -j2 crystal11` builds and that the ROM's sha256 matches the one above (the build should be reproducible while only docs and tools change).
2. Take the beta reviews from the user and write them into `docs/BETA1_REVIEWS.md`, one line each, tagged as crash or soft lock, rules or balance, content or dialogue, visuals, or wish.
3. Open a batch per kind of work (`batch.sh new crashes "..."`), reproduce crashes and soft locks first with `testbuild.sh` spawns and the emulator, fix them, then balance, then content. Each fix gets a regression check where one fits.
4. On the user's compile command only: `batch.sh merge-all --compile-requested`, `verify_all.sh`, send the ROM and changelog, `batch.sh land` (full sequence in `docs/BATCH_RULES.md`).
