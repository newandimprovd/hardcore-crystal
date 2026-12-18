"""Places generated trainers into a map."""
import random

from .layout import FACE
from .party import NAMES, make_party, party_size
from .text import Text
from .voices_axiom import VOICES as VOICES_A3
from .voices_dis import VOICES as VOICES_A5
from .voices_grove import VOICES as VOICES_A2
from .voices_lotus import VOICES as VOICES_A4
from .voices_tithe import VOICES as VOICES_A1

VOICES = {"A1": VOICES_A1, "A2": VOICES_A2, "A3": VOICES_A3, "A4": VOICES_A4, "A5": VOICES_A5}  # class voices per area pool (voices_*.py)


def _merge_more():
    """voices_<area>_more.py (MORE) adds the lines a class was short of, so that every fighter has a line of the class's own and none falls back to the shared pool."""
    import importlib
    for pool, name in (("A1", "tithe"), ("A2", "grove"), ("A3", "axiom"), ("A4", "lotus"), ("A5", "dis")):
        try:
            more = importlib.import_module(f".voices_{name}_more", __package__).MORE
        except ModuleNotFoundError:
            continue
        for cls, kinds in more.items():
            for kind, lines in kinds.items():
                VOICES[pool][cls][kind] = list(VOICES[pool][cls].get(kind, [])) + list(lines)


_merge_more()


def voice(w, pool, cls, kind):
    """The next line of this class's own voice for `kind`, each line once; None when the class has none (left) so the caller falls back to the pool."""
    v = VOICES.get(pool, {}).get(cls, {}).get(kind)
    if not v:
        return None
    vd = w.__dict__.setdefault("voice_decks", {})
    key = (pool, cls, kind)
    if key not in vd:
        vd[key] = list(v)
        random.Random(f"voice:{pool}:{cls}:{kind}").shuffle(vd[key])
    return vd[key].pop() if vd[key] else None


class Deck:
    """The lines of one pool in shuffled order, one card per fighter.  When the deck runs out it is shuffled again, and the first cards of the new
    round are never among the last third of the old one, so a line is not heard twice within a long stretch of the road (alpha 3.3)."""

    def __init__(self, key, lines):
        self.R = random.Random("deck:" + key)
        self.lines = list(lines)
        self.cards, self.last = [], []

    def draw(self):
        if not self.cards:
            c = list(self.lines)
            self.R.shuffle(c)
            gap = set(self.last[-max(1, len(self.lines) // 3):])
            c = [x for x in c if x in gap] + [x for x in c if x not in gap]  # recently used ones go to the end (drawn last: cards pop from the end)
            c.reverse()
            self.cards = c
        t = self.cards.pop()
        self.last.append(t)
        return t


def deck(w, pool, kind):
    ds = w.__dict__.setdefault("decks", {})
    if (pool, kind) not in ds:
        ds[(pool, kind)] = Deck(f"{pool}:{kind}", w.pools[pool][kind])
    return ds[(pool, kind)]


def populate(w, m, slots, spec, rng, roster, prog0, prog1):
    """slots: list of layout.Slot. prog0..prog1 is this map's share of the area's progress (0..1)."""
    pool = spec.pool
    n = len(slots)
    m.scripts.append(
        f"{m.name}AfterText:\n\ttext_far HC_AfterText_{pool}\n\ttext_end\n\n"
        f"{m.name}AfterScript:\n\tendifjustbattled\n\topentext\n\twritetext {m.name}AfterText\n"
        f"\twaitbutton\n\tclosetext\n\tend\n")
    for i, s in enumerate(slots):
        prog = prog0 + (prog1 - prog0) * (i + 0.5) / n
        cls, sprite, pal = spec.pick_class(rng)
        level = int(round(spec.l0 + (spec.l1 - spec.l0) * prog))
        size = party_size(rng, min(1.0, spec.size_progress(prog)))
        party = make_party(roster, rng, level, size, spec.theme)
        name = rng.choice(NAMES)
        tid = w.trainer(cls, name, party)
        flag = w.flag(f"EVENT_GEN_{m.const}_{i}")
        label = f"{m.name}Trainer{i}"
        seen = voice(w, pool, cls, "seen") or deck(w, pool, "seen").draw()
        beaten = voice(w, pool, cls, "beaten") or deck(w, pool, "beaten").draw()
        after = voice(w, pool, cls, "after")
        m.scripts.append(Text(seen).emit(f"{label}SeenText"))
        m.scripts.append(Text(beaten).emit(f"{label}BeatenText"))
        after_script = f"{m.name}AfterScript"
        if after:  # this fighter has something of their own to say once beaten
            after_script = f"{label}AfterScript"
            m.scripts.append(Text(after).emit(f"{label}AfterText"))
            m.scripts.append(f"{after_script}:\n\tendifjustbattled\n\topentext\n\twritetext {label}AfterText\n\twaitbutton\n\tclosetext\n\tend\n")
        m.scripts.append(f"{label}:\n\ttrainer {cls}, {tid}, {flag}, {label}SeenText, {label}BeatenText, 0, {after_script}\n")
        m.obj(s.x, s.y, sprite, FACE[s.face], label, pal=pal, otype="OBJECTTYPE_TRAINER", sight=s.sight)
    return n
