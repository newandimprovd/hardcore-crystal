"""The CORKBOARD, laid out like the Fame Checker of FireRed (beta 1 review 5): a list of people with a portrait, six pins to each, every
pin a quote with the person who said it (drawn with his own overworld sprite) and the place.

A pin is set by an event flag.  Most flags exist already (a character's note, a duel won, a paragraph heard at a later visit).  A pin whose
hook is ("talk", words) is something an ordinary person says: the generator finds the talker whose lines start with those words, gives him a
flag of his own and a "pinned" notice, and takes the quote, the sprite and the city from him.

Writes data/hardcore/corkboard.asm (tables) and corkboard_text.asm (the quotes).  The screen itself is hand written: engine/hardcore/corkboard.asm."""
import re

from . import named_text as N
from . import cast_text as C
from .flags import flag_once
from .model import write
from .text import emit_text

AREA_PLACES = (("Tithe", "Tithe City"), ("Grove", "The Grove"), ("Axiom", "Axiom"), ("Lotus", "Lotus Coast"), ("Dis", "Dis"), ("Purg", "Purgatorio"))

STEINER = ("SPRITE_HC_STEINER", "PAL_NPC_BROWN")
CROWLEY = ("SPRITE_HC_CROWLEY", "PAL_NPC_BROWN")
SABBAH = ("SPRITE_HC_SABBAH", "PAL_NPC_BROWN")
CIORAN = ("SPRITE_HC_CIORAN", "PAL_NPC_BROWN")
SUHRA = ("SPRITE_HC_ELDER_M", "PAL_NPC_GREEN")
SADRA = ("SPRITE_HC_ELDER_M", "PAL_NPC_RED")
QADI = ("SPRITE_HC_JUDGE", "PAL_NPC_BLUE")
BRUNO = ("SPRITE_HC_BRUNO", "PAL_NPC_BROWN")
JOYCE = ("SPRITE_HC_JOYCE", "PAL_NPC_BROWN")
RIVAL = ("SPRITE_RIVAL", "PAL_NPC_RED")
MRP = ("SPRITE_GENTLEMAN", "PAL_NPC_BROWN")
STONE = ("SPRITE_ROCK", "PAL_NPC_BROWN")
KID = ("SPRITE_HC_KID_M", "PAL_NPC_GREEN")
SUIT = ("SPRITE_HC_SUIT", "PAL_NPC_BROWN")
THUG = ("SPRITE_HC_THUG", "PAL_NPC_RED")


def pin(title, place, who, quote, hook):
    return dict(title=title, place=place, who=who, quote=quote, hook=hook)


def heard(title, words):
    """A pin from an ordinary talker, found by how his line starts."""
    return dict(title=title, place=None, who=None, quote=None, hook=("talk", words))


def note(d, key, title, place, who):
    """The note a character leaves the first time he is spoken to."""
    return pin(title, place, who, d["note"], f"EVENT_LORE_{key}")


def more(d, key, i, title, place, who):
    """The i-th thing a beaten character says on a later visit."""
    return pin(title, place, who, d["more"][i], f"EVENT_NAMED_{key}_TALK{i}")


def beaten(d, key, title, place, who):
    return pin(title, place, who, d["beaten"], f"EVENT_NAMED_{key}_DONE")


# (list name, trainer class of the portrait, six pins)
PEOPLE = [
    # the gentleman he appears to be: FINNEGAN's own picture here would give the ending away on the first page
    ("MR POKéMON", "GENTLEMAN", [
        pin("THE OLD MAN", "His house", MRP, C.NOTES["MRP"], "EVENT_LORE_MRP"),
        pin("FIRST OF HIS", "A grave in Dis", STONE, C.NOTES["GRAVE"], "EVENT_LORE_GRAVE"),
        more(N.STEINER2, "STEINER2", 1, "THE MIRROR", "Steiner's story", STEINER),
        pin("THE OFFER", "His own trumpet", MRP, C.NOTES["TRUMPET"], "EVENT_LORE_TRUMPET"),
        heard("HIS LOTTERY", "Mr. POKéMON runs the lottery"),
        heard("A BLESSED SOCK", "My mom says Mr. POKéMON"),
    ]),
    ("JOYCE", "L_MANAGER", [
        pin("NO HOUSE THERE", "Tithe Junction", JOYCE, C.JOYCE_1, "EVENT_JOYCE_MET"),
        pin("ONE MAN", "Tithe Junction", JOYCE, C.NOTES["JOYCE"], "EVENT_LORE_JOYCE"),
        pin("THE KNIFE", "Tithe Junction", JOYCE, C.JOYCE_AGAIN, "EVENT_JOYCE_TOLD"),
        heard("FOUR WORDS", "JOYCE talks for an hour"),
        heard("UNLICENSED", "Joyce got arrested"),
        heard("ALREADY WRITTEN", "Joyce showed up"),
    ]),
    ("STEINER", "T_STEINER", [
        note(N.STEINER1, "STEINER", "WARM AND COLD", "Tithe City", STEINER),
        note(N.STEINER2, "STEINER2", "THE JAIL", "The Grove", STEINER),
        note(N.STEINER3, "STEINER3", "GIVE IT A FACE", "Axiom", STEINER),
        note(N.STEINER4, "STEINER4", "THE TIGHTROPE", "Lotus Coast", STEINER),
        pin("THE WHITE POST", "A notice on it", STEINER, C.NOTES["CAPREAL"], "EVENT_LORE_CAPREAL"),
        heard("THE CASINO", "Steiner got thrown out"),
    ]),
    ("CROWLEY", "T_CROWLEY", [
        note(N.CROWLEY1, "CROWLEY", "THE CLAUSE", "Tithe City", CROWLEY),
        note(N.CROWLEY2, "AMPH", "THE WAGE", "The Amphitheater", CROWLEY),
        more(N.CROWLEY2, "AMPH", 0, "CHORONZON", "The Amphitheater", CROWLEY),
        more(N.CROWLEY2, "AMPH", 2, "NO SEPARATE DAYS", "The Amphitheater", CROWLEY),
        heard("A COURSE", "Crowley came by selling"),
        heard("VOLUNTEERS", "Crowley asked for volunteers"),
    ]),
    ("SABBAH", "U_SABBAH", [
        note(N.SABBAH1, "SABBAH", "HUSK AND KERNEL", "Axiom", SABBAH),
        note(N.SABBAH2, "SABBAH2", "ONE EYE", "Axiom", SABBAH),
        more(N.SABBAH1, "SABBAH", 0, "WHY ROBOTS FAIL", "Axiom", SABBAH),
        more(N.SABBAH1, "SABBAH", 2, "LEAVE IT OPEN", "Axiom", SABBAH),
        more(N.SABBAH2, "SABBAH2", 2, "THE SKY SEAM", "Axiom", SABBAH),
        heard("TEA AND RENT", "HASSAN-I SABBAH bought me"),
    ]),
    ("CIORAN", "L_CIORAN", [
        note(N.CIORAN1, "CIORAN", "THREE A.M.", "Lotus Coast", CIORAN),
        note(N.CIORAN2, "CIORAN2", "THE DEAD", "Lotus Coast", CIORAN),
        more(N.CIORAN1, "CIORAN", 1, "UNFINISHED", "Lotus Coast", CIORAN),
        more(N.CIORAN2, "CIORAN2", 2, "OFFER A DRINK", "Lotus Coast", CIORAN),
        heard("A REFUND", "CIORAN stayed one night"),
        heard("DO NOT ASK", "CIORAN lives up past"),
    ]),
    ("SUHRAWARDI", "U_SUHRAWARDI", [
        note(N.SUHRAWARDI, "SUHRAWARDI", "NO DARKNESS", "Dis", SUHRA),
        more(N.SUHRAWARDI, "SUHRAWARDI", 0, "DEGREES OF LIGHT", "Dis", SUHRA),
        more(N.SUHRAWARDI, "SUHRAWARDI", 1, "NO PLACE", "Dis", SUHRA),
        more(N.SUHRAWARDI, "SUHRAWARDI", 2, "THE WARDEN", "Dis", SUHRA),
        more(N.SUHRAWARDI, "SUHRAWARDI", 3, "HE WAS KILLED", "Dis", SUHRA),
        beaten(N.SUHRAWARDI, "SUHRAWARDI", "ONE CANDLE", "Dis", SUHRA),
    ]),
    ("SADRA", "D_SADRA", [
        note(N.SADRA, "SADRA", "ALL MOVES", "Dis", SADRA),
        more(N.SADRA, "SADRA", 0, "THE FRUIT", "Dis", SADRA),
        more(N.SADRA, "SADRA", 1, "ITS BODY", "Dis", SADRA),
        more(N.SADRA, "SADRA", 2, "SWEET FIRE", "Dis", SADRA),
        more(N.SADRA, "SADRA", 3, "KEEP MOVING", "Dis", SADRA),
        beaten(N.SADRA, "SADRA", "WHO IS ALIVE", "Dis", SADRA),
    ]),
    ("ABD JABBAR", "D_QADI", [
        note(N.QADI, "QADI", "THE JUST GOD", "Dis", QADI),
        more(N.QADI, "QADI", 0, "YOU CHOSE", "Dis", QADI),
        more(N.QADI, "QADI", 1, "TWO STATIONS", "Dis", QADI),
        more(N.QADI, "QADI", 2, "NOT COMMANDED", "Dis", QADI),
        more(N.QADI, "QADI", 3, "NOTHING PADDED", "Dis", QADI),
        beaten(N.QADI, "QADI", "ADJOURNED", "Dis", QADI),
    ]),
    ("BRUNO", "MYSTICALMAN", [
        pin("A THURSDAY", "Nick's Landing", BRUNO, C.BRUNO_1.split("\n\n")[0], "EVENT_LORE_BRUNO"),
        pin("MANY WORLDS", "Nick's Landing", BRUNO, C.NOTES["BRUNO"], "EVENT_LORE_BRUNO"),
        pin("TELL NICK", "Nick's Landing", BRUNO, C.BRUNO_BEATEN, "EVENT_PURG_BRUNO_BEATEN"),
        pin("THE PLAIN SHIRT", "Nick's Landing", BRUNO, C.BRUNO_REBORN, "EVENT_PURG_NICK"),
        heard("HE WAS WARMER", "Bruno says burning"),
        heard("ON FIRE", "Do not mind Bruno"),
    ]),
    ("THE RIVAL", "RIVAL1", [
        pin("THE THIEF", "Cherrygrove", RIVAL, N.RIVAL0["seen"].split("\n\n")[1], "EVENT_NAMED_RIVAL0_DONE"),
        pin("A CUSTOMER", "Tithe City", RIVAL, N.RIVAL1["seen"].split("\n\n")[0], "EVENT_NAMED_RIVAL1_DONE"),
        pin("THE GOAT", "The Grove", RIVAL, N.RIVAL2["beaten"], "EVENT_NAMED_RIVAL2_DONE"),
        pin("COMPLIANCE", "Axiom", RIVAL, N.RIVAL3["after"], "EVENT_NAMED_RIVAL3_DONE"),
        pin("BRING A GIFT", "Purgatorio", RIVAL, N.RIVAL4["after"], "EVENT_NAMED_RIVAL4_DONE"),
        heard("THE PIER", "<RIVAL> owns the pier"),
    ]),
    ("THE BEETLE", "G_URCHIN", [
        pin("THE CRATE", "Tithe City", SUIT, C.NOTES["BEETLE"], "EVENT_LORE_BEETLE"),
        pin("THE WHOLESALER", "Tithe City", SUIT, N.BEETLE_MAFIA.split("\n\n")[1], "EVENT_LORE_BEETLE"),
        heard("A LEAK", "My boss gave a crate"),
        pin("THE BUG BOY", "The Grove", KID, C.NOTES["SATOSHI"], "EVENT_LORE_SATOSHI"),
        pin("SMALL BOXES", "The Grove", KID, N.SATOSHI.split("\n\n")[3], "EVENT_LORE_SATOSHI"),
        more(N.CROWLEY2, "AMPH", 1, "A DOOR IN A GAME", "The Amphitheater", CROWLEY),
    ]),
]

PINS = 6
PINNED_LINES = 2  # the talker's own quote is at most this many paragraphs

TEXT_RE = re.compile(r"^(\w+):\n((?:\t(?:text|line|para|cont|next|done|prompt)\b[^\n]*\n)+)", re.M)


def _plain(body):
    return " ".join(re.findall(r'"([^"]*)"', body))


def _norm(s):
    return re.sub(r"\s+", " ", s).strip()


def _find_talkers(w, wanted):
    """words -> (map, text label, full text, sprite, pal)."""
    found = {}
    for g, m in w.all_maps():
        asm = "\n".join(m.scripts)
        for label, body in TEXT_RE.findall(asm):
            text = _norm(_plain(body))
            for words in wanted:
                if words in found or not text.startswith(_norm(words)):
                    continue
                script = re.search(rf"^(\w+):\n(?:\t[^\n]*\n)*?\t(?:jumptextfaceplayer|writetext) {label}\n", asm, re.M)
                assert script, f"cork: no script reads {label}"
                obj = next(o for o in m.objects if o["script"] == script.group(1))
                found[words] = (m, label, text, obj["sprite"], obj["pal"])
    missing = [x for x in wanted if x not in found]
    assert not missing, f"cork: nobody says {missing}"
    return found


def _hook(m, label, flag):
    """Rewrite the talker's script so that hearing him out sets the pin."""
    for i, s in enumerate(m.scripts):
        jump = f"\tjumptextfaceplayer {label}\n"
        if jump in s:
            m.scripts[i] = s.replace(jump, f"\tfaceplayer\n\topentext\n\twritetext {label}\n\twaitbutton\n"
                                           f"\tcheckevent {flag}\n\tiftrue .pinned\n\tsetevent {flag}\n\tjumpstd CorkPinScript\n\n"
                                           ".pinned:\n\tclosetext\n\tend\n")
            return
    for i, s in enumerate(m.scripts):
        said = f"\twritetext {label}\n\twaitbutton\n"
        if said in s:
            m.scripts[i] = s.replace(said, said + f"\tsetevent {flag}\n")
            return
    raise AssertionError(f"cork: cannot hook {label}")


def _place(mapname):
    return next(p for k, p in AREA_PLACES if mapname.startswith(k))


def emit(w):
    wanted = [p["hook"][1] for _, _, pins in PEOPLE for p in pins if isinstance(p["hook"], tuple)]
    talkers = _find_talkers(w, wanted)
    n = 0
    known = {f for f, _ in w.flag_names}  # a pin may only wait for a flag that some script already sets
    for name, _, pins in PEOPLE:
        assert len(pins) == PINS, f"cork: {name} has {len(pins)} pins"
        for p in pins:
            if isinstance(p["hook"], tuple):
                m, label, text, sprite, pal = talkers[p["hook"][1]]
                flag = flag_once(w, f"EVENT_CORK_{n}")
                n += 1
                _hook(m, label, flag)
                p.update(hook=flag, quote=text, who=(sprite, pal), place=_place(m.name))
            else:
                assert p["hook"] in known, f"cork: nothing sets {p['hook']}"
            assert len(p["title"]) <= 16, p["title"]
            assert len(p["place"]) <= 18, p["place"]

    o = ["; Hardcore Crystal: the CORKBOARD's people and pins. Generated by tools/hardcore/areas/cork.py; do not edit by hand.",
         "; The screen that shows them is engine/hardcore/corkboard.asm.", "",
         f"DEF HC_CORK_PEOPLE EQU {len(PEOPLE)}", f"DEF HC_CORK_PINS EQU {PINS}", "",
         "; name, trainer class of the portrait", "HC_CorkPeople:"]
    for i, (name, cls, _) in enumerate(PEOPLE):
        o.append(f"\tdw .name{i}\n\tdb {cls}")
    for i, (name, cls, _) in enumerate(PEOPLE):
        o.append(f'.name{i}: db "{name}@"')
    o += ["", "; flag, sprite, palette of the sprite, title, place, quote (CORK_PIN_SIZE bytes, checked below)", "HC_CorkPins:"]
    strings, texts, quotes = [], [], []
    for i, (name, cls, pins) in enumerate(PEOPLE):
        for j, p in enumerate(pins):
            sprite, pal = p["who"]
            o.append(f"\tdw {p['hook']}\n\tdb {sprite}, {pal} - PAL_NPC_RED\n\tdw HC_CorkTitle{i}_{j}, HC_CorkPlace{i}_{j}, HC_CorkQuote{i}_{j}")
            strings.append(f'HC_CorkTitle{i}_{j}: db "{p["title"]}@"\nHC_CorkPlace{i}_{j}: db "{p["place"]}@"')
            texts.append(f"HC_CorkQuote{i}_{j}:\n\ttext_far _HC_CorkQuote{i}_{j}\n\ttext_end")
            quotes.append(emit_text(f"_HC_CorkQuote{i}_{j}", p["quote"], end="prompt"))
    o += ["HC_CorkPinsEnd:"]
    o += [""] + strings + [""] + texts
    o += ["HC_CorkFullText:\n\ttext_far _CorkNote_FULL\n\ttext_end"]
    write("data/hardcore/corkboard.asm", "\n".join(o) + "\n")
    # the quotes are far texts in a section of their own, included after the screen
    t = ["; Hardcore Crystal: the quotes of the CORKBOARD. Generated by tools/hardcore/areas/cork.py; do not edit by hand.", "",
         'SECTION "HC Corkboard Text", ROMX', "", emit_text("_CorkNote_FULL", N.FULL_BOARD, end="prompt")] + quotes
    write("data/hardcore/corkboard_text.asm", "\n".join(t) + "\n")
