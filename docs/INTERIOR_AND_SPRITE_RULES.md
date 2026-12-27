# Rules for rooms and people

Written 27 December 2026 from Grandia Parallel Trippers, the other reference games in the repo and Crystal's own engine limits.
The samples built on these rules are the Evidence Room (art/room.py) and the Tithe City cast (art/chibi2.py).
Every person in the game is now drawn from art/chibi2.py. The robots, Finnegan and the shade still come from art/npcs.py.
Devils have red skin (skin=2). White hair needs dark marks inside it, because light and skin are the same colour on the map.
Nothing is copied from another game.

## Rooms

A room fits about one screen and has walls on all four sides. The back wall is tall and carries the story. Windows, boards, clocks
and cupboards hang there, so the player reads the room's purpose on the way in. Side walls are thin. The front wall is low with a
doormat in the gap.

A room has one job. Its furniture is of one kind and stands in straight rows with a clear way between them. A window throws light
across the floor and furniture throws shade under itself. These two things give depth for very few tiles.

What hangs on a wall or sits on a shelf can be read, and each line should tell the player something about the place or about
themself. A wide object reads the same from any of its cells.

A later visit can show the same room damaged. Grandia does this to make an event stay with the player. It is not built yet.

## People

The head takes about eleven of the sixteen rows. Identity comes from the outline of the head, so each role has a hat or haircut that
changes that outline. Faces have eyes, a mouth in the middle colour and ears.

Backs are drawn with the same care as fronts. They show the nape, the edge of the hairline, a shine on dark hair and the back of the
hat. Hats and hair match the person's battle portrait.

A walk is four steps. Stand, one foot, stand, other foot. The body drops one pixel on each step. The engine mirrors one walking
picture to make the other foot, so that picture must be lopsided.

## Limits to design around

Outdoors, sprite memory holds walking pictures for the player and nine others per area. Anyone past that slides on their standing
picture. The rival and the most common fighters are listed first. An area with fewer kinds of people would let all of them walk.

Outdoor maps load one list of people per area. A person missing from it is drawn as the player, which is what happened in Beta 1.
tools/hardcore/check_outdoor_people.py fails when that would happen. Look-alike variants are used indoors only.

A room is drawn as one picture with a walk map in art/room.py. Its signs and the fighter's spot are in areas/handmade.py. Each
8x8 cell takes one palette, so a coloured object has to fill its cells or the wall behind it changes colour.
