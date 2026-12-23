# Dialogue style for the rewrite

Read this before rewriting any game text.

The user's order (23 December 2026) is that the rewritten dialogue stays free of the habits that make text read as machine written, with Wikipedia's "Signs of AI writing" page as the reference. That page did not load in the chat that wrote this file. What follows comes from the condensed versions listed at the end. Check it against the original once it can be opened.

## Earlier orders that still hold

Dialogue has substance. Each person speaks in their own voice and treats their own mangled timeline as everyday life. Variety of dialogue matters more than the number of people. Crude humour stays text only.

## What to take out

Reversals such as "It's not X, it's Y" or "not just X but Y". If the person means Y, they say Y.

Groups of three used for rhythm. A person names as many things as there are.

A polished saying at the end of a speech. A speech stops where that person would stop talking, even on something dull.

Staged run-ups such as "Here's the thing", unless it is the habit of one particular speaker.

Stock words such as delve, tapestry, testament, pivotal, crucial, vibrant and underscore.

Claims about what an event means or how much it matters. A townsperson talks about the thing that happened.

"Serves as" or "stands as" where "is" does the job.

A new synonym each time to avoid repeating a noun. People repeat words.

A trailing "-ing" clause that explains the sentence it hangs from.

Em dashes and emoji.

## What is ordinary speech

The sources were written about encyclopedia prose. A character may say "they say", hedge, ramble or repeat themselves. The likeliest problem in a game is many people talking in the same shape. Read a run of speeches from different people one after another and break up any pattern they share.

## Length and questions

Counted on 24 December 2026, only 1% of our speeches fit in one box, against 44% in Crystal's maps. Ours average 3.2 boxes and 3% contain a question, against 2.2 and 21%. In the rewrite, let many people say one thing and stop, and let some ask the player something. The full count is in `PRESENTATION_STUDY.md` (batch 04).

## Where the text is and how to check it

Edit the text modules and generators in `tools/hardcore/areas/`, never `maps/gen/` or the generated `data/hardcore` files. The first kill narration comes from `tools/hardcore/gen_story.py`. Story scenes are written by hand in `engine/hardcore/`. After editing, run `gen_areas.py`, then `check_text.py` (18 column text box) and `check_variety.py`.

## Sources

1. https://oneaway.io/skills/humanizer
2. https://github.com/iqan-io/humanize-ai-writing
3. https://github.com/Byk3y/no-slop
4. https://en.wikipedia.org/wiki/Signs_of_AI_writing (a short article about the guide)
