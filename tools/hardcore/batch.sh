#!/bin/bash
# Batches: work is staged on separate branches and merged into one compile candidate only when the user commands a compile.
# Rules are in docs/BATCH_RULES.md. usage:
#   batch.sh new NAME "what this batch is"   start batch/NN-NAME from hardcore-crystal and check it out
#   batch.sh commit "message"                commit everything on the current batch (adds the trailers, refuses on a non-batch branch)
#   batch.sh list                            open batches: commits, files touched, and files touched by more than one batch
#   batch.sh check                           trial merge of all open batches in a throwaway worktree, reports conflicts, changes nothing
#   batch.sh merge-all --compile-requested   ONLY after the user said compile: build branch compile-candidate from every open batch, regenerate
#   batch.sh land                            after verify_all passed and the user got the ROM: fast-forward hardcore-crystal, delete merged batches
#   batch.sh drop NAME                       delete a batch branch (only when the user said so)
# Env: HC_REPO (default /home/claude/pokecrystal), HC_SESSION (session link for the trailer), HC_NO_REGEN=1 (skip gen_areas.py, for tests).
set -e
REPO=${HC_REPO:-/home/claude/pokecrystal}
BASE=hardcore-crystal
CAND=compile-candidate
cd "$REPO"
GEN="$REPO/tools/hardcore/batch_generated.txt"
trailer() { printf 'Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>\nClaude-Session: %s' "${HC_SESSION:-https://claude.ai/code/session_UNSET}"; }
is_gen() { grep -v '^#' "$GEN" | grep -v '^$' | while read -r p; do case "$1" in "$p"*) echo y; break;; esac; done | grep -q y; }
batches() { git for-each-ref --format='%(refname:short)' 'refs/heads/batch/*' | sort; }
need_clean() { [ -z "$(git status --porcelain --untracked-files=no | grep -v unexpected_TitheJunction_18_12.png)" ] || { echo "uncommitted changes, commit or stash first" >&2; exit 1; }; }
cmd=${1:-}; shift || true
case "$cmd" in
new)
  NAME=${1:?name}; WHAT=${2:?one line what it is}
  need_clean
  git checkout -q -- unexpected_TitheJunction_18_12.png 2>/dev/null || true
  N=$(batches | sed -n 's#batch/\([0-9]*\)-.*#\1#p' | sort -n | tail -1); N=$(printf '%02d' $((10#${N:-0} + 1)))
  git checkout -q -b "batch/$N-$NAME" "$BASE"
  git commit -q --allow-empty -m "Start batch $N-$NAME" -m "$WHAT

$(trailer)"
  echo "on batch/$N-$NAME"
  ;;
commit)
  MSG=${1:?message}
  B=$(git rev-parse --abbrev-ref HEAD)
  case "$B" in batch/*) ;; *) echo "not on a batch branch ($B)" >&2; exit 1;; esac
  git checkout -q -- unexpected_TitheJunction_18_12.png 2>/dev/null || true
  git add -A
  git commit -q -m "$MSG" -m "$(trailer)"
  git log --oneline -1
  ;;
list)
  for b in $(batches); do
    n=$(git rev-list --count "$BASE..$b"); echo "$b: $n commits, $(git diff --name-only "$BASE...$b" | wc -l) files, last: $(git log -1 --format=%s "$b")"
  done
  echo "-- files touched by more than one batch (hand edited files only):"
  for b in $(batches); do git diff --name-only "$BASE...$b" | while read -r f; do is_gen "$f" || echo "$f"; done; done | sort | uniq -d | sed 's/^/   /'
  ;;
check)
  T=$(mktemp -d); git worktree add -q --detach "$T/w" "$BASE"
  bad=0
  (cd "$T/w"; for b in $(cd "$REPO"; batches); do
     if ! git merge -q --no-ff --no-commit "$b" >/dev/null 2>&1; then
       conf=$(git diff --name-only --diff-filter=U); hand=""
       for f in $conf; do (cd "$REPO"; is_gen "$f") || hand="$hand $f"; done
       if [ -n "$hand" ]; then echo "CONFLICT in $b:$hand"; bad=1; git merge --abort; continue; fi
       for f in $conf; do git checkout -q --ours -- "$f"; git add "$f"; done
     fi
     git -c user.name=batch -c user.email=batch@local commit -q --no-edit -m "trial $b" 2>/dev/null || true
   done; exit $bad) || bad=1
  git worktree remove --force "$T/w"; rm -rf "$T"
  [ $bad = 0 ] && echo "no conflicts in hand edited files" || exit 2
  ;;
merge-all)
  [ "${1:-}" = "--compile-requested" ] || { echo "merge-all only runs after the user commanded a compile: pass --compile-requested" >&2; exit 1; }
  need_clean
  git branch -D "$CAND" >/dev/null 2>&1 || true
  git checkout -q -b "$CAND" "$BASE"
  for b in $(batches); do
    if ! git merge -q --no-ff --no-commit "$b" >/dev/null 2>&1; then
      conf=$(git diff --name-only --diff-filter=U); hand=""
      for f in $conf; do is_gen "$f" || hand="$hand $f"; done
      if [ -n "$hand" ]; then echo "CONFLICT in $b, resolve by hand on that batch:$hand" >&2; git merge --abort; git checkout -q "$BASE"; git branch -D "$CAND" >/dev/null; exit 2; fi
      for f in $conf; do git checkout -q --ours -- "$f"; git add "$f"; done
    fi
    git commit -q --no-edit -m "Merge $b" -m "$(trailer)" || true
    echo "merged $b"
  done
  if [ -z "$HC_NO_REGEN" ]; then
    export PATH=/home/claude/bin:$PATH
    python3 tools/hardcore/gen_areas.py > /home/claude/scratch/gen_areas_merge.log 2>&1 || { echo "gen_areas.py failed, see /home/claude/scratch/gen_areas_merge.log" >&2; exit 3; }
  fi
  git checkout -q -- unexpected_TitheJunction_18_12.png 2>/dev/null || true
  if [ -n "$(git status --porcelain)" ]; then git add -A; git commit -q -m "Regenerate after merging the batches" -m "$(trailer)"; fi
  echo "compile-candidate ready at $(git rev-parse --short HEAD). Next: tools/hardcore/verify_all.sh, then build and send the ROM, then batch.sh land"
  ;;
land)
  git rev-parse -q --verify "$CAND" >/dev/null || { echo "no $CAND branch, run merge-all first" >&2; exit 1; }
  git checkout -q "$BASE"
  git merge -q --ff-only "$CAND"
  for b in $(batches); do git merge-base --is-ancestor "$b" "$BASE" && git branch -d -q "$b" && echo "deleted $b"; done
  git branch -d -q "$CAND"
  echo "hardcore-crystal now at $(git rev-parse --short HEAD); push it with: git push origin hardcore-crystal"
  ;;
drop)
  NAME=${1:?name}; B=$(batches | grep -- "-$NAME\$" | head -1); [ -n "$B" ] || { echo "no such batch" >&2; exit 1; }
  git checkout -q "$BASE" 2>/dev/null || true; git branch -D "$B"
  ;;
*) sed -n 2,16p "$0"; exit 1;;
esac
