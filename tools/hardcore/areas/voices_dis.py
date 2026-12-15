"""Class voices for Area 5, DIS (Judecca, the walled city by Lake Cocytus).  Same method as voices_tithe.py.  Here the mangled world is Hell run as an office:
time has stopped, the damned queue by the century they betrayed in, and the staff are civil servants who have been at their desks for ages.

How Dis lives it (local words):
  * the Stillness   time does not pass.  It is three in the afternoon on the day of the betrayal, and has been for as long as anyone says.
  * the Queue       sinners line up by date of treachery.  The Roman section, the Florentine section, a 2040 section.  The Romans are best behaved.
  * the Registry    where every betrayal is entered and cross referenced.  The Magistrates keep it.
  * the Ice         the Lake.  Cold is the punishment.  The fire eaters are the only warm people and they charge for it.
  * the Sleeper     what everyone calls the thing asleep in the middle of the Lake.  Treated as the current management.  Staff say there will be another.
  * from before / from after   as in the other areas.  The ones from before pray, the ones from after file.
Adult and dark, no explicit sex.  Plain ASCII, no semicolons or dashes."""

VOICES = {
    "D_IMP": dict(
        seen=[
            "Welcome to Dis. It's three in the afternoon on the day of the betrayal. It's always three. We're very punctual.",
            "I work in Intake. Everyone's from a different century. Same sin, different excuses. The excuses get longer.",
            "I'm an imp, third class. I poke things. Mostly the damned. Sometimes the ice. It's the most meaningful poking I've done.",
            "Hell isn't hot here. It's the ice that hurts. It's an honest cold. The fire eaters are the only warm ones and they charge.",
            "We had a boss before the Sleeper. We'll have another after. The Sleeper is only the current management. We just follow the memos.",
            "Don't be nervous. Nobody has ever stayed nervous in Dis. The cold takes the nerves first.",
        ],
        beaten=[
            "Ow! Oh. That one was paid for, wasn't it. In advance.",
            "I've been dying for ages. It's good to finish for once.",
            "Tell the Registry I'm out. I'll just be gone a moment.",
            "Please don't. I have three kids. They're very small and very tricky.",
        ],
        after=[
            "The Stillness keeps us fresh. I was hired in a century nobody remembers. I look about the same. It's the one benefit.",
            "I tried to leave once. The door opened onto the 1920s. They have a very good Hell there too. I came back.",
            "Sinners come in from every century. The Romans are the best behaved. They've had a lot of practice.",
        ],
    ),
    "D_IMPF": dict(
        seen=[
            "I do customer relations. The customer is always damned. It makes the complaints easy to resolve.",
            "I'm told I'm the pretty imp. I'm told by sinners. They have very low standards and they're very cold.",
            "In Dis the day lasts as long as the betrayal. Mine is a long one. A man from the Florentine section never stops telling his.",
        ],
        beaten=[
            "Don't tell my mother. She's from the Roman section. She'd never get over it.",
            "Fine. I have a seat reserved in the Lake. Please push.",
        ],
        after=["Every imp is a failed angel or a successful clerk. I'm both on different days."],
    ),
    "D_IMPB": dict(
        seen=[
            "I'm a big imp. That's what they call me. It's the only reason I get shifts.",
            "Boss says smash. I smash. Boss says think. I smash slower.",
            "The Registry asked me to count the sinners. I got to eleven. It's a lot. They told me to stop.",
        ],
        beaten=[
            "Smash. Me. Smashed.",
            "Tell boss I'm sorry. Tell him I tried to think.",
        ],
        after=["I used to be a mountain. Now I'm a doorman. It's the same thing with a worse view."],
    ),
    "D_JUDGE": dict(
        seen=[
            "I have heard ten thousand cases and found ten thousand guilty. The sentence is always the same. Only the century varies.",
            "Order. In this court the verdict comes first. The trial follows when someone has time. Usually nobody does.",
            "The defendant from before pleads innocence. The defendant from after pleads context. I sentence both to the ice. It's very democratic.",
            "A good judge is a kind of weather. You can't argue with it. You can only dress for it.",
            "Time doesn't pass in Dis. That makes appeals a lengthy matter.",
        ],
        beaten=[
            "The court finds itself in contempt. The sentence is whatever you like.",
            "I rule against myself. It's the first fair ruling I've made.",
            "Adjourned. Possibly forever. Please file the paperwork in the Lake.",
        ],
        after=[
            "Every betrayal is a person who changed their mind in a way that cost somebody else. I was a good judge because I was a good traitor.",
            "I have a gavel that was made in 1250. It still works. It's the only honest thing in the court.",
        ],
    ),
    "D_SHADE": dict(
        seen=[
            "I was somebody in 1840. Now I'm a shape. The cold took most of the details. It left the grudges. It knows what's important.",
            "I betrayed a friend for a promotion. The promotion was a coat. It was an ordinary coat. I'd like it back so I could be warm.",
            "Don't look at my face. It's from before. It was lovelier then.",
            "We queue by date of treachery. I'm in the Florentine section. The Roman section is three rows ahead and corrects our grammar.",
            "The ice is patient. I've been in it since the Turn and I'm still fresh. It's the one place where nobody rots.",
        ],
        beaten=[
            "Ah. There. A little warmth. You have a very generous fist.",
            "I'm lighter now. Thank you. Don't tell the others. They would all want one.",
            "Tell my friend I'm sorry. He's three rows ahead. He knows.",
        ],
        after=[
            "We're all very sorry in Dis. It's the one thing we do well. We do it all day. It's still always three.",
            "A man from after came down who had betrayed nobody. He sat by us for a decade. We said he'd made a mistake. He said so had we.",
        ],
    ),
    "D_BRUTE": dict(
        seen=[
            "I carry the stones for the wall. The wall is the same height every day. It's the stones that get lighter.",
            "Boss says hit. I hit. Boss says stop. I hit slower. It's a system.",
            "People from before are easy. They pray. People from after are harder. They file.",
            "I was a bouncer in Tithe. Now I'm a bouncer in Hell. The queue is just longer and nobody has a fake ID.",
        ],
        beaten=[
            "Ugh. Good hit. That's the first one I've felt since the Turn.",
            "I'll lie down. The wall can wait. It's been waiting longer than me.",
            "Tell my mother I was a decent brute.",
        ],
        after=[
            "The wall has seven gates. I guard the third. The fourth is guarded by someone I used to love.",
            "I've killed four hundred men. I remember six. The rest are an average.",
        ],
    ),
    "D_JESTER": dict(
        seen=[
            "I tell jokes in the court of Dis. The audience is damned. They laugh at everything. It's the worst crowd in the world.",
            "Why did the traitor cross the Lake? To get to the other side of the betrayal. It's the only joke the Sleeper ever laughed at.",
            "The punch line is always the same. It's the setup that changes by century. I keep the best ones from before.",
            "I do impressions of men from after. They don't know they're men from after. I'm very good, and very late.",
        ],
        beaten=[
            "Ha. I knew you'd have a good punch line. I just didn't think it was my skull.",
            "Don't clap. It's the last thing I need.",
        ],
        after=[
            "The Sleeper laughed once. The wall shook. We've been telling that joke ever since. Nobody can remember it.",
            "Nobody is sad in Dis. Everyone is very, very funny on the surface.",
        ],
    ),
    "D_WARDEN": dict(
        seen=[
            "I guard the third ring. Nothing escapes. Nobody tries. The wall is mostly for show. The ice does the work.",
            "Visitors aren't allowed. Neither are residents. You'd be surprised how few complaints we receive.",
            "My shift is eight hours. It's always the same eight hours. It's three o'clock for all of them.",
            "I have keys to every cell. None of the locks work. It keeps the gates honest.",
        ],
        beaten=[
            "The cell was never locked. I was the only one in it.",
            "Take the keys. I never used them. They're the right ones.",
        ],
        after=[
            "People think Dis is a prison. It's a clock that stopped. We're all just staff.",
            "Every cell holds a person who did something awful and a person who remembers it. The second kind is the worse sentence.",
        ],
    ),
    "D_HAG": dict(
        seen=[
            "I've been called a witch in four centuries. The word keeps changing. The pay doesn't.",
            "I brew a soup from the sorrows of the Lake. It's very filling. It's mostly water and a little regret.",
            "A girl from before came to me for a love potion. I gave her a mirror. She's still in line.",
            "I don't curse. I just remind people what they already are. It's the nastiest kind of spell.",
        ],
        beaten=[
            "A fine hit. I'd like to say I'll haunt you. I'd rather not. You're too young for it.",
            "Boil me. I'm tender. I'm from before.",
        ],
        after=["The Sleeper has no witch. I've offered. He never replied. He's asleep."],
    ),
    "D_CRONE": dict(
        seen=[
            "I was a girl in the Florentine section. Now I'm a crone. The queue has been very patient.",
            "Every betrayal I committed was small. They add up. That's what the Lake is for.",
        ],
        beaten=["Ah. At last. A hand to hold."],
        after=["I used to count the days. Now I count the hours of the same day. It's a better pastime."],
    ),
    "D_SINNER": dict(
        seen=[
            "I sold out my brother for a coat. The coat is long gone. He's in the next row. We share the ice.",
            "People say I'm a traitor. I prefer pragmatist. The Lake doesn't take notes.",
            "I'm not damned for what I did. I'm damned for the excuse. It was very elaborate.",
            "I'd like to confess. The confession is long. It's from 1348. It's mostly about a goat.",
        ],
        beaten=[
            "Don't be angry. I'm sorry. I'm very, very sorry. It doesn't help but it's all I have.",
            "Betray me. It's only fair.",
        ],
        after=["I'd go back and do it again. That's the real sin and nobody has the courage to say it."],
    ),
    "D_BRAWLER": dict(
        seen=[
            "I fought in every war from before. Now I fight in none. It's the longest ceasefire I've ever hated.",
            "Don't talk. Just hit. Talking is what got us here. Hitting just gets us the next round.",
            "The Lake freezes at three. I punch it. It doesn't mind. It's the only thing I've ever hit that didn't hit back.",
        ],
        beaten=[
            "Good one. Best I've had since the Turn.",
            "Pour a bucket of ice on me. I'm used to it.",
        ],
        after=["Every brawler is a man who lost a conversation once. I lost mine in 1348."],
    ),
    "D_FIREEATER": dict(
        seen=[
            "I eat fire against the cold. The Lake is freezing and fire is the only thing that makes anyone smile. I charge a coin. They're all broke.",
            "I swallowed the sun once. It's still in me. It's the only warm spot in Dis. People stand near me in lines.",
            "The Sleeper likes the show. I think. He has never opened his eyes, but the ice gets warmer when I perform.",
        ],
        beaten=[
            "That's it. I'm out. The flame's gone out. It's fair.",
            "Hot. Finally. A bit of heat.",
        ],
        after=["Warmth is a luxury here. I sell it by the minute. A minute costs a year of your sentence."],
    ),
    "D_MAGISTRATE": dict(
        seen=[
            "I preside over the Registry. Every sinner is entered, every sin recorded and every century cross referenced. It's a very large book.",
            "The charge is betrayal. The plea is irrelevant. The verdict is already written. The only question is the handwriting.",
            "Time in Dis is paperwork. Every ward keeps its own hour. I keep the master clock. It's wrong in all of them.",
        ],
        beaten=[
            "Case dismissed. The defendant is the court.",
            "Strike that from the record. Strike all of it.",
        ],
        after=["The Registry keeps a ledger of every treachery. I found my name in it seventeen times. I've been very consistent."],
    ),
    "D_DAMNED": dict(
        seen=[
            "I'm damned. It's a technical term. It means listed. They misspelled my name.",
            "Everyone here is very polite about being damned. It's a courtesy. It makes the cold easier.",
        ],
        beaten=["At least this is something. Thank you."],
        after=["I used to be afraid of Hell. Now I'm afraid of leaving. The queue has become home."],
    ),
    "D_SPECTRE": dict(
        seen=[
            "I was a general once. I betrayed my own army to a stranger for a quiet farm. The farm is in the Lake. It's very green.",
            "I drift. I have no hand to hold a sword. It's a relief. It's the first rest I've had.",
        ],
        beaten=["Pass through me. It's the most intimate thing I've had in centuries."],
        after=["Spectres don't die. We just get less specific."],
    ),
}
