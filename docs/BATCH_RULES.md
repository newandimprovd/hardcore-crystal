# Batch rules: how work is staged and merged for a compile

The user's order (12 December, standing): do not make a ROM every few minutes, wait for the command. So work is collected in batches and only merged, verified and compiled when the user says to compile. The tool is `tools/hardcore/batch.sh`; this page is the rulebook.

## What a batch is

A batch is one branch `batch/NN-name` cut from `hardcore-crystal`, holding one coherent piece of work: one fix list, one content pass, one set of pictures. A batch holds both the files (pictures, text, data) and the code that goes with them, so it can be merged or dropped as a unit. Keep a batch small enough to explain in one line (the line given to `batch.sh new` becomes its first commit message).

## Rules

1. **All new work goes into a batch**, never straight onto `hardcore-crystal`, from the day Beta 1 was sent. `hardcore-crystal` only moves when `batch.sh land` runs after a compile.
2. **Edit sources, not generated files.** The files listed in `tools/hardcore/batch_generated.txt` (`maps/gen/`, the `area_*` constants and data, the `data/hardcore` files that `gen_areas.py` writes, `spawns.json`, `wild_out.json`, `docs/WILD.md`) are produced by `gen_areas.py`. Change the generator (`tools/hardcore/areas/*.py`), rerun it in the batch to check the result, and let the merge regenerate. If two batches touch generated files, the merge takes either side and regenerates, so a conflict in them is never resolved by hand.
3. **Hand edited files can conflict.** `batch.sh list` shows files touched by more than one batch and `batch.sh check` trial merges everything in a throwaway worktree. Run `check` after each batch is committed. A real conflict is fixed on the later batch (merge `hardcore-crystal` or the earlier batch into it and resolve there), never at compile time.
4. **Never rerun** `gen_roster.py`, `gen_moves.py` or `vanilla.py`; a batch that needs a roster or move change edits `roster_data.py` or the move data by hand and says so in its message.
5. **Test inside the batch, with scratch builds only.** `testbuild.sh` builds a scratch copy and sends nothing. A batch is "ready" when its own checks pass (the relevant `test_*.py` and `check_*.py`), and its commit message lists which ones ran.
6. **Commit often with `batch.sh commit "message"`.** It adds the two trailer lines (`Co-Authored-By` and `Claude-Session`; set `HC_SESSION` to the chat's session link) and restores the tracked test artifact `unexpected_TitheJunction_18_12.png` so it is never committed.
7. **Back up the batches.** `batch.sh` branches live in `/home/claude/pokecrystal`; push them with `git push origin 'refs/heads/batch/*:refs/heads/batch/*'` after each commit session, so a container reset does not lose them. `backup.sh` snapshots only the working tree of the current branch.
8. **Do not merge or compile on your own.** `merge-all` refuses to run without `--compile-requested`, and that flag is passed only after the user's message commands a compile ("compile", "compile when finished"). Ask first when the user said to ask.

## The compile sequence (only after the user commands it)

1. `batch.sh check` and fix any conflict on the batch concerned.
2. `batch.sh merge-all --compile-requested` makes branch `compile-candidate` from `hardcore-crystal`, merges every open batch in number order, runs `gen_areas.py` and commits the regenerated files. `hardcore-crystal` is untouched at this point.
3. On `compile-candidate`: `make -j2 crystal11`, then `tools/hardcore/verify_all.sh` (resume after a pause with `FROM=step_name`). Do not edit the source while it runs. Every step must pass, or the failing batch is fixed and the sequence restarted from step 2.
4. Copy the ROM to `/home/claude/deliverables/`, send it with `SendUserFile`, write the changelog for the build (`docs/<NAME>_CHANGELOG.md`, from the batch messages), and back it up with `backup.sh "msg" /ABSOLUTE/path/to/rom`.
5. `batch.sh land` fast forwards `hardcore-crystal` to the candidate and deletes the merged batches. Then `git push origin hardcore-crystal`.
6. A ROM goes into `releases/` of `hardcore-crystal` only when the user says it is released.

## Batch names that fit the beta reviews

Suggested split once the reviews are in: `crashes` (soft locks and crashes, always first), `rules` (balance, battle rules, AI), `dialogue`, `maps` (layout and exploration), `pictures` (sprites and battle pictures), `engine` (battle screens, speed). One finding per commit, each recorded in `docs/BETA1_REVIEWS.md`.
