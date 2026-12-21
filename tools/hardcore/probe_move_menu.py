"""Probe of the battle move menu markers: loads /home/claude/scratch/hint.state (made by SAVESTATE=... test_battle_ui.py ROM),
swaps moves into wBattleMonMoves, opens FIGHT and prints the tiles of column 18 (rows 13 to 16) and saves screenshots."""
import sys, os, re
sys.path.insert(0, "/home/claude/pokecrystal/tools/hardcore")
import gbtest
rom = "/home/claude/scratch/movehint.gbc"  # a testbuild ROM, see docs/HANDOFF.md
t = gbtest.T(rom)
pb = t.pb
ids = {}
n = -1
for line in open("/home/claude/pokecrystal/constants/move_constants.asm"):
    m = re.match(r"\tconst (\w+)", line)
    if m:
        n += 1; ids[m[1]] = n
def run(name, moves, enemy_types=None):
    with open("/home/claude/scratch/hint.state", "rb") as f:
        pb._pb.load_state(f)
    t.tick(5)
    for i, mv in enumerate(moves):
        t.poke("wBattleMonMoves", ids[mv], i)
        t.poke("wBattleMonPP", 20, i)
    if enemy_types:
        t.poke("wEnemyMonType1", enemy_types[0]); t.poke("wEnemyMonType2", enemy_types[1])
    pb.button("a", 4); t.tick(50)
    base = t.sym["wTilemap"][1]
    col = [pb.memory[base + r*20 + 18] for r in range(13, 17)]
    print(name, moves, [hex(c) for c in col])
    t.shot(f"/home/claude/scratch/hint_{name}.png", 3)
run("a", ["WATER_GUN", "ICE_BEAM", "SCRATCH", "GROWL"])
run("b", ["PSYCHIC_M", "EARTHQUAKE", "HIDDEN_POWER", "FLAMETHROWER"])
print("types", t.mem("wEnemyMonType1"), t.mem("wEnemyMonType2"), "species", t.mem("wEnemyMonSpecies"))
