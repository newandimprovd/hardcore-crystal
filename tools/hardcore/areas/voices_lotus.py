"""Class voices for Area 4, THE LOTUS COAST, the resort.  Same method as voices_tithe.py.  Here the mangled world is hospitality: nobody leaves, so the
staff keep selling it as a holiday.

How the Coast lives it (local words):
  * the Season      it never ends.  There is no winter and no off peak.
  * the Long Weekend   it is Friday evening somewhere on the Coast at all times.  People came for a weekend and stayed three decades.
  * the wings       the Baths (Roman), the Grand Hotel (Edwardian and Twenties), the Marina (2060s casino).  Guests walk between centuries in their slippers.
  * checking out    what staff call dying.  All inclusive rates include the end, in small print.
  * the Forgotten   guests whose own century ended and who were never checked out.  They wait at the bar to be remembered.
  * the Villa       the rival's mansion on the hill.  Staff do not say what is in its cellar.
  * the ferry       docks before it leaves.  Nobody has caught it.
From before and from after are used as in the other areas.  Adult and dark, no explicit sex.  Plain ASCII, no semicolons or dashes."""

VOICES = {
    "L_SWIMMERF": dict(
        seen=[
            "I've swum the same lap since the Season began. The pool is Roman at one end and chrome at the other. I touch both walls and age neither.",
            "The water is warm because somebody has always just left it. I try not to think about who.",
            "A man from before told me swimming isn't proper for a woman. A woman from after told me nothing is proper. I'm drying off both of them.",
            "I came for a long weekend. It's been three decades. The weekend has been extremely thorough.",
            "The tide here comes from two oceans. One is warm and one is older. Never swim where they argue.",
            "The lifeguards save everyone eventually. What they save you for is what bothers me.",
            "Nobody wears much on the Coast. The sun is a very fair landlord. It charges everyone the same.",
            "I have a ticket home. It's dated 1931. I'm saving it for the day I stop liking it here. I'm early.",
        ],
        beaten=[
            "Oh. That's cold. The water was never that cold.",
            "Dry me off. It's the first thing anyone has offered me in years.",
            "I'll check out. Don't make a fuss. The towels are on the left.",
            "Tell the pool I was a regular. It will know. It remembers everything with chlorine.",
        ],
        after=[
            "The resort has all inclusive rates. The end is included. They list it at the bottom in small print in four centuries of font.",
            "I once saw a woman walk into the sea from 1920 and come out in 2060. She was dry. She was rather cross.",
            "Nobody drowns here. They just stop surfacing in this year.",
        ],
    ),
    "L_SWIMMERM": dict(
        seen=[
            "I do laps at dawn. Dawn is forty minutes in the Marina wing and eleven hours in the Baths. I pace myself.",
            "The water is from the Roman baths and the Romans are still in it. They leave you alone if you keep to the left.",
            "I came for the sun and stayed for the lack of consequences. The Season doesn't keep score.",
            "A man from after told me the sea level. I told him I live at it. He tipped me anyway.",
            "My doctor says I should rest. My doctor is a clinician on the third floor and he rests me against my will.",
            "I'm a very fast swimmer. I've been chased by sharks, tourists and my second wife. All three were slower.",
            "Nobody asks what I do. I swim. It's a job in the Season. It pays in sunsets.",
        ],
        beaten=[
            "Fine. Leave me on the sand. I'll be the tide's problem.",
            "I always thought drowning would be more poetic. This is just wet.",
            "Tell the lifeguard he was late. He'll say he was early. They're both right.",
            "Scatter my ashes on the left side of the pool. The right side is a different century.",
        ],
        after=[
            "People say the Coast has no rules. It has one. Don't be the reason the Season ends.",
            "A man from before asked me what a bikini was. I explained. He fainted. I put him in the shade.",
            "There's a tide table on the wall. It's wrong in three ways and every way is correct.",
        ],
    ),
    "L_SUNBATHER": dict(
        seen=[
            "I'm working on my tan in the Season's sun. Same sun as last year, same as next. It's the one thing here that keeps its word.",
            "The sun here doesn't set. It politely disappears behind the Marina and comes back in the Baths. I follow it with a lounge chair.",
            "I haven't been indoors since the Turn. My skin is a warning to all of you. Please look but don't ask.",
            "A woman from before brought a parasol. A woman from after brought SPF a hundred and ninety. We'll all be fine, eventually.",
            "The shade moves in the afternoon. It moves faster if you complain.",
            "Sun is the only religion that gives something back. It isn't much. It's a glow.",
        ],
        beaten=[
            "Oh good. A shadow. I've been waiting for one.",
            "Rub some oil on my back. It's the last thing I'll ever ask.",
            "Turn me. I'd like to be even.",
        ],
        after=[
            "The Season has no winter. I've started to miss being cold. It's the only thing I've ever missed.",
            "My tan line is from 1962. The rest of me is from 2040. People ask. I say it's a work in progress.",
        ],
    ),
    "L_LOUNGER": dict(
        seen=[
            "I've been in this chair since the Long Weekend began. It has been reupholstered twice, in two centuries. I hadn't noticed.",
            "I've achieved perfect rest. Don't ruin it. Move a little left, you're blocking my cabana boy from 1924.",
            "Ambition is a disease of the cold. Here it's warm. I'm cured.",
            "A man brings me a drink every hour. Last week he was a robot. The week before he was a monk. It's the same drink.",
            "I'm told there's a fight on the beach. I'm told that for the third time. The third time I'm going to stand up.",
        ],
        beaten=[
            "That wasn't restful. Please file a complaint with the management.",
            "I'll sleep. Wake me in the next century. I mean it. Don't wake me in this one.",
            "A drink. Anyone. A cold one. Preferably garnished.",
        ],
        after=[
            "I used to run a company. Now I run a tan. The returns are better and nobody audits the glow.",
            "Checkout is at noon. Which noon? I've never asked. I've no plans to leave.",
        ],
    ),
    "L_LIFEGUARD": dict(
        seen=[
            "I save people. That's the whole job. I'm never told what from or for. I just blow the whistle at the sea.",
            "Last month I saved a man from 1888. He thanked me and asked what year it was. I said the Season. He seemed satisfied.",
            "The red flag means danger. The green flag means danger. The white flag means the man in the chair from 2060 has decided to talk.",
            "Rule one, never turn your back on the sea. Rule two, the sea is behind you. Please don't turn around.",
            "I've rescued four hundred and eleven swimmers. Three hundred were in no trouble. They like the attention.",
        ],
        beaten=[
            "Tell the sea I did my best. It will say I did, and then take me anyway.",
            "Blow the whistle for me. I've never heard it from this angle.",
            "I'm out of breath. How ironic. Nobody got to me in time.",
        ],
        after=[
            "People think the sea is the danger. The sea is the least dangerous thing here. It's just honest.",
            "I'm paid in tides. A good tide is a good wage. A bad tide is a funeral.",
        ],
    ),
    "L_TOURISTF": dict(
        seen=[
            "We came for a weekend. It's been three decades. My husband is asking questions. I'm asking for a second helping.",
            "I booked from a brochure. The brochure said paradise. The brochure is from 1952. The paradise appears to have been updated.",
            "Everyone has been so accommodating. A man from before gave me his seat. A man from after gave me his number. Neither has aged well.",
            "I'm a tourist. I don't believe in danger. It's a very successful business model.",
        ],
        beaten=[
            "I want to speak to the management. And the manager's manager. And whatever is above.",
            "Please say it was a misunderstanding. I'm so bad at conflict. And at breathing.",
        ],
        after=[
            "The ferry that brought me hasn't left. I've started to suspect it was never supposed to.",
            "I've lost my husband. He's either in the Baths or in 1931. I can't decide which is better.",
        ],
    ),
    "L_TOURISTM": dict(
        seen=[
            "I'm a man of leisure. I've been leisurely since the Turn. It's the only job where the hours keep extending.",
            "Don't talk to me about the Union. I've been to the Union. They gave me a form. I'm still on the form.",
            "I came with a camera. It has photographs of me in three centuries. I look best in the first.",
        ],
        beaten=[
            "I'll just sit down for a moment. Wake me at the buffet.",
            "That was not on the itinerary. Please refund me.",
        ],
        after=["The all inclusive package was truthful. It does include everything."],
    ),
    "L_TOURISTG": dict(
        seen=[
            "Welcome to the Tour of the Coast! On your left, the Baths. On your right, a different century. Please don't touch either.",
            "Our group is thirty strong and at least six of us are from different eras. We've been very civil. Mostly we've been quiet.",
        ],
        beaten=["Group! Group, please disperse. I'm not leading this any more."],
        after=["The tour is booked until the end of time. It's a good package. I wouldn't book the cheaper one."],
    ),
    "L_BELLHOP": dict(
        seen=[
            "I carry bags. In the Marina wing they're from 2060 and weigh nothing. In the Baths they're from 40 AD and weigh what you'd think.",
            "I've worked this hotel since the Turn. Same floor, same guests. The tips vary. They come in whatever year the guest is from.",
            "Guest Services reminds you that checking out is a privilege, not a right. The management reserves the right to extend it.",
            "A man from before asked me what a lift is. I showed him. He's still in it. He's very happy and fairly dizzy.",
        ],
        beaten=[
            "I'll never carry another bag. That one is going to be a relief.",
            "Put my cap on the desk. It was a good cap. It was my father's.",
        ],
        after=["I know every room. I've opened three hundred doors onto three hundred years. I stopped looking."],
    ),
    "L_MANAGER": dict(
        seen=[
            "I'm the Manager. I manage what the Season gives and nothing it doesn't. Your complaint has been filed under sea.",
            "Check out is at noon. We've never checked in a guest who left at noon. We've never needed to.",
            "Hospitality is the art of making you feel at home while taking everything you own. I am an artist.",
            "The Villa pays my wages. The Villa is a very particular household. I don't say what's in the cellar. It's in the contract.",
        ],
        beaten=[
            "A negative review. How rare. I shall file it under death.",
            "Tell the staff I loved them. Tell the guests I regret the inconvenience.",
            "Bill my estate. It is considerable. It's in three currencies and a very long nap.",
        ],
        after=[
            "A good manager knows the difference between a guest and a resident. A resident doesn't check out.",
            "I keep a spreadsheet of every guest. The ones who've left are in red. The sheet is very red on the whole.",
        ],
    ),
    "L_FORGOTTEN": dict(
        seen=[
            "I came here in 1929 for a weekend. My family is gone. The hotel never noticed. It still sends me the bill.",
            "I'm one of the Forgotten. The Season hasn't checked us out. We sit at the bar and wait for something to remember us.",
            "Nobody remembers my name. I don't either. I'm the man by the third palm. Everyone knows the palm.",
            "A man from after found me and asked what I was doing. I said waiting. He said for what. I said it's hard to explain.",
        ],
        beaten=[
            "Finally. Someone noticed.",
            "I'll go quietly. I've been quiet since 1929.",
            "Tell the palm. It will know.",
        ],
        after=["The sea forgets everything. The sand forgets less. Together we've been forgetting me for ninety years."],
    ),
    "L_CLINICIAN": dict(
        seen=[
            "I run the Wellness wing. We treat every complaint in every century. The cure is always the same. Rest, and the bill.",
            "Your aura is off. It's from another decade. I'll recalibrate. You may feel strange. You may feel 1962.",
            "Longevity is just a refusal to leave the Season. I help guests refuse. It's very lucrative.",
            "We have a treatment from before and a treatment from after. They cancel out. It's the most relaxing therapy on the Coast.",
        ],
        beaten=[
            "Please note my condition. It's terminal. I diagnose it with great confidence.",
            "I prescribe rest. I'm very good at prescribing.",
        ],
        after=["Every patient is just a good tan with a secret. I treat the secrets. They're always about the same thing."],
    ),
    "L_SAILOR": dict(
        seen=[
            "I sail the harbour. It's 1890 on the starboard side and 2070 on the port. I steer down the middle. It's very wet.",
            "The ferry docks before it leaves. I've tried to be on it for eleven years. I can't work out which one it is.",
            "A captain from before and a captain from after share my boat. They've argued since the Turn about who is lost.",
        ],
        beaten=[
            "Cast me off. I'd like to see the next harbour.",
            "Tell the tide I won't be needing the ropes.",
        ],
        after=["Every sailor knows the sea has two ends. The Coast just has both on the same chart."],
    ),
    "L_BEACHBUM": dict(
        seen=[
            "I sleep on the sand. The sand is from three centuries. It's very warm and nobody asks for rent. It's the nearest thing to socialism.",
            "I used to be an executive in the Union. Now I do nothing. It's the first career with satisfying results.",
            "The sea gives me a wave a day. Some days a bottle. This week a letter. It's addressed to me. It's from after.",
        ],
        beaten=[
            "Don't leave me in the sun. Put me in the shade of the first thing you can find.",
            "Fine. I've done nothing for twenty years. I may as well do this.",
        ],
        after=["I'm free. The resort doesn't know. I'm saving that for the day I get bored."],
    ),
    "L_WAITER": dict(
        seen=[
            "Welcome to the Terrace. Your table is ready, and so is the next one, in 1931. Both are yours. Please enjoy them in order.",
            "The soup of the day is the soup of the day. It's been the same soup since the Turn. It's very good.",
        ],
        beaten=["Please leave a tip. I'll take it posthumously."],
        after=["I've served the same table for thirty years. They never order. They just look at the sea."],
    ),
}
