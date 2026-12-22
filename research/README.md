# Research ROMs: reference games for visuals, mechanics and map design

Games other people made, kept here to be studied when a design question comes up, the way Grandia: Parallel Trippers was used for its rooms, palettes and sprites. They are read from the player's side (play them headless in PyBoy and take screenshots) or from the ROM itself (tables, tiles, code). Nothing here is part of the Hardcore Crystal build.

Rules: do not copy art, text or maps into the game, study how it is done and make our own. Pictures taken from these ROMs (screenshots, tile sheets, atlases) stay out of the repo (`.gitignore` covers `research/**/*.png`); write findings as text in `docs/`. The ROMs are other people's fan work and the repo is public, so treat them as study copies.

## The six references

| Key in `refstudy/boot.py` | ROM | Where | What it is | Best for |
|---|---|---|---|---|
| `van` | Pokemon Crystal (USA, Europe) Rev 1 | repo root | the base game | the baseline for every comparison |
| `c16` | crystal16-bit.gbc | repo root | a Crystal rebuild with more tiles per screen and a larger tile budget | tile and palette budget, 3D look of towns (`docs/REFERENCE_STUDY.md`) |
| `grandia` | Grandia: Parallel Trippers (translated) | repo root | a GBC original with its own engine | rooms, maps, sprites, palettes (`docs/GRANDIA_ENGINE_STUDY.md`) |
| `ambrosia` | `research/roms/ambrosia-v3.2.0.gbc` | here | Pokemon Ambrosia Version v3.2.0 | see below |
| `digicrys` | `research/roms/digicrys_11-2-2024.gbc` | here | Digimon Crystal Version (2024) | see below |
| `coral` | `research/roms/pokemon-coral-2022-demo-v1.2.gbc` | here | Pokemon Coral Version, 2022 demo v1.2 | see below |

The three older references stay where they are because scripts point at those paths. They can be moved into `research/roms/` later if `boot.py` is updated with them.

## How to read them

* Play from the player's side: `from boot import boot, press, shot` in `tools/hardcore/refstudy/` (`boot("ambrosia")`), then `press(pb, "a")` and `shot(pb, path)`. `drive.py` has key sequences and save states, `tilestats.py` counts tiles, palettes and sprites on screen. Save states and screenshots go in `/home/claude/scratch`, never in the repo.
* Survey the ROM file: `python3 tools/hardcore/refstudy/survey_rom.py ROM` prints the header and checksums, how full each bank is, the species and move name tables when they use Crystal's text, how much of each bank equals vanilla, and the longest text runs.
* Find known routines: `python3 tools/hardcore/refstudy/locate_routines.py ROM` looks for this project's home bank routines (from `pokecrystal11.sym`) inside the target and lists the offsets it finds. This gives a hack without a symbol file a set of anchors to start a disassembly from. `gbdis.py` (`show(rom, offset, length)`) disassembles from there.
* All three are Crystal-lineage (MBC3 with timer, 32 KB save RAM, Crystal's text encoding, Crystal's name entry screen), so the pokecrystal disassembly's names and data formats are the starting guess for every table. A table that does not match is a finding, not an error.

## Measured facts

Common: all three have valid header and global checksums, cartridge type `$10` (MBC3 + timer + RAM + battery) and RAM size code 3.

| | Ambrosia v3.2.0 | Digimon Crystal | Coral demo v1.2 |
|---|---|---|---|
| size | 2 MB, 128 banks | 2 MB, 128 banks | 4 MB, 256 banks |
| header title, CGB flag | `PM_CRYSTAL`, CGB only | `PM_CRYSTAL`, CGB only | `POKECORALV1PKCV`, CGB compatible |
| sha256 (start) | 122826f3 | a333699c | bf75ce62 |
| banks over 90 % used | 69 of 128 | 14 of 128 | 49 of 256 |
| banks (almost) empty | 2 | 6 | 127 |
| 16 byte windows shared with vanilla | 29.6 % | 64.2 % | 9.7 % |
| of the 92 home routines that vanilla matches, found here | 80 (all moved) | 90 (74 moved) | 32 (all moved) |
| banks byte identical to the same bank of vanilla (first 20 banks) | none above 21 % | banks 6, 7 and 12 at 100 %, banks 1, 8, 17 and 18 at 80 to 97 % | none above 3 % |
| species names stored like vanilla | no (BULBASAUR not found) | no (names replaced) | three entries only |
| move name list | not found as vanilla | 251 names, bank 114 | partly, with a leading byte |

What the numbers say: Digimon Crystal keeps the most of vanilla's layout, so Crystal data formats can be read from it directly and a diff against vanilla is meaningful. Ambrosia is a large rebuild (nearly every bank is used) that still shares most of the engine core. Coral is a deep rewrite on a 4 MB cartridge that has half of it still empty.

## Ambrosia Version v3.2.0

* **Seen in play:** title screen reads "Pokemon Ambrosia Version v3.2.0" with a credit line for DrUltimaMan under a golden creature on the logo. The opening is a cutscene with a caped, crowned figure (several recoloured poses), a confirmation question ("Is this your authentic self?") and the player in a redrawn outfit, then the Crystal style bedroom. Text speaks of Hoenn.
* **Strings in the ROM (presence only, not verified as features):** Hoenn (128), Mega, Nature, Ability, Shiny, Frontier, Quest, Fairy, a Pokedex string. A credits style run of words ("Ex Nihilo", "Omniscient", "Ontology", "Make It So", "Speed Run", "Stochastic", "Designate", "Andrew C...") sits at `$d3195`.
* **Look at it for:** cutscene staging and a scripted opening that talks to the player, how a hack splits one engine across a nearly full 2 MB, region content from another generation (Hoenn), a quest system and a frontier.
* **Not measured yet:** map count, trainer count, species count, the move list, how Hoenn is wired into the map groups.

## Digimon Crystal Version (11 February or 2 November 2024, the file name does not say which)

* **Seen in play:** title "DIGIMON Crystal Version" with a 2024 author credit under a dark creature (the name is too small to read in a 160 pixel screenshot). The opening says "People and DIGIMON live together by ... with DIGIMON awaits! Let's go!", shows a green Digimon, and ends in the vanilla bedroom with a recoloured player.
* **ROM facts:** species names are replaced with Digimon names (seen: Tyranomon, Thundermon, Mamemon, Paildramon, Flamedramon, Raidramon). The move list is vanilla's 251 names plus four new ones (Drain Kiss, Iron Head, Dazzle Gleam, Fairy Wind), which fits Fairy type moves that replaced old moves. Strings: Fairy (20), Mega, Digivolve, Safari, Battle Tower, Repel.
* **Look at it for:** how a whole roster is swapped and relabelled without rebuilding the engine, how Fairy was fitted into Gen 2's type chart and move list (our design wants a Fairy type too), evolution by a different rule (Digivolve), because it stays closest to vanilla, a diff against vanilla shows exactly what changed.
* **Not measured yet:** the type chart bytes, the species data, map changes, whether the Digivolve rule needs an engine change.

## Pokemon Coral Version, 2022 demo v1.2

* **Seen in play:** a black notice screen first (a fan made modification of Crystal, not for sale, report scammers), a CORALDEV logo, a demo note ("probably the last before the full release"), a long scripted intro with a professor and a Munchlax, a custom bordered name entry screen, a rival with his own sprite, and a differently furnished bedroom.
* **ROM facts:** mixed case interface text, a version byte of 48, about two thirds of the home routines that vanilla shares with ours are changed or missing, half of the 4 MB is unused. Strings: Fairy, Ability, Nature, Mega, Shiny, Steel, Dark.
* **Look at it for:** a full engine rewrite on a 4 MB MBC3 cartridge, bank layout for a large game, a polished intro and UI frames (notice screen, name entry, demo message), mixed case text on screen.
* **Not measured yet:** species counts, how the added banks are used, battle changes. Maps are covered in `docs/CORAL_STUDY.md`.

## Study queue (do one when a design question needs it, then write it up in `docs/`)

1. Ambrosia: how the opening cutscene is scripted and staged (relevant to our opening and ending).
2. Digimon: the type chart and move changes for Fairy against vanilla (our Fairy request and our changed chart).
3. Digimon: the species data and name tables, to see how a full roster change was stored.
4. Coral: the bank map of the 4 MB ROM and how maps are stored, to compare with our space plan.
5. All three: overworld and town layouts (map blocks, connections, how many exits a town has), measured with the Crystal map header format once the map group table is located with `locate_routines.py`.

## Reference study 2 (map design, encounters, overworld sprites)

Results, numbers and what was not measured are in `docs/REFERENCE_STUDY_2.md`. Short version: Digimon Crystal keeps every vanilla map layout, crystal16-bit changed 38 of 394 maps, Ambrosia has 405 maps of which 214 are new or changed (all 23 towns, 59 of 63 routes), and Coral stores its maps in Polished Crystal's format (decoded later, see `docs/CORAL_STUDY.md`). The survey tools are `tools/hardcore/refstudy/mapscan.py`, `maprender.py`, `sprites_scan.py`, `sprite_sheet.py` and `outdoor_stats.py`.
