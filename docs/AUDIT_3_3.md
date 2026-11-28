# Audit of alpha 3.3 against the user's requests

This audit was asked for on 28 November ("realtime audit now, recheck last 50 messages from me"). Every request the user has made since the 24 November message was checked against the repository as it is now, and where a request could be tested it was tested again rather than trusted from earlier notes. Each item is graded as done, partly done, not done or deferred. Nothing was declined, and the one thing deferred was deferred by the user.

## What was found wrong in my own earlier claims

Three statements in the 3.3 notes were false and are now corrected in docs/ALPHA3_3_NOTES.md, docs/SPRITE_RULES.md and docs/PROGRESS.md. The notes said sixteen streets hold a hut, and the real number is eleven live huts, because the generator folder still carries files for nineteen from earlier runs. The notes said Kingpin measures about 3.8 times the area of Meowth, and measured in filled pixels Kingpin is 1234 against 880 for Meowth, which is about 1.4 times. The notes also said the stage fills make later stages bigger, and measured over the whole roster that holds for only 126 of 186 evolution steps. The Crowley and Amphitheater scenes had no test in the 3.3 verification pass, so that pass proved less than it claimed. Both scenes have tests now and pass, and so do the two door tests, and all four are wired into tools/hardcore/verify_all.sh, which has 62 steps instead of 54.

## Done and checked again

The early game soft lock from Tackle missing is fixed and the accuracy check passes. The endgame ROM holds every Pokémon in the PC with a complete Pokédex and a player named Chris, and the full dex test passes. Finnegan is a distorted humanoid fought on the rim of a burning volcano, and his battle picture is drawn for him. Doors are placed on the building front in the right bay, and walking through and back out works on a 6 by 6 townhouse and on a 4 by 4 house, with the street where it was left. Buildings are taller than before and the insides are bigger, with townhouses carrying halls inside. Building tiles have four wall directions and corners. The Parish is a cathedral with a rectory, a school and an almshouse and no longer reads as one building. The numbers the user fixed still hold under the battle budget check, which covers 500 mandatory kills, at most 650 battles, the tsunami at kill 400 and the five level bands. The Steiner, rival, Crowley and Amphitheater scripted duels each pass and none counts as a kill. Dialogue repeats less, with the hermit repeat rate down from 37 percent to 14.9 percent against a limit of 20, and the variety audit passes in every category. The god mode walker has walked all five areas through the turned runs and reaches all 340 live maps.

Typhoneus and Wyrmking were at 700 and are now at 635 as the user specified, edited directly in the base stats, the roster data and the docs without rerunning the roster generator, and the real ROM rebuilds and passes the roster test with no failures.

## Partly done

The Sinnoh like layout exists but is a first step. One run of lanes per act turns east or west with a bend map either side, and between 14 and 19 of roughly 33 maps per area carry an east or west connection. The roads do not fork or loop back, so the world is closer to Hoenn's bends than to Sinnoh's crossings, and the plazas and cathedral are never rotated. Passing the walker proves reachability and does not prove the layout feels like crisscrossing roads to a player.

Variety is better in dialogue than in geometry. The boutique, the huts and the houses still share the same room shapes with different furniture and different people, and the user said repeated places tire them most. The live hut count is eleven, ten hollows and the forty five Purgatorio recluses are the explorable extras, which is far short of an answer to "a lot to fight but nothing to explore".

The sprites meet some of the rules. Every one of the 97 new species has a picture, eyes have nine moods set per species with a minimum width and veterans carry scars, and Chris has overworld, front, card and back art that agree with each other. The size rule is not met, and the details are in the next section.

Fourth stages are mostly at 600, the two Dragonite and Tyranitar successors are at 635, and the viability audit flags 37 of 62 forms for at least one weakness, mostly too few coverage types. Dandelion has no physical STAB attack at all in its learnset, which is a real gap and not a rounding issue.

The Commune entrance has gate signs and not the glory the user asked for. The Parish is split into buildings but the narthex is still missing.

## Not done

Pokémon do not reliably grow bigger with each evolution. Measured in filled pixels of the front picture, the new third stages average 780 against 1203 for the vanilla second stages and 1436 for the vanilla third stages, the new fourth stages average 1094, and 60 of the 186 evolution steps in the roster do not get bigger. Alleycat at 746 is smaller than Persian at 1164, and Kingpin is nowhere near four times Meowth. Vanilla pictures already fill the 56 by 56 canvas, so meeting the rule needs the new forms drawn fuller and the earlier forms of those lines scaled down, and that has not been done.

Alleycat has no leg raising animation. It has the two frame idle that every generated species gets, while Meowth cycles three frames.

Trainer class battle pictures do not match the overworld sprites. Of 65 classes only Finnegan has his own drawn picture and the rest borrow recoloured vanilla trainer pictures, so the user's rule that overworld and battle sprites must match is broken for 64 classes. The figure painter that draws Chris could draw the others from the same cast recipes, and has not been used for them.

Kris, the female player, still has the vanilla art.

The user's "leftover discontinuities" and "broken mess" were never named concretely, and the audits, the walker and the continuity check find none. Two or three concrete examples from play would let me find what the tools cannot.

## Deferred by the user

The battle engine overhaul to a Gen 8 feel waits until the user says testing of the 3.x alphas is done.

## Order of fixes from here

First the size rule, because it is the most visible sprite complaint and it is measurable, using filled area per stage as the test. Second the trainer class battle pictures drawn from the cast recipes so they match the overworld. Third the Alleycat animation. Fourth coverage gaps in the fourth stages, starting with Dandelion. Fifth geometric variety for interiors and more forks and secrets in the roads, with the Commune gate hall and the narthex.
