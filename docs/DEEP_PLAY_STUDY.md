# Deep play of the reference games

Written from 24 December 2026 after the request to play much farther than the openings. Research only. No game file was changed. Pictures stay in `/home/claude/scratch/refs` and are never committed.

This goes beyond `PRESENTATION_STUDY.md`, which covered openings only.

## How far each game was played

The games were driven by scripts in an emulator. The scripts walk, press A through speech and record every new screen. Nobody watched them in real time, so timing and pacing are read from recorded frames. Battles were fought by pressing A, which tells us how a fight looks and flows but nothing about how hard it is.

Grandia (Parallel Trippers, fan translation) was played from the opening through the school and the old building, into the other world, through the first city, and into the first forest with its boss. No shortcuts were used.

Coral (the 2022 demo) was played from the first town through the starter scene, the first rival fight, two routes and a village. The second route was blocked for the walking script by trainers, so the last leg to Glint City was made by redirecting a door in the emulator's memory. The gym's entry check was also switched off the same way to reach its leader. That skipped a meeting in a grove that the leader refers to, and whatever gives the library card.

## Grandia

### Colour as a story tool
The school and the old building on Earth are drawn in a single pinkish hue. The other world is in full colour from the moment the hero wakes. A later flashback to the school returns to the single hue, so the player knows where and when a memory takes place without being told.

### Getting to the other world
The old building is a block of small one screen rooms with holes in the floor. A tutorial line explains that falling hurts and that holes can be jumped. A scream pulls the player deeper. A vortex takes the friend and then the hero. The screen goes black and the hero's thoughts and then a stranger's voice arrive before any picture does.

### The first city
The city opens on one very large picture, a stone face that the hero walks across. It reads as a place worth remembering. Around it are small rooms with one purpose each, such as a card shop, a machine that sells cards and a teacher who explains the pet creature. One shopkeeper asks again if you refuse, and another character hints that pestering people pays off.

Travel between places is a map with a cursor and short names.

### The forest
The forest teaches its rules through people standing on the path. One explains that matching warp stones carry you between each other. Another explains that stepping on flowers makes mushrooms sink, which opens the way. The story goal is concrete. You need a giant leaf to build a boat, and the boss is the thing eating the leaf. When it dies the leaf is already ruined, so the party has to go south for another. The win still moves the story forward and also costs something.

### Battles
The change into a fight takes about one second. The field shrinks to a rectangle in the middle over half a second while the hero stays drawn on black for under half a second more. A short white flash follows and then the battle screen.

A bar along the bottom shows every fighter moving toward their turn. Skills are drawn as cards with a level, a kind and a target. Two skills can join into a combo with its own name. Enemies sometimes leave behind the skill they used on you, so a slime's gas attack can become yours.

## Coral

### A chain of small errands
The game never shows a locked door without a reason that a person gives you. Leaving the first town gets you stopped and told that a captain wants you. The captain says his brother took the creatures to a lighthouse because they would not wait in the sun. A guard at the next gate will not let you pass until you collect what your mother has for you, and he adds that of course he was not eavesdropping. The first gym wants a library card. Each block is a few lines long and most of them end on a joke.

### Rivals
The starter scene has the player and three others. Each picks in turn and says one thing about their choice, and the last takes the one nobody wanted. The main rival arrives late, sneers, loses and runs off without his Pokédex, which gives the player a reason to walk to the next city.

### Voice
The mother looks at your starter and says "So you picked THAT one." She waits a beat and then says that is okay. A kid in a house announces that blue and pink make purple. A Cubone says "Bone kew bone?" Most houses hold one useful tip or one gift next to one line like these.

### Places
Route 1 is a wide field of grass broken up by ledges, clumps of trees and flower beds, with several ways across. Glint City is a grid around a fountain with benches, planters, street lamps and cherry trees. Its gym is also a library with reading tables between the shelves, and the leader has a history and an opinion about Normal types that he states before the fight.

### Screens
Wild fights use the same flashes and wipe as Crystal. The move box shows the type, the power, the accuracy and the remaining uses.

## Ambrosia

Version 3.2.0 was played from the start through the starter, the first friend fight, the first route and Cherrygrove City. No shortcuts were used.

### Opening
The first thing on screen is a nightmare in which a king of Hoenn punishes traitors. The player wakes, picks a look and a hair colour, and comes downstairs. The parent asks "How much of a hurry are you in?" and that line opens a screen with three speeds for walking and three for battles. The options menu also has a difficulty setting and a switch for extra battle information.

The parent then hands over an Escape Pod and says to use it when stuck or lost.

### Stakes
The lab errand is tied to a war. A champion warns that not all trainers are good. The professor says that if there is a secret weapon that can win a war, Professor Oak will find it. The friend fight at the edge of town opens on a full screen with a large VS and the rival's portrait. The fight can be lost and the story carries on. Afterwards the friend names the whole goal of the game in a few lines, says sorry, hopes you find your father and gives you a music player.

### Helps for the player
The starter walks behind the hero. An aide carries a portable healing machine. The shop in Cherrygrove gives a type chart as a key item. A person in the healing centre says there is a changing room upstairs. The move box shows type, power and accuracy.

### Places
The first route is 60 steps wide and 26 tall with several lanes, ledges, a house in the middle and many people. Cherrygrove has drifting petals.

## DigiCrys

The build dated 11-2-2024 was played from the house through the choice of a partner and one wild fight on the first route. No shortcuts were used.

It keeps the first town, the house, the lab, the route and the professor's lines from Crystal and changes the creature words to DIGIMON. The partner received was Pichimon and the first wild creature was Punimon. The move box says whether a move is physical or special. Over this short stretch the game reads as Crystal with other creatures in it, which shows how little a change of sprites does on its own. New maps and new lines are what make a place feel new.

## What this suggests for Hardcore Crystal

These are opinions and none of them is built.

The cheapest one is the move box. Ours already shows the category, type and PP. Adding power and accuracy is a small change in `MoveInfoBox` in `engine/battle/core.asm`, and it helps most in a hard game where a miss can end a run.

A palette shift for one kind of scene would cost no new art. A flat single hue could mark a memory or the night of the wave.

Gates that a person explains, with a joke, suit this story better than a silent block. The guard who was not eavesdropping is the model for the tone, not a line to copy.

Teach a route's rule through someone standing on it before the player needs the rule.

Let a boss win cost something, as the ruined leaf does.

A type chart as a key item would help a new player plan between fights. Our move list already marks strong and weak moves inside a fight, so this matters less to us than to Ambrosia. A way out for a stuck player matters more in our game than in Ambrosia, because a soft lock ends a beta tester's run.
