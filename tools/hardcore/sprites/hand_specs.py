"""The species drawn from body templates (bodies.py): one line each, the parameters that make each its own animal."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tpl_biped  # noqa: E402,F401
import tpl_blob  # noqa: E402,F401
import tpl_quad  # noqa: E402,F401
from bodies import register  # noqa: E402

register("KINGPIN", "quad", length=28, height=19, leg=10, thick=9, head="cat", hs=1.25, hx=-1, tail="multi", ntail=3, tip=2, mane="spikes", mood="mad", scar=True, collar=True, arch=2)
register("KITSUNE", "quad", length=25, height=14, leg=12, thick=7, head="fox", hs=0.95, hx=0, hy=0, tail="multi", ntail=3, mane="flame", mood="sly", arch=1)
register("FOXFIRE", "quad", length=28, height=17, leg=13, thick=8, head="fox", hs=1.1, hx=0, hy=-1, tail="multi", ntail=5, mane="flame", mood="angry", scar=True)
register("HELLBOUND", "quad", length=27, height=17, leg=11, thick=8, head="hound", hs=1.1, hx=0, tail="flame", mane="ridge", mood="mad", ribs=True)
register("UNICORN", "quad", length=26, height=15, leg=15, thick=6.5, head="horse", hs=1.0, hx=2, hy=-10, tail="plume", tip=2, mane="mane", horn=11, mood="sly", arch=1)
register("WARHORN", "quad", length=30, height=21, leg=8, thick=11, head="rhino", hs=1.1, hx=0, hy=5, tail="mace", armor=True, plates=3, mood="angry", arch=0)

# ---- upright creatures
register("PLAGUERAT", "biped", head="rat", hs=1.15, bw=18, bh=18, leg=8, arm=11, tail="rat", mood="sly", scar=True, spikes=0, stripes=False)
register("RATKING", "biped", head="rat", hs=1.2, bw=26, bh=24, leg=9, arm=16, aw=8, tail="rat", mood="mad", crown=True, cape=True, pose="up", scar=True)
register("DREADBEAK", "biped", head="hawk", hs=1.0, bw=16, bh=20, leg=10, lw=5, arm=8, wings="spread", tail="feather", mood="angry", pose="down", claws=3)
register("DOOMTALON", "biped", head="hawk", hs=1.15, bw=20, bh=24, leg=10, lw=6, arm=8, wings="spread", tail="feather", mood="mad", spikes=3, scar=True)
register("PROFESSOWL", "biped", head="owl", hs=1.15, bw=22, bh=21, leg=7, lw=5, arm=6, wings="folded", mood="tired", hat="cap", pose="crossed")
register("EMERITUS", "biped", head="owl", hs=1.3, bw=26, bh=26, leg=7, lw=6, arm=6, wings="folded", mood="mad", crown=True, cape=True, pose="crossed", horns=0)
register("SENTINEL", "biped", head="round", ears="round", hs=1.0, bw=17, bh=24, leg=8, arm=10, tail="long", mood="wide", pose="down", stripes=True)
register("PANOPTICON", "biped", head="round", ears="round", hs=1.15, bw=24, bh=28, leg=9, arm=13, aw=7, tail="long", mood="wide", pose="down", stripes=True, spikes=3)
register("BERSERKER", "biped", head="ape", hs=1.0, bw=24, bh=20, leg=8, lw=8, arm=17, aw=8, mood="mad", pose="up", claws=3, lean=2)
register("ANGERILLA", "biped", head="ape", hs=1.1, bw=32, bh=26, leg=8, lw=10, arm=20, aw=10, mood="mad", pose="up", spikes=4, scar=True, lean=3)
register("BONEKEEPER", "biped", head="skull", hs=1.1, bw=18, bh=18, leg=8, arm=11, mood="sad", hold="bone", tail="club")
register("OSSUARY", "biped", head="skull", hs=1.25, bw=24, bh=24, leg=9, arm=14, aw=7, mood="mad", hold="bone", tail="club", horns=8, spikes=3, cape=True)
register("NARCOLEPT", "biped", head="tapir", hs=1.1, bw=20, bh=22, leg=8, arm=12, mood="tired", pose="crossed", hat="cap")
register("SANDMAN", "biped", head="tapir", hs=1.2, bw=24, bh=27, leg=8, arm=14, aw=7, mood="tired", pose="wide", cape=True, crown=True)
register("FROSTBITE", "biped", head="round", hs=1.1, bw=17, bh=20, leg=8, arm=11, mood="sly", hair=True, pose="down", fangs=True)
register("RIMEQUEEN", "biped", head="round", hs=1.2, bw=22, bh=27, leg=9, arm=15, mood="sly", hair=True, crown=True, cape=True, pose="wide")
register("PLACEBO", "biped", head="round", hs=1.1, bw=22, bh=20, leg=7, arm=10, mood="wide", hat="cap", pose="down", stripes=False)
register("HOSPICE", "biped", head="round", hs=1.15, bw=26, bh=26, leg=8, arm=14, aw=7, mood="tired", hat="cap", cape=True, pose="wide", fangs=True)
register("MIGRAINE", "biped", head="duck", hs=1.1, bw=20, bh=19, leg=8, arm=9, mood="mad", pose="up", horns=0)
register("ANEURYSM", "biped", head="duck", hs=1.25, bw=24, bh=24, leg=9, arm=12, aw=7, mood="mad", pose="up", crown=True, spikes=3, scar=True)
register("TIDEBELLY", "biped", head="round", hs=1.1, bw=26, bh=20, leg=6, arm=9, mood="sly", tail="long")
register("BEACHBALL", "biped", head="round", hs=1.1, bw=32, bh=26, leg=6, lw=8, arm=10, mood="mad", tail="long", stripes=True)

# ---- sludge, gas, magnets, machines, stars, clams
register("SLUDGELORD", "blob", form="sludge", w=34, h=26, crown=5, drips=4, arms=2, faces=1, mood="mad", barrels=0)
register("SUPERFUND", "blob", form="sludge", w=44, h=32, crown=7, drips=5, arms=2, faces=2, mood="mad", barrels=2)
register("MIASMA", "blob", form="gas", r=15, balls=[(-15, 8, 8)], mood="sly")
register("PANDEMIC", "blob", form="gas", r=19, balls=[(-19, 8, 10), (19, 8, 9)], mood="mad", spikes=7)
register("MAGNETRON", "blob", form="magnet", r=11, magnets=3, mood="angry", magnet_kind="orb")
register("SOLENOID", "blob", form="magnet", r=13, rings=6, mood="mad", magnet_kind="coil")
register("MAINFRAME", "blob", form="box", w=30, h=36, mood="angry", box_kind="rack", lights=6)
register("ALGORITHM", "blob", form="box", w=30, h=38, mood="mad", box_kind="diamond", lights=6)
register("NEBULON", "blob", form="star", r=22, points=5, mood="angry")
register("SUPERNOVA", "blob", form="star", r=25, points=8, mood="mad", spikes=8)
register("CRYOCLAM", "blob", form="clam", r=20, mood="angry", spikes=5)
register("ABYSSHELL", "blob", form="clam", r=25, mood="mad", spikes=7, barrels=1)
