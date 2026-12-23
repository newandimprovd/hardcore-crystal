# Presentation study: dialogue, screen effects and transitions

Written 24 December 2026. The user's order was to study the other GBC games while beta testing runs, and to keep changes for the next major update. Nothing in the game was changed for this file.

## How far to trust this

Grandia: Parallel Trippers (fan translation) was watched from its title through the first classroom scene. Coral, Ambrosia and Digimon Crystal were watched through their openings up to the first room or so. No battle was reached in any of the four, and Grandia past its opening was not seen. Timings are emulator frames, at about 60 to a second. The pictures stay in `/home/claude/scratch/refs/pres`.

## Grandia's dialogue

A speech has a face. A portrait about 48 pixels square sits beside the box, on the left or right depending on who speaks. The box takes the other half of the screen, up to three short lines.

A change of speaker has a rhythm. After the button press the old box and face vanish. About 30 frames pass with nothing but the room. The new face appears, the box follows 9 frames later, and the first letters about 13 frames after that. Letters then type at one every 2 frames. The face arrives before the words do.

The classroom scene moves between several speakers in short turns, with stutters, broken-off lines and trailing dots carrying the voice. The hero's thoughts are shown apart from talk, on a black screen with his face and a box.

## Grandia's transitions and effects

Scene changes use a short white blink, with the screen switched off for a few frames, and quick palette fades from white or black with one dim step in the middle. The title gives way to white, then black, then the hero's face alone, then the box.

The classroom is washed in one pink ramp. `GRANDIA_ENGINE_STUDY.md` shows that this is a palette filter chosen by a single flag, so any room can be turned into a memory or a fever without new art.

Room changes by walking were measured in that same study: a full screen scroll of about 44 frames at edges, and a cut of about 24 frames at doors.

## The other three openings

Coral opens with a notice, then a logo, then a letter on decorated paper that tells the player to listen to what people say. Its rival is introduced by a picture that fades out again.

Ambrosia starts in the middle of the story, with a villain's speech before the player exists, and only then a parent. Its skin tone menu shows the character changing as the cursor moves.

Digimon Crystal keeps Crystal's intro with new pictures.

Polished Crystal's source, which Coral is built on, has the same set of battle transitions as Crystal and no name tags. Coral's own battles were not seen.

## Our own game

Speeches counted from the source (a box is one `text` or `para`):

| | Crystal maps | our generated world |
|---|---|---|
| speeches counted | 3276 | 3737 |
| boxes per speech, mean | 2.2 | 3.2 |
| one box only | 44% | 1% |
| five boxes or more | 7% | 6% |
| speeches with a question | 21% | 3% |

Nearly everyone in our world delivers about three boxes and asks nothing. That sameness is likely to be felt more than any single line.

Our default text speed prints a letter every frame, twice as fast as Grandia.

The engine already has `earthquake`, `showemote`, `pokepic`, fades to and from black and white, and music fade out. Our scripts use earthquake in several places, the emote and fades a few times, and never `pokepic` or the music fade.

## For the next major update (opinion, best value first)

1. Vary speech length in the rewrite. Let many people say one box and stop, and let some ask the player something.
2. Give heavy moments a black screen with narration, as Grandia does for thoughts. The fades and text commands for this exist.
3. Add beats to key scenes: a music fade, a pause, an emote before the words. All of these exist.
4. A face box for the rival, Joyce and the bosses, using trainer pictures we already have. This needs a small new command in the engine, and the room it takes on screen has to be tried.
5. A palette filter for flashbacks and the flooded state. This needs a hook in the palette copy, not yet read.
6. A cold open before the professor, in Ambrosia's manner.

Not studied yet: battle screens and battle effects in the other games, menus beyond the first look, sound.
