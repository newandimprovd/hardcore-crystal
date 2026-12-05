# Sprite rules for the generated creatures

These are the rules the user gave for the sprites of the 97 new species, and how the generator under tools/hardcore/sprites follows them today. They are written down so the beta sprite pass starts from the same ground and nobody has to guess what was asked.

## The rules as given

Pokémon get their look from expressive eyes, and every one of them conveys itself through posture and face details. As a general rule a Pokémon gets bigger as it evolves. Kingpin, the last stage of the Meowth line, should be about four times bigger than Meowth. Fourth stages are bigger and more menacing than the stages before them, some of them centipedal with many limbs or chimeric like a centaur, and the sprites of all 97 new species ship in the beta. The user said they are unhappy with the sprites generally, and called the Alleycat sprite horrendous, so the standard to meet is a recognisable animal first and a menacing one second.

## How the generator follows them

Eyes live in `sprites/rig.py` and the mood of every species is a single table in `sprites/faces.py`. There are nine looks. Angry has a brow slanted down toward the nose and the pupil pulled to the same side. Sly is a smug squint with the lid climbing toward the outer corner. Tired has heavy lids and a bag under the eye. Round is a wide startled eye with a pin prick pupil. Addled has no lid and both pupils pushed toward the nose. Blank is white and lifeless, hollow is two black sockets, and slit and dot are the older animal looks that a few heads still use. Every eye is at least four pixels wide and five when the table marks the species as big eyed, so it still reads at the size of a Game Boy picture. Veterans such as Kingpin, Berserker, Headsman and Tyrant also carry a white scar across the brow.

Growth is the rule that is not met. A stage 3 form is drawn to fill 76 percent of the canvas and a stage 4 form 97 percent, and every creature stands on one shared ground line, but the result measured in filled pixels is that the new stage 3 forms average 780 pixels against 1203 for the vanilla stage 2 forms and 1436 for the vanilla stage 3 forms, while the new stage 4 forms average 1094. Of 186 evolution steps, 60 do not get bigger. Kingpin is 1234 pixels against 880 for Meowth, which is about 1.4 times and not the four times asked for, and Alleycat at 746 is smaller than Persian at 1164. Vanilla pictures already fill their canvas, which tops out at 56 by 56 pixels, so the only honest way to meet the rule is to draw the new forms fuller and to scale the earlier forms of those lines down. That work is open.

Outlines go through a clean up pass in `sprites/toon.py` that removes the lone dither pixels the shading leaves behind, while eyes are left alone. The shading band is narrower than it was, which keeps edges crisp.

## What is still weak

Posture is shaped by the body plan and the recipe parameters and not by the mood table, so a tired creature and an angry one of the same plan still stand the same way. Cat and dog heads read alike from the front, which is why Kingpin looks like a bulldog with a coin on its head. A few palettes are garish, Alleycat's magenta most of all. Typhoneus and Hellhound come from imported author art and do not follow these tables at all. All of these are open for the beta pass.

## Rebuilding

`python3 tools/hardcore/sprites/gen.py all` rebuilds every generated species and skips the ones whose inputs have not changed. `gen.py sheet NAME ...` writes a contact sheet to the scratch folder. The tile budget is 49 changed tiles per picture and the build log prints the tile count of each species, which is currently never above 49.

## The player

Chris is drawn by `tools/hardcore/art/player.py` from the same figure code as the trainers. It writes the overworld sheet, the 56 by 56 front picture, the trainer card picture and the 48 by 48 battle back picture, so all four agree. He is a scruffy man with tired eyes in a jacket, with a duffel over one shoulder and a ball in his hand. Kris, the female player option, is drawn from the same code with long hair (`KRIS` in the same file), and the four pictures were written on 3 December 2026.

## Imported pictures: animation (3 December 2026)
Every imported picture gets three animation frames from `importer.bob_frames`: the top third of the picture bobs by a pixel. A seam bug is fixed: the shifted band used to wrap its top row to the bottom, which drew a white line across the body in frame 3 of every import. An import can also lift a limb by listing it in `imports/<name>.json`, for example Alleycat's back paw: `{"bob": {"limbs": [{"box": [0.55, 0.70, 0.75, 0.89], "dx": [0, 1, 0], "dy": [-3, -6, -3]}]}}`, where the box is given as fractions of the picture's bounding box.

## Back pictures of imported forms (5 December 2026)
77 imported forms had a plain mirrored copy of the front as their back picture; the other 18 new species have rig drawn rear views. The 76 imported forms listed in `tools/hardcore/sprites/backview.json` now get a derived view from behind: the front is mirrored so the figure faces the enemy, and `importer.back_view` wipes the face inside an ellipse (eyes, mouth, teeth, nose and inner lines, plus small patches of the other colour) so the head reads as the back of a head, while the outline, ears, horns, manes and large colour patches stay. A `belly` box turns the pale or accent colour of the front of the body into the body colour. Per picture, `flat` fills the whole face ellipse with one colour (face discs and hoods: Professowl, Ratking, Frostbite, Mammoth) and `fill` names that colour class. Boxes are fractions of the front picture's bounding box and were placed by eye from gridded sheets, so a few are rough (Emberwyrm's thin head keeps its eyes, Solenoid has no face to wipe and is just mirrored). These are honest approximations of a rear view, not painted ones: a figure drawn in profile still shows its side. To replace one, put a finished back picture at `imports/<name>_back.png` (48 by 48 after conversion) and it is used instead.

Size table repair: 18 entries of `sizes.json` (Berserker, Candlemoth, Carapace, Cryoclam, Kingcobra, Magnetron, Miasma, Migraine, Narcolept, Nebulon, Professowl, Ragecarp, Sentinel, Sludgelord, Tidebelly, Tuskdrift, Unicorn, Warhorn) had drifted from the scales their committed fronts were generated at, because `ladder.py apply` was run for later lines without regenerating them. Regenerating them at the drifted values broke the growth rule in 8 lines, so the table now holds the scales that reproduce the committed fronts exactly (checked picture by picture). Do not run `ladder.py apply` on its own: it re-derives every line from the current pictures and drifts again; apply it for a new line and restore the other entries, as the last four batches did.
