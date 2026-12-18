#!/usr/bin/env python3
"""Plays moves in the emulator and writes the frames of each move animation as a filmstrip, so a bespoke animation can be looked at instead of guessed.
Needs a battle-menu savestate (SAVESTATE=path test_battle_ui.py TESTROM saves one).  For each move the savestate is loaded, the first move slot of our
#MON is overwritten with the move, the enemy gets a pile of HP so nothing faints, FIGHT and the first move are pressed, and every 2nd frame is kept
from the first frame the animation engine has an object or a background effect up until it has been idle for a while.
usage: test_move_anims.py TESTROM STATE OUTDIR MOVE [MOVE ...]   (MOVE as the constant name, e.g. DRAGON_CLAW; the word ALL means every move)
env: FRAMES=12 (frames per strip), COLS=4, SCALE=1, TRY=6 (retries when the move misses), ENEMY=1 (the enemy uses the move instead of us)"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gbtest  # noqa: E402
from PIL import Image  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
FRAMES = int(os.environ.get("FRAMES", "12"))
COLS = int(os.environ.get("COLS", "4"))
SCALE = int(os.environ.get("SCALE", "1"))
TRY = int(os.environ.get("TRY", "6"))


def move_ids():
    ids = {}
    n = -1
    for line in open(os.path.join(ROOT, "constants/move_constants.asm")):
        m = re.match(r"\tconst (\w+)", line)
        if m:
            n += 1
            ids[m[1]] = n
    return ids


def active(t):
    """Is anything of the animation engine up (an object slot or a background effect)?"""
    pb = t.pb
    base = t.sym["wActiveAnimObjects"][1]
    for i in range(10):
        if pb.memory[5, base + i * 0x18]:
            return True
    bg = t.sym["wActiveBGEffects"][1]
    for i in range(5):
        if pb.memory[5, bg + i * 4]:
            return True
    return False


def play(t, state, mid, tries=TRY):
    """Returns the frames (PIL images) of the animation of move id MID, or [] if it never showed."""
    pb = t.pb
    for attempt in range(tries):
        with open(state, "rb") as f:
            pb._pb.load_state(f)
        t.tick(5 + attempt * 7)  # moves the random numbers, so a miss can be retried
        t.poke("wOptions", t.mem("wOptions") & 0x7F)  # the test ROMs turn the battle scene off; the animations are what is looked at here
        t.poke("wBattleMonMoves", mid)
        t.poke("wBattleMonPP", 30)
        hp = t.sym["wEnemyMonHP"]
        mx = t.sym["wEnemyMonMaxHP"]
        pb.memory[hp[0], hp[1]] = 0x03
        pb.memory[hp[0], hp[1] + 1] = 0xE7
        pb.memory[mx[0], mx[1]] = 0x03
        pb.memory[mx[0], mx[1] + 1] = 0xE7
        pb.button("a", 4)
        t.tick(40)
        pb.button("a", 4)
        frames = []
        started = False
        idle = 0
        oam = t.sym["wShadowOAM"][1]
        for i in range(1800):
            pb.tick(1, True)
            if active(t):
                started = True
                idle = 0
            elif started:
                idle += 1
            if started:
                # frames with sprites of the animation up are the ones worth looking at
                sprites = sum(1 for k in range(40) if 0 < pb.memory[oam + k * 4] < 160)
                frames.append((sprites, pb.screen.image.convert("RGB").copy()))
            if started and idle > 40:
                break
            if not started and i % 12 == 11:
                pb.button("a", 2)
        shown = [im for sp, im in frames if sp]
        if started and len(shown) > 3:
            return shown
    return []


def play_enemy(t, state, mid):
    """Same as play() for a move used by the enemy: the enemy's four slots all get the move, our own first slot gets a status move, and the last
    animation that showed (the enemy moves after us when we are quicker; the strip is of whichever came last) is returned."""
    pb = t.pb
    with open(state, "rb") as f:
        pb._pb.load_state(f)
    t.tick(5)
    t.poke("wOptions", t.mem("wOptions") & 0x7F)
    ids = move_ids()
    t.poke("wBattleMonMoves", ids["TAIL_WHIP"])
    t.poke("wBattleMonPP", 30)
    for i in range(4):
        t.poke("wEnemyMonMoves", mid, i)
        t.poke("wEnemyMonPP", 30, i)
    hp = t.sym["wBattleMonHP"]
    pb.memory[hp[0], hp[1]] = 0x03
    pb.memory[hp[0], hp[1] + 1] = 0xE7
    mx = t.sym["wBattleMonMaxHP"]
    pb.memory[mx[0], mx[1]] = 0x03
    pb.memory[mx[0], mx[1] + 1] = 0xE7
    pb.button("a", 4)
    t.tick(40)
    pb.button("a", 4)
    segs = []
    cur = []
    started = False
    idle = 0
    oam = t.sym["wShadowOAM"][1]
    for i in range(2600):
        pb.tick(1, True)
        if active(t):
            started = True
            idle = 0
        elif started:
            idle += 1
        if started:
            sprites = sum(1 for k in range(40) if 0 < pb.memory[oam + k * 4] < 160)
            if sprites:
                cur.append(pb.screen.image.convert("RGB").copy())
        if started and idle > 40:
            if len(cur) > 3:
                segs.append(cur)
            cur = []
            started = False
            idle = 0
        if not started and i % 12 == 11:
            pb.button("a", 2)
    return segs


def strip(frames, path):
    n = min(FRAMES, len(frames))
    pick = [frames[round(i * (len(frames) - 1) / max(1, n - 1))] for i in range(n)]
    w, h = pick[0].size
    rows = (n + COLS - 1) // COLS
    sheet = Image.new("RGB", (COLS * w * SCALE, rows * h * SCALE), (255, 0, 255))
    for i, im in enumerate(pick):
        if SCALE != 1:
            im = im.resize((w * SCALE, h * SCALE), Image.NEAREST)
        sheet.paste(im, ((i % COLS) * w * SCALE, (i // COLS) * h * SCALE))
    sheet.save(path)


def main():
    rom, state, out = sys.argv[1:4]
    names = sys.argv[4:]
    ids = move_ids()
    if names == ["ALL"]:
        names = [n for n in ids if n != "NO_MOVE"]
    os.makedirs(out, exist_ok=True)
    t = gbtest.T(rom)
    t.pb.hook = None
    enemy = os.environ.get("ENEMY") == "1"
    for n in names:
        if enemy:
            segs = play_enemy(t, state, ids[n])
            for i, seg in enumerate(segs):
                strip(seg, os.path.join(out, f"{n}_{i}.png"))
            print(f"{n}: {len(segs)} animations, frames {[len(x) for x in segs]}")
            continue
        fr = play(t, state, ids[n])
        if not fr:
            print(f"{n}: no animation seen")
            continue
        strip(fr, os.path.join(out, f"{n}.png"))
        print(f"{n}: {len(fr)} frames with sprites of animation")
    t.stop()


if __name__ == "__main__":
    main()
