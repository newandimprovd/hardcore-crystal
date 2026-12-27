"""House fronts without a door.  A town house that would only have held somebody talking is not a room any more: it is a solid
front (town.py "facade") with a window you can read, and the person's line comes through it.  The three fronts of the Parish close
carry a plaque as well.  The same module holds what can be read in the bedroom where the game ends."""
from .people import sign

WINDOW = ["A voice leaks out of the window.", "Somebody inside starts talking.", "The curtain twitches."]  # each fits one text box

PARISH_PLAQUE = [
    ("rectory", "RECTORY. Sins heard Monday to Friday. Weekends cost extra, you animal."),
    ("school", "PARISH SCHOOL. Obey. Tithe. Don't look under the cathedral. Exams on Friday."),
    ("almshouse", "ALMSHOUSE. Free soup for the faithful. The pot hasn't been washed since the last census."),
]

# (cell, label, text): the mansion bedroom, maps/PlayersHouse2F.blk. The game ends here and the postgame starts here.
BEDROOM = [
    ((2, 1), "PC", "The PC is still logged in as him. Forty unread messages asking if he's okay.\n\nNot one of them asks about you."),
    ((3, 1), "Radio", "Radio says New Bark Town is still a crater. The host asks if anyone had family out there.\n\nYou switch it off."),
    ((4, 1), "TV", "The TV is off. In the black glass there's a kid in a very nice bedroom who hasn't slept in weeks."),
    ((5, 1), "Shelf", "Photos of him grinning at whoever held the camera. One frame is empty.\n\nYou think it was saved for you."),
    ((4, 4), "Table", "A right glove, folded neatly. You don't remember packing it.\n\nThe left one is in a police locker in Tithe City."),
]


def voices(w, p, pool_line, parish=None):
    """One readable window on every front without a door. pool_line() gives the next unused house line of the area."""
    for i, (bx, by, h) in enumerate(getattr(p, "facades", [])):
        if parish and i < len(PARISH_PLAQUE):
            kind, plaque = PARISH_PLAQUE[i]
            text = "\n\n".join([plaque, WINDOW[1]] + list(parish[kind][:3]))
        else:
            text = f"{WINDOW[i % len(WINDOW)]}\n\n{pool_line()}"
        sign(p, 2 * bx + 1, 2 * (by + h) - 1, f"{p.name}Window{i}", text)


def bedroom(m):
    for (x, y), label, text in BEDROOM:
        sign(m, x, y, f"{m.name}{label}", text)
