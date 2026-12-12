# Gemini sprite list for Hardcore Crystal

This is the list of every evolution form that still needs a proper picture, grouped by line so each family can be generated together and keep one look. There are 67 forms that need art (the old generated ones are weak), and 26 more fourth stages that already work, because they are the vanilla third stage with thorns added, and can be replaced later if you want them better still. Cthuspawn, Cthuludon, Typhoneus and Hellhound are already done and are not in the list.

## Status (3 December)

Pictures imported so far from the three contact sheets and the single images: Placebo, Hospice, Bonekeeper, Ossuary, Narcolept, Sandman, Kingcobra, Basilisk, Sludgelord, Superfund, Gatehound, Professowl, Emeritus, Nosferatu, Magnetron, Solenoid, Hellbound, Perdition, Dreadbeak, Doomtalon, Candlemoth, Pyremoth, Migraine, Aneurysm, Mainframe, Algorithm, Ragecarp, Worldeater, Cleaver, Headsman, Warhorn, Behemoth, Unicorn, Dreadsteed, Berserker, Angerilla, Miasma, Pandemic, Nebulon, Supernova, Amnesiac, Oblivion, Alleycat, Kingpin, Cryoclam, Abysshell, Carapace, Carcinize, Tidebelly, Beachball, Adamantix, Skyscraper, Sentinel, Panopticon, Frostbite, Rimequeen, Tuskdrift, Frostsiren, Mammoth, Iceage, Silkfang, Webweaver, Plaguerat, Ratking, Cordyceps, Sporeking, Kitsune, Foxfire (68 forms), and on 3 December the fourth stages Overgrown, Emberwyrm, Elderwood, Caldera, Wyrmking, Ironclad and Deathroll that replace the thorned placeholders, plus Typhoneus and Hellhound earlier. A second Tyranitar picture was not used because Typhoneus already has yours. Hellbound and Perdition were replaced on 2 December by your skeletal hound and three-headed hound. Backs are derived from your fronts (5 December 2026): mirrored so the figure faces the enemy, with the face and any front-only belly patch wiped so it reads as seen from behind (`backview.json`, `importer.back_view`). They are not painted rear views; a picture named `imports/<name>_back.png` replaces the derived one for that species.

Every line of the list now has a picture of yours. Ratking, Cordyceps and Sporeking have palette overrides (imports/*.json) because their dark fur, white eyes and pink caps turned to mud at 56 px. Kitsune and Foxfire are pale yellow foxes whose body is the same colour as their nine tails, so their thin outline was thickened first with `tools/hardcore/sprites/outlineboost.py` (radius 5 and 3 source pixels, once, on a fresh import) and then given a palette override; without that the fox and its tails merged into one blob.

## Status (12 December)

Poliwraith (Poliwag line, stage 4): your front and your painted back view imported (`imports/poliwraith.png`, `imports/poliwraith_back.png`, 44 tiles). It is the first fourth stage whose back is your own picture and not a derived one. Later the same day the zip of 17 fourth stages arrived (Apparition, Beehemoth, Belladonna, Blacksheep, Cinderwing, Dandelion, Maeldra, Matriarch, Mawbloom, Megawatt, Monolith, Moonqueen, Omniscient, Ravenous, Soporific, Titanfist, Tyrant), each with a front and a `_back`, and all are imported (42 to 49 tiles each). The zip also held a different `poliwraith.png` (a blue Poliwrath with cyan ghost flames, no back). It was not used, the axolotl pair above stays. To fit the size ladder the earlier forms of 17 lines were shrunk (for example Raichu, Machoke, Machamp and the Hoppip line). No generated placeholders remain (`docs/SPRITE_STATUS.md`).

## Still missing a back picture (12 December)

77 species have your front picture but no back picture yet, so the game shows a derived view from behind (the front, mirrored, with the face removed). Every other species has its own back picture or the vanilla one. Send these as `<species>_back.png`.

Stage 3 (34): Sentinel (Furret line), Professowl (Noctowl line), Plaguerat (Raticate line), Dreadbeak (Fearow line), Kingcobra (Arbok line), Cordyceps (Parasect line), Candlemoth (Venomoth line), Silkfang (Ariados line), Alleycat (Persian line), Migraine (Golduck line), Berserker (Primeape line), Adamantix (Steelix line), Hellhound (Arcanine line), Kitsune (Ninetales line), Unicorn (Rapidash line), Hellbound (Houndoom line), Magnetron (Magneton line), Mainframe (Porygon2 line), Bonekeeper (Marowak line), Sludgelord (Muk line), Miasma (Weezing line), Warhorn (Rhydon line), Cleaver (Scizor line), Amnesiac (Slowbro line), Tuskdrift (Dewgong line), Cryoclam (Cloyster line), Carapace (Kingler line), Nebulon (Starmie line), Ragecarp (Gyarados line), Tidebelly (Azumarill line), Narcolept (Hypno line), Placebo (Blissey line), Mammoth (Piloswine line), Frostbite (Jynx line).

Stage 4 (43): Elderwood (Meganium line), Caldera (Typhlosion line), Deathroll (Feraligatr line), Overgrown (Venusaur line), Emberwyrm (Charizard line), Ironclad (Blastoise line), Panopticon (Furret line), Emeritus (Noctowl line), Ratking (Raticate line), Doomtalon (Fearow line), Basilisk (Arbok line), Nosferatu (Crobat line), Sporeking (Parasect line), Pyremoth (Venomoth line), Webweaver (Ariados line), Kingpin (Persian line), Aneurysm (Golduck line), Angerilla (Primeape line), Skyscraper (Steelix line), Gatehound (Arcanine line), Foxfire (Ninetales line), Dreadsteed (Rapidash line), Perdition (Houndoom line), Solenoid (Magneton line), Algorithm (Porygon2 line), Ossuary (Marowak line), Superfund (Muk line), Pandemic (Weezing line), Behemoth (Rhydon line), Headsman (Scizor line), Oblivion (Slowbro line), Frostsiren (Dewgong line), Abysshell (Cloyster line), Carcinize (Kingler line), Supernova (Starmie line), Worldeater (Gyarados line), Beachball (Azumarill line), Sandman (Hypno line), Hospice (Blissey line), Iceage (Piloswine line), Rimequeen (Jynx line), Wyrmking (Dragonite line), Typhoneus (Tyranitar line).

## What to send back

For each form send a front picture and, if you can, a back picture. Any size works, with a transparent or plain white background. The importer undoes integer upscaling, takes the two main colours of the picture, shrinks it to the 56 by 56 front canvas (48 by 48 for the back) and keeps the black outline, so a clean pixel art look with a thick dark outline, flat colours and one accent colour converts best. Gradients, soft shading, glow effects and thin details turn to mush at 56 pixels. The creature is scaled to fill the canvas whatever size you draw it, and the game then shrinks the earlier forms of the line so that every evolution is bigger than the one before it, so you do not need to worry about relative size, only about proportions. Name the files with the species name in lower case, for example kingpin.png and kingpin_back.png, and attach them to the chat. A picture sent for a form replaces the generated one, and a form with no back picture gets a mirrored front as its back until one arrives.

## A style block to paste at the start of every Gemini prompt

Pixel art creature sprite in the style of Game Boy Color era Pokémon games (Pokémon Crystal), front view with a slight three quarter turn, standing pose facing the viewer, one single creature centred on a plain white background, thick clean black outline one pixel wide, flat colour fills with simple hard edged cel shading, only a main body colour, one accent colour, white highlights and black, no gradients, no glow, no anti aliasing, no text, no ground shadow, expressive eyes with an angry or fitting mood, clear details on the face, a readable silhouette. The creature should look like an original monster design, bigger and meaner than the earlier forms of its family.

For the back picture, ask for the same creature seen from behind in the same style, with the same markings and colours.

Each entry below gives the form, its stage, its types, its dex joke (draw the joke where you can), the earlier forms of its line to echo in the design, and the main colours of the line as hex codes so the family looks related. Stage 3 is the nastier teenage step and should be clearly more dangerous than the vanilla form before it. Stage 4 is the boss form and should be the biggest and most menacing of the line, with thorns, spurs, crests, armour or heavier proportions. Do not make a new form the previous form with spikes, give it a different pose and proportions as real evolution lines do.

## Forms that need art


### Chansey line

Earlier forms: Chansey, Blissey. Main colours of the line: body #e76373, accent #942942. Forms in this line: Placebo, Hospice.

1. Placebo, stage 3, Fairy, evolves from Blissey. Dex joke: Eat its egg and feel better. Do not check the lab results.

2. Hospice, stage 4, Fairy/Ghost, evolves from Placebo. Dex joke: It tucks the dying in and says they look great. They always believe it.


### Cubone line

Earlier forms: Cubone, Marowak. Main colours of the line: body #a59c63, accent #845221. Forms in this line: Bonekeeper, Ossuary.

3. Bonekeeper, stage 3, Ground/Ghost, evolves from Marowak. Dex joke: It wears two skulls now. Both were fond of it.

4. Ossuary, stage 4, Ground/Ghost, evolves from Bonekeeper. Dex joke: A bone pile that learned to fight. Its mother's skull still gives terrible advice.


### Drowzee line

Earlier forms: Drowzee, Hypno. Main colours of the line: body #ffce00, accent #ad6300. Forms in this line: Narcolept, Sandman.

5. Narcolept, stage 3, Psychic, evolves from Hypno. Dex joke: It falls asleep mid-sentence and wakes up with your dreams.

6. Sandman, stage 4, Psychic/Dark, evolves from Narcolept. Dex joke: Its pendulum sells dreams in bulk. The refund policy is nightmares.


### Ekans line

Earlier forms: Ekans, Arbok. Main colours of the line: body #94429c, accent #b5214a. Forms in this line: Kingcobra, Basilisk.

7. Kingcobra, stage 3, Poison/Dark, evolves from Arbok. Dex joke: Its hood flares with pride. It has no idea what the hood is for.

8. Basilisk, stage 4, Poison/Dragon, evolves from Kingcobra. Dex joke: One look petrifies. It wears sunglasses at work out of courtesy.


### Grimer line

Earlier forms: Grimer, Muk. Main colours of the line: body #ef10a5, accent #630863. Forms in this line: Sludgelord, Superfund.

9. Sludgelord, stage 3, Poison/Dark, evolves from Muk. Dex joke: It rules landfills like a duke. Taxes are plastic and unspeakable.

10. Superfund, stage 4, Poison, evolves from Sludgelord. Dex joke: A cleanup site that cleans up nothing. The lawsuits are still evolving.


### Growlithe line

Earlier forms: Growlithe, Arcanine. Main colours of the line: body #ffbd39, accent #c63118. Forms in this line: Hellhound, Gatehound.

11. Gatehound, stage 4, Fire/Dark, evolves from Hellhound. Dex joke: Three heads, one leash. All three bark at the mailman and one bites.


### Hoothoot line

Earlier forms: Hoothoot, Noctowl. Main colours of the line: body #946321, accent #5a2931. Forms in this line: Professowl, Emeritus.

12. Professowl, stage 3, Flying/Psychic, evolves from Noctowl. Dex joke: It hoots in lectures that cost forty thousand a year.

13. Emeritus, stage 4, Flying/Psychic, evolves from Professowl. Dex joke: Retired decades ago. Still lectures. Still unpaid. Still right.


### Houndour line

Earlier forms: Houndour, Houndoom. Main colours of the line: body #ff6300, accent #4a218c. Forms in this line: Hellbound, Perdition.

14. Hellbound, stage 3, Dark/Fire, evolves from Houndoom. Dex joke: It howls the future of others. The future is mostly smoke.

15. Perdition, stage 4, Dark/Fire, evolves from Hellbound. Dex joke: A loud pack of one. Where it walks, ash obeys.


### Koffing line

Earlier forms: Koffing, Weezing. Main colours of the line: body #ce52ce, accent #5a2973. Forms in this line: Miasma, Pandemic.

16. Miasma, stage 3, Poison/Ghost, evolves from Weezing. Dex joke: It hangs in the air and lowers property values.

17. Pandemic, stage 4, Poison/Dark, evolves from Miasma. Dex joke: It spreads fast and quietly. Officials call it unprecedented.


### Krabby line

Earlier forms: Krabby, Kingler. Main colours of the line: body #ef8c4a, accent #ef2921. Forms in this line: Carapace, Carcinize.

18. Carapace, stage 3, Water/Rock, evolves from Kingler. Dex joke: It added rocks to its shell. Rocks do not mind.

19. Carcinize, stage 4, Water/Steel, evolves from Carapace. Dex joke: Everything becomes a crab eventually. This one just got there first.


### Magikarp line

Earlier forms: Magikarp, Gyarados. Main colours of the line: body #dece39, accent #4a73d6. Forms in this line: Ragecarp, Worldeater.

20. Ragecarp, stage 3, Water/Dragon, evolves from Gyarados. Dex joke: It is still a fish and it is furious about it.

21. Worldeater, stage 4, Water/Dragon, evolves from Ragecarp. Dex joke: It ate the ocean and then complained about the portion size.


### Magnemite line

Earlier forms: Magnemite, Magneton. Main colours of the line: body #7b8cc6, accent #ff3110. Forms in this line: Magnetron, Solenoid.

22. Magnetron, stage 3, Electric/Steel, evolves from Magneton. Dex joke: Three magnets orbit one mood. The mood is attraction, plus fines.

23. Solenoid, stage 4, Electric/Steel, evolves from Magnetron. Dex joke: Its field erases hard drives, credit cards and unfortunate haircuts.


### Mankey line

Earlier forms: Mankey, Primeape. Main colours of the line: body #ff9463, accent #844229. Forms in this line: Berserker, Angerilla.

24. Berserker, stage 3, Fighting, evolves from Primeape. Dex joke: It stopped calming down in 1999. It has not missed the calm.

25. Angerilla, stage 4, Fighting/Dark, evolves from Berserker. Dex joke: Its rage has an angry agent and a rage lawyer. It beat both.


### Marill line

Earlier forms: Marill, Azumarill. Main colours of the line: body #527bc6, accent #b53921. Forms in this line: Tidebelly, Beachball.

26. Tidebelly, stage 3, Water/Fairy, evolves from Azumarill. Dex joke: It rides every tide at the beach. Lifeguards stopped being surprised.

27. Beachball, stage 4, Water/Fairy, evolves from Tidebelly. Dex joke: It bounces over the pier at sunset. Everyone cheers. No one asks why.


### Meowth line

Earlier forms: Meowth, Persian. Main colours of the line: body #ffe752, accent #634a21. Forms in this line: Alleycat, Kingpin.

28. Alleycat, stage 3, Dark, evolves from Persian. Dex joke: It owns every alley. The rent is your wallet and your dignity.

29. Kingpin, stage 4, Normal/Dark, evolves from Alleycat. Dex joke: The coin on its head is a bribe it forgot to spend. Its tail is legally a gang.


### Onix line

Earlier forms: Onix, Steelix. Main colours of the line: body #8c7bd6, accent #634263. Forms in this line: Adamantix, Skyscraper.

30. Adamantix, stage 3, Steel/Ground, evolves from Steelix. Dex joke: A mining accident that kept growing.

31. Skyscraper, stage 4, Steel/Dragon, evolves from Adamantix. Dex joke: It stands taller than most banks. Birds avoid it, as do regulators.


### Paras line

Earlier forms: Paras, Parasect. Main colours of the line: body #ff4a21, accent #732908. Forms in this line: Cordyceps, Sporeking.

32. Cordyceps, stage 3, Bug/Ghost, evolves from Parasect. Dex joke: The mushrooms steer it now. It has come to like the steering.

33. Sporeking, stage 4, Bug/Ghost, evolves from Cordyceps. Dex joke: A mushroom court with a crab for a horse. Everyone in it agrees. Everyone.


### Ponyta line

Earlier forms: Ponyta, Rapidash. Main colours of the line: body #d6de21, accent #ff2918. Forms in this line: Unicorn, Dreadsteed.

34. Unicorn, stage 3, Fire/Fairy, evolves from Rapidash. Dex joke: Its horn is a glitter cannon. It insists you call it a unicorn.

35. Dreadsteed, stage 4, Fire/Fairy, evolves from Unicorn. Dex joke: A pink horse on fire in the dark. It arrives when you close your eyes.


### Porygon line

Earlier forms: Porygon, Porygon2. Main colours of the line: body #5263c6, accent #ce4a52. Forms in this line: Mainframe, Algorithm.

36. Mainframe, stage 3, Normal/Steel, evolves from Porygon2. Dex joke: It runs on punch cards and old grudges.

37. Algorithm, stage 4, Psychic/Steel, evolves from Mainframe. Dex joke: It decides what you see. It recommends more of itself.


### Psyduck line

Earlier forms: Psyduck, Golduck. Main colours of the line: body #b5add6, accent #425ac6. Forms in this line: Migraine, Aneurysm.

38. Migraine, stage 3, Water/Psychic, evolves from Golduck. Dex joke: The pain gives it power. The power gives everyone else pain.

39. Aneurysm, stage 4, Psychic, evolves from Migraine. Dex joke: It thinks too hard. Nearby clocks burst first. Then nearby thoughts.


### Rattata line

Earlier forms: Rattata, Raticate. Main colours of the line: body #efbd52, accent #8c5200. Forms in this line: Plaguerat, Ratking.

40. Plaguerat, stage 3, Normal/Dark, evolves from Raticate. Dex joke: It carries every disease in the city and shares generously.

41. Ratking, stage 4, Dark, evolves from Plaguerat. Dex joke: Many tails are tied in one knot. They vote. The vote is always bite.


### Rhyhorn line

Earlier forms: Rhyhorn, Rhydon. Main colours of the line: body #7b5a8c, accent #394a21. Forms in this line: Warhorn, Behemoth.

42. Warhorn, stage 3, Ground/Rock, evolves from Rhydon. Dex joke: Charges the way a bad idea does. Straight, fast and into the wall.

43. Behemoth, stage 4, Ground/Steel, evolves from Warhorn. Dex joke: A tank that grew a personality. The personality is mostly horn.


### Scyther line

Earlier forms: Scyther, Scizor. Main colours of the line: body #d64242, accent #39426b. Forms in this line: Cleaver, Headsman.

44. Cleaver, stage 3, Bug/Steel, evolves from Scizor. Dex joke: Both arms are cleavers. Both arms are also in a union.

45. Headsman, stage 4, Bug/Steel, evolves from Cleaver. Dex joke: It does not take sides. It takes heads, with a polite bow.


### Seel line

Earlier forms: Seel, Dewgong. Main colours of the line: body #9cadff, accent #425a94. Forms in this line: Tuskdrift, Frostsiren.

46. Tuskdrift, stage 3, Water/Ice, evolves from Dewgong. Dex joke: It naps on ice floes and floats away. It calls that a vacation.

47. Frostsiren, stage 4, Ice/Fairy, evolves from Tuskdrift. Dex joke: It sings of warm beaches to icebergs. The ships believe it.


### Sentret line

Earlier forms: Sentret, Furret. Main colours of the line: body #bdad21, accent #734a10. Forms in this line: Sentinel, Panopticon.

48. Sentinel, stage 3, Normal, evolves from Furret. Dex joke: It stands on its tail and reports everything. Most of its reports are lies.

49. Panopticon, stage 4, Normal/Dark, evolves from Sentinel. Dex joke: It watches every corner and never blinks. You will behave. You always do.


### Shellder line

Earlier forms: Shellder, Cloyster. Main colours of the line: body #ad52b5, accent #63216b. Forms in this line: Cryoclam, Abysshell.

50. Cryoclam, stage 3, Water/Ice, evolves from Cloyster. Dex joke: It stores things inside for later. The things are bigger than the shell.

51. Abysshell, stage 4, Ice/Dark, evolves from Cryoclam. Dex joke: At the bottom of the sea its pearl reflects a face. The face is wrong.


### Slowpoke line

Earlier forms: Slowpoke, Slowbro. Main colours of the line: body #ff528c, accent #638c5a. Forms in this line: Amnesiac, Oblivion.

52. Amnesiac, stage 3, Water/Psychic, evolves from Slowbro. Dex joke: It forgot its name, its evolution and the reason for its tail.

53. Oblivion, stage 4, Psychic/Dark, evolves from Amnesiac. Dex joke: It forgot everything and was much happier. Doctors are furious.


### Smoochum line

Earlier forms: Smoochum, Jynx. Main colours of the line: body #73107b, accent #ef319c. Forms in this line: Frostbite, Rimequeen.

54. Frostbite, stage 3, Ice/Psychic, evolves from Jynx. Dex joke: Its kisses numb lips and ex-lovers. The ex-lovers recover slower.

55. Rimequeen, stage 4, Ice/Fairy, evolves from Frostbite. Dex joke: Rules a kingdom of frost with perfect posture. Her subjects are statues now.


### Spearow line

Earlier forms: Spearow, Fearow. Main colours of the line: body #b55a21, accent #ff3184. Forms in this line: Dreadbeak, Doomtalon.

56. Dreadbeak, stage 3, Flying/Dark, evolves from Fearow. Dex joke: Its beak has opinions about your face. They are not kind.

57. Doomtalon, stage 4, Flying/Dark, evolves from Dreadbeak. Dex joke: It circles quietly above the road and files paperwork on your last steps.


### Spinarak line

Earlier forms: Spinarak, Ariados. Main colours of the line: body #de5242, accent #7331a5. Forms in this line: Silkfang, Webweaver.

58. Silkfang, stage 3, Bug/Dark, evolves from Ariados. Dex joke: Its web has a login page. Flies keep signing up.

59. Webweaver, stage 4, Bug/Dark, evolves from Silkfang. Dex joke: The web it spins is the actual internet. Please stop asking why it's down.


### Staryu line

Earlier forms: Staryu, Starmie. Main colours of the line: body #d6b500, accent #9c3994. Forms in this line: Nebulon, Supernova.

60. Nebulon, stage 3, Water/Psychic, evolves from Starmie. Dex joke: Its core blinks at night. It is asking for help or ordering takeout.

61. Supernova, stage 4, Psychic/Fire, evolves from Nebulon. Dex joke: It outshines its own funeral and will outlive it.


### Swinub line

Earlier forms: Swinub, Piloswine. Main colours of the line: body #bd8c52, accent #735252. Forms in this line: Mammoth, Iceage.

62. Mammoth, stage 3, Ice/Ground, evolves from Piloswine. Dex joke: Frozen for ten thousand years and still unemployed.

63. Iceage, stage 4, Ice/Ground, evolves from Mammoth. Dex joke: Its steps start glaciers. Climate scientists keep it on speed dial.


### Venonat line

Earlier forms: Venonat, Venomoth. Main colours of the line: body #de52c6, accent #632973. Forms in this line: Candlemoth, Pyremoth.

64. Candlemoth, stage 3, Bug/Fire, evolves from Venomoth. Dex joke: Its wings melt like wax and drip on arsonists' shoes.

65. Pyremoth, stage 4, Bug/Fire, evolves from Candlemoth. Dex joke: It dives into bonfires and leaves wearing the party hat.


### Vulpix line

Earlier forms: Vulpix, Ninetales. Main colours of the line: body #ffff31, accent #947b00. Forms in this line: Kitsune, Foxfire.

66. Kitsune, stage 3, Fire/Fairy, evolves from Ninetales. Dex joke: Its seven tails are for tricks. The eighth is for the bill.

67. Foxfire, stage 4, Fire/Fairy, evolves from Kitsune. Dex joke: Nine tails, nine lives, nine offshore accounts. It never pays tax.


## Fourth stages that already work (optional upgrades)

These are the vanilla third stage grown larger with thorns, spurs and a darker palette. They look consistent with their line, so only replace them if you want a fully new design.

Omniscient (Abra line), stage 4, Psychic, evolves from Alakazam. Dex joke: It knows everything and is exhausted. Do not ask about your future.

Mawbloom (Bellsprout line), stage 4, Grass/Dark, evolves from Victreebel. Dex joke: Its mouth is a garden gate. Visitors are encouraged to stay forever.

Overgrown (Bulbasaur line), stage 4, Grass/Dark, evolves from Venusaur. Dex joke: Its flower holds three mortgages. It evicts anything that stands in the sun.

Cinderwing (Caterpie line), stage 4, Bug/Fire, evolves from Butterfree. Dex joke: Its wings drop burning dust. Cities call it the Great Moth Fire.

Emberwyrm (Charmander line), stage 4, Fire/Dragon, evolves from Charizard. Dex joke: CHARIZARD was never enough. This one burns the sky and then bills it.

Elderwood (Chikorita line), stage 4, Grass/Ghost, evolves from Meganium. Dex joke: A forest wearing a MEGANIUM. Every ring in its trunk is a missing person.

Moonqueen (Cleffa line), stage 4, Fairy/Psychic, evolves from Clefable. Dex joke: It dances in moonlight and cancels meetings. Nations obey its calendar.

Caldera (Cyndaquil line), stage 4, Fire/Dark, evolves from Typhlosion. Dex joke: Its back is a volcano with a gift shop. The gift shop is also on fire.

Wyrmking (Dratini line), stage 4, Dragon/Flying, evolves from Dragonite. Dex joke: DRAGONITE once delivered mail. This one delivers verdicts. The weather agrees.

Apparition (Gastly line), stage 4, Ghost/Dark, evolves from Gengar. Dex joke: It sits on chests at 3 AM. It bills you for the heartbeat.

Monolith (Geodude line), stage 4, Rock/Ground, evolves from Golem. Dex joke: It stands in fields until a cult arrives. Cults always arrive.

Dandelion (Hoppip line), stage 4, Grass/Fairy, evolves from Jumpluff. Dex joke: Blow once and make a wish. It grants one, with fine print.

Maeldra (Horsea line), stage 4, Water/Dragon, evolves from Kingdra. Dex joke: A dragon the size of a harbor. It prefers to be called weather.

Soporific (Igglybuff line), stage 4, Fairy/Normal, evolves from Wigglytuff. Dex joke: Its lullaby ends wars, meetings and consciousness. Nobody remembers which came first.

Titanfist (Machop line), stage 4, Fighting/Steel, evolves from Machamp. Dex joke: Four arms of punishing steel. Its high five sounds like a car crash.

Blacksheep (Mareep line), stage 4, Electric/Dark, evolves from Ampharos. Dex joke: The flock shuns it. It shocks the flock anyway.

Matriarch (Nidoran_F line), stage 4, Ground/Fairy, evolves from Nidoqueen. Dex joke: She rules forty nests and two court cases. Her spikes are for emphasis.

Tyrant (Nidoran_M line), stage 4, Ground/Dark, evolves from Nidoking. Dex joke: He has never lost an argument. The ones he lost were relabeled treason.

Belladonna (Oddish line), stage 4, Grass/Poison, evolves from Bellossom. Dex joke: Beautiful, deadly, and still on the florist's best seller list.

Megawatt (Pichu line), stage 4, Electric, evolves from Raichu. Dex joke: It is the reason your city has rolling blackouts. It likes the blackouts.

Ravenous (Pidgey line), stage 4, Flying/Dark, evolves from Pidgeot. Dex joke: It follows trainers for miles. It is not curious. It is early.

Poliwraith (Poliwag line), stage 4, Water/Ghost, evolves from Poliwrath. Dex joke: The swirl on its belly is a drain. It leads somewhere cold.

Ironclad (Squirtle line), stage 4, Water/Steel, evolves from Blastoise. Dex joke: It fires cannons at anything wet. Its shell was fined for noise.

Deathroll (Totodile line), stage 4, Water/Dark, evolves from Feraligatr. Dex joke: It rolls prey until they confess. The confession is usually bubbles.

Beehemoth (Weedle line), stage 4, Bug/Poison, evolves from Beedrill. Dex joke: A hive that learned to walk. One sting and the whole county sues.

Nosferatu (Zubat line), stage 4, Dark/Flying, evolves from Crobat. Dex joke: Sleeps upside down in cathedrals. Drinks blood, leaves a nice review.
