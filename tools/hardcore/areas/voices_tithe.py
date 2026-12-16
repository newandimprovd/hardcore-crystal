"""Class voices for Area 1, TITHE CITY (rewritten 15 December after the first playtest note: too vague, they must talk about THEIR world).

The world, as the people of Tithe live it.  Finnegan's overdose turned the city into a pile of eras and clocks, and nobody here thinks that is strange.
They complain about it the way we complain about traffic.  So the lines never explain it and never wink at it.  They just use it.  Local words:
  * zones   Lowtown, Midtown and the Parish each keep their own time.  The sun comes up in each at a different hour.  A Parish day runs thirty hours.
  * the Overlap   a street where another century shows through (1911 trams beside driverless cabs, gas lamps beside glass towers, a horse with right of way).
  * from before / from after   neighbours who came from earlier or later eras.  People from after already know how things end and file anyway.
  * the glass   screens and cash machines that have started to pray, speak Latin on Sundays, or reach out.
  * the Turn   when the world turned over.  Nobody says why.  Some say somebody overslept and we are what fell out of his pockets.
  * the Old Build   the cathedral, eight centuries old, with a new lift.  The Cathars rent its basement, the Lutherans its roof, all share one boiler.
Each class still has its own worldview (a cop's quota, a priest's confession box, a banker's interest).  The world is how they say it.
`seen` is said on sighting you, `beaten` when you win, `after` if they are still standing afterwards.  populate.py draws these first, each line once,
and falls back to the area pools when a class has run out.  Rules: one specific idea per line, paraphrase never fake quote, adult and dark, no explicit
sex, plain ASCII, no semicolons or dashes, at most about 150 characters."""

VOICES = {
    "T_COP": dict(
        seen=[
            "Precinct Nine runs on 1974 rules until noon and 2031 rules after. Same suspect, different rights. The overtime is gorgeous.",
            "I seize your property in Lowtown time and write the receipt in Midtown time. The receipt is dated before I met you. Very clean.",
            "I once arrested a man for loitering in his own cell. The cell was from 1952 and the paperwork from 2040. We framed it.",
            "Foucault says the prison makes the criminals it claims to cure. We keep his book on the desk as a mission statement, next to the horse.",
            "Quota is eleven arrests a week. Thursdays the Overlap brings a few extras from the old century, so don't feel special.",
            "Justice is blind, so the body camera stays off. We have three timelines of footage and they never agree. Call it solidarity.",
            "I patrol three zones in a shift. By Parish time I'm on day two and my feet were not consulted.",
            "Don't mind the horse. The eleven o'clock horse has right of way. It's older than the traffic law and has better lawyers.",
            "Corruption is tradition. My grandfather took envelopes from the gas company. My son takes them from the glass. We call it continuity.",
            "I'd say I'm corrupt, but that implies I was honest once. That's a rumor from before the Turn.",
            "I don't hit people. I escort them into pain. This way. Mind the tram, it's from 1911 and won't stop for you.",
            "My partner's from after. He knows how every case ends and files the report anyway. That's professionalism.",
        ],
        beaten=[
            "Line of duty. Which one? The one with overtime. Which clock was I on? Put me down for all three.",
            "Write it up. Nobody will read it, but it has to exist in at least one timeline.",
            "I believed in order once. It lasted until the first shift change, which was Thursday, which came twice.",
            "Tell my wife the car's in the impound. It was always going to be, in one zone or another.",
            "That's assault on an officer. Congratulations. It's the one charge that carries over between centuries.",
            "My partner from after said I'd lose today. He was kind enough not to say how.",
            "The strange thing is I feel nothing. I assumed the pension would be in there somewhere, in 1974 or 2031.",
            "You hit like you're on commission. Don't worry. I've been dead inside longer than I've been on the force.",
            "Put me down as resisting. It's the only thing I did right in two eras.",
            "I always wondered who would arrest me. It's a relief to find out it's weather.",
        ],
        after=[
            "I'll write this up as a fall down some stairs. The city has plenty and none of them are the same age.",
            "Every cop in Tithe pays the same tithe upward. Even the ones from after. Especially them, they know the rate.",
            "Don't tell the captain I lost. He bets against us and he's losing the bet in two timelines out of three.",
            "We have a saying on the force. Nothing happened. It works in all three zones and in the 1974 files too.",
            "Evidence has a half life. Ours is about forty minutes, usually by the river. Parish minutes, so longer.",
            "My badge is real and my gun is real. My reasons are from after. I'm told I'll have them by Thursday.",
            "The new recruits are all from after. They keep asking why we bother. They're right, and they keep filing.",
            "My partner says the city runs on trust. He says it while checking my pockets and three clocks at once.",
        ],
    ),
    "T_PRIEST": dict(
        seen=[
            "The Old Build is eight centuries old and the lift is brand new. I charge for both.",
            "Confession is a database. I used to write it in a ledger. Now the glass writes it and tells the district who owes whom. Same sacrament, faster.",
            "The Cathars rent our basement and the Lutherans our roof. We share one boiler and one grudge. It's ecumenism.",
            "Why does God allow suffering? A free market in grief. I bought the pews early, back when this street still held one century.",
            "Sunday is the longest day in the Parish. Thirty hours. The collection plate is very full by hour twenty.",
            "Original sin is the best product ever launched. Everyone here is born in debt, in whichever century they land in.",
            "I take confession from a man from before and a girl from after. The sins are the same. The sins are very patient.",
            "The Church survived Rome, the Reformation and the printing press. It will survive the Turn and invoice the estate.",
            "In thirty years I've heard three real confessions. A man from after confessed to a crime that hasn't happened yet. I gave him a light penance.",
            "The bells ring noon three times. Lowtown noon, Midtown noon, Parish noon. Nobody complains. It triples the donations.",
            "I used to believe. It was exhausting. This is better. It's a job with candles and a very good alarm clock.",
        ],
        beaten=[
            "Last rites, last rites. Somebody fetch a priest. A priest from before, if possible. They actually mean it.",
            "I forgive you. It costs nothing, which is why I do it so often.",
            "It was God's will. I like saying that. It means the blame has left the building, ideally by the old door.",
            "Heaven appears to be a long queue. Here at least the queue has a roof and a clock. Three clocks.",
            "Don't be afraid, child. The thing in the dark isn't God. God would at least have called ahead.",
            "I've heard ten thousand confessions across three zones and they were all the same one. Yours is just louder.",
            "So the sermon ends the way every sermon does in every century. Someone looking at the ceiling, waiting.",
            "I stand here shriven, absolved and slightly overdrawn in three currencies.",
            "Bury me by the old wall. It's the only place in the city that stays the same age.",
        ],
        after=[
            "The collection box is warm because the guilt is warm. A man from after took the lot and left a coin from his year. It didn't make me lighter.",
            "My predecessor was found at the bottom of the bell tower. The inquiry said gravity. The congregation said grace.",
            "The bells ring themselves when someone dies, in whichever zone they die in. The dead keep the best time in the city.",
            "I've buried more people than I've baptised. The Overlap sends me the dead of three centuries. The numbers are the only thing here I don't make up.",
            "I taught a hundred boys to pray. Ninety were afraid and ten were ambitious. The ones from after were both.",
            "Mercy comes from the Latin for wages. I always found that very honest of it.",
        ],
    ),
    "T_NUN": dict(
        seen=[
            "I was a nun in the 1950s block for nineteen years. Then the Overlap moved me forward. The new neighbors think my habit is a costume.",
            "I took my vows in 1951 and they still count in this century, which is the century's mistake. I kept two. Guess which one the diocese audits.",
            "The convent keeps Parish time. A day is thirty hours so we pray extra. It's the only overtime God has ever audited.",
            "Mother Superior says every sin is one sin in different shoes. The shoes from before squeak. Those are the ones I'm after.",
            "I teach the children arithmetic and the catechism. The catechism is easier to pass. The arithmetic changes with the zone.",
            "Half my parish is from before and bets on heaven. Half is from after and has seen the odds. Both pay the same tithe.",
            "I don't pray for you. I pray against what you're about to do. The chapel is from 1230 and it carries a prayer further.",
            "Sister Agnes says the soul is a hallway with one door at the end. She never says which century the door opens in.",
            "The nuns from before wear the long habit. The nuns from after wear the short one and carry a taser. We share the chapel.",
        ],
        beaten=[
            "Ah. So the Lord does have a sense of humor. It's the cruel kind. I've missed it.",
            "I forgive you and I won't forget. They're different muscles and I've trained both.",
            "I won't ask for mercy. It's been rationed since my vows.",
            "Put me in the chapel. It's the one warm room in the city and God hates a cold corpse.",
            "Thank you. I've doubted since the first week and it feels good to be sure of something.",
            "My last prayer is for a short purgatory with a good view of you, in a century of my choosing.",
            "Kneel for me, if you must. The floor in here is cold and I won't be needing it.",
        ],
        after=[
            "You hit a nun. It's one of the three sins even the sinners won't forgive in any century. The other two are tax and decency.",
            "I kept a ledger of every sin I saw. Three volumes, one for each zone. Yours is on page one and it's on fire.",
            "Chastity was never the hard vow. The hard one was the silence. Everyone I wanted to tell is dead, ordained or from a century that won't answer.",
            "The bishop says suffering is purifying. He says it from a heated room, with a little hand bell and a view of three skylines.",
            "They'll say I fell on a rosary. The record will say it in 1951 and in 2040 and nobody will check either.",
        ],
    ),
    "T_SUIT": dict(
        seen=[
            "I don't evict anyone. The market does. I hold its coat and send the invoice. The invoice is dated tomorrow, so it's already late.",
            "Rent is the only honest religion. You can see your god, he has an address, and he comes on the first. Lowtown first, Midtown first, Parish first.",
            "I own the building you were born in. I owned it in 1890 too. The deed doesn't care which year I'm standing in.",
            "Look at that skyline. Glass tower, cathedral, gas lamp, glass tower. Every light is a family I could ruin before breakfast.",
            "I rent one flat to a man from before and a woman from after. Different decades, same rent. They've never met. It's the perfect tenancy.",
            "Gentrification is compound interest in an apron. We're doing the 1880s block next. They've been warned, by telegram.",
            "A home is a place you can't afford yet. The ones from before could, for a nickel. I keep them out of the market. For their protection.",
            "Marx said the bourgeoisie tore the old feudal ties apart. Here we left them up. The serfs from before pay a premium for nostalgia.",
            "I love the poor. They keep the numbers honest and they're the only people who show up on time in every zone.",
            "Philanthropy is rent paid to your conscience. Mine's current through March. Which March, nobody has checked.",
            "A recession is when the poor get noticed. In the Parish it runs thirty hours a day, so it feels longer.",
            "Every window in this tower is a slot for a person or a plant. The plants are from after. They never complain.",
        ],
        beaten=[
            "My bonus is cancelled. I understand. It's an unusual way to read a performance review.",
            "Well. That's a hostile takeover. I respect the form, if not the execution.",
            "My lawyers will call yours. Yours is dead. Mine is from after and calling from there, so it'll take a while.",
            "Tell the board I fought. Tell them I made it quarterly. Whichever quarter.",
            "Take the keys. They open a door you can't afford in a city you shouldn't live in.",
            "Nothing personal. That's what I say before I ruin people. It sounds different from this side.",
            "What a waste. I had a corner office. I could see all three zones and none of them were mine, it turns out.",
            "You're fired. No wait, that's me. I've been doing it backwards.",
            "I'd like to speak to a manager. Oh. That was me.",
        ],
        after=[
            "At the top there's a view of three skylines and a very small room. I thought I was lonely. It was just altitude.",
            "I never met the man who owns me. His secretary says he's thrilled. His secretary is from after and has seen the ending.",
            "Every contract I signed had a clause about happiness. I assumed it was boilerplate. It was a trapdoor and the other end is in 2040.",
            "My father held a block in 1920 and it leaked forward through three centuries. I only inherited the damp.",
            "I was a nice person once. It was a three year contract and the year I signed it in doesn't exist any more.",
            "The city sold me the air rights above Midtown. In Lowtown time the air is somebody else's. I never found a way to breathe either.",
            "The thing about owning everything is nobody stops to ask if you're all right, in any zone.",
        ],
    ),
    "T_BANKER": dict(
        seen=[
            "Interest is original sin, friend. Borrow at Lowtown noon, repay at Parish noon, and the hours between are the sin.",
            "I lend in Lowtown time and collect in Parish time. The extra eighteen hours are called interest.",
            "The vault was dug in 1890 and has a door from 2040. Nobody has ever found the middle. I keep the key to both ends.",
            "Debt is the only sacrament that compounds. Baptism fades. A good mortgage grows in the dark, under a glass tower from next year.",
            "I was audited by a man from after. He read the books off the glass and said the books were clean and the man was not.",
            "Capital has no loyalty and no calendar. I move it between the three zones every night and by morning it has interest. Nobody asks whose.",
            "Our cash machine on Fourth speaks Latin on Sundays. Withdrawals are up. People feel absolved.",
            "I keep a spreadsheet on everyone in this district. Yours says unlikely to survive Q2. Whichever Q2 that is.",
        ],
        beaten=[
            "That wasn't a fair fight. That was a hostile liquidation, and I should have read the signs.",
            "I accept the loss at the prevailing rate. Which zone's rate, I couldn't tell you.",
            "The interesting thing about dying is there's no overdraft. It's refreshingly final.",
            "Write it off. Everything gets written off eventually, in every zone. It's the one thing the bank and the grave agree on.",
            "I've always believed in diversification. Please check my other bodies.",
            "I always imagined someone would collect. I didn't think it would be so personal.",
        ],
        after=[
            "I told them every portfolio is a prayer. They laughed. A man from after saw the returns and wouldn't tell me which way they went.",
            "The vault is empty. I emptied it in the eighteen hours between Lowtown midnight and Parish midnight. Nobody audits that window.",
            "I loved a woman once. She came from after. She asked me to value her. I returned a number. She already knew it.",
            "Trust is a currency. I've counterfeited it for thirty years across three zones and nobody noticed the difference.",
            "I used to dream I was rich. Now I dream I'm audited by a man from after. It's a nicer dream. It ends with someone caring.",
        ],
    ),
    "T_BEGGAR": dict(
        seen=[
            "Spare change? Spare a century. I'll take either. Right now I've got neither and a very good view of both.",
            "Stand out of my shade. It belongs to a tower from after. They built it over my pitch and charged me for the darkness.",
            "I'm the only honest accountant in the district. I count in all three zones and I still come out at nothing.",
            "My pitch is by the cathedral. Three bell times a day, so three rounds of the pious. Business triples. Charity doesn't.",
            "I was a clerk in a tram office from 1911. I counted other people's money for thirty years. My own was always one digit short.",
            "The meek shall inherit the earth. I've been in that line eleven years. A man from after says the line is still there in his time.",
            "I keep a cup and the cup keeps me. It's from 1930 and it takes coins from every century. Most reliable thing in Tithe.",
            "A man from after gave me a coin once. It said a year I haven't reached. I'm saving it for the day I do.",
            "Poverty is the only thing that costs the same in all three zones. I find that a comfort.",
        ],
        beaten=[
            "Ah. Now I own nothing and you've taken that too. Efficient. A man from after would have charged me.",
            "I'm warm. Isn't that funny. First time since the Turn.",
            "Tell the cold I'll be a while. It's the same cold in every century. It'll wait.",
            "You're the first person who looked at me in months. A bit rough, the introduction.",
            "I'll take the blow. Free things are scarce.",
            "Tell them I died in the open. Outdoors costs the same in every century.",
            "I forgive you. It's a luxury I never had to pay for.",
        ],
        after=[
            "I keep a blanket for the dead. They turn up from every century. They never ask where they are. They ask for the blanket.",
            "The priest gives me a coin on Sundays. I give it back Monday. We both feel generous and nothing changes in any zone.",
            "Hunger is honest and it's the same in every zone. The only liar on this street is the man handing you a tract from 1840.",
            "The rich have lawyers. The poor have each other. I have a pigeon who remembers the 1880s, is loyal and eats more than he should.",
            "I was somebody's neighbor in 1920. Everyone's gone. The building's still here, only now it's on a different street.",
        ],
    ),
    "T_THUG": dict(
        seen=[
            "Life here is nasty, brutish and short. The ones from before say it was worse. The ones from after say it gets shorter. I supply the short.",
            "Nothing personal. The city has no room for personal. It has room for protection and I'm the protection. Three zones, one rate.",
            "Everybody here is afraid of somebody. The ones from before fear God and the ones from after fear the glass. I sell protection from both.",
            "I do violence because it's the only job where the manager doesn't pretend to like me. Same wage in every zone, mostly teeth.",
            "You walked onto my corner. That's a sin around here. The penance is a hospital. The hospital's from 1940 so bring cash.",
            "Give me what's in your bag. Then I'll tell you what's in mine. It's a better story, and it's from before.",
        ],
        beaten=[
            "Huh. So that's what the feeling's called. I'd always heard it was worse.",
            "Take the knife. It's from 1890 and it never opened anything I wanted.",
            "My mother wanted me to be a priest. She's from before and she'll be so pleased. It's a clean death. Almost clerical.",
            "I'm not scared. I'm very surprised at how it ends. It doesn't even rhyme.",
            "Don't tell the boss I went easy. I did not go easy. You just didn't.",
        ],
        after=[
            "I'm not a bad guy. I'm a guy in a bad economy. The economy is from after and more violent than I am.",
            "I wanted to be a carpenter. They asked for a deposit in a currency from 2060. I asked for a different life. We settled on a knife.",
            "The cops take my money on the corner and the church takes it on Sundays. Thirty hours of Sunday. I'm the only honest tax in town.",
            "They say crime pays. Nobody says in which zone the payments clear.",
        ],
    ),
    "T_CHOIR": dict(
        seen=[
            "I'm eleven in the Parish and eleven in Midtown but nobody agrees how old that makes me in Lowtown. I feel dizzy every time I look at the ceiling.",
            "I sing about heaven because earth has no vacancies, in any century. The landlord says it's a metaphor. He sits in the front pew.",
            "Father says I've got the voice of an angel. A man from after told me the angels' pay is just as bad in his time.",
            "We rehearse for Sunday. Sunday's thirty hours long in the Parish. We rehearse the whole time.",
            "They told me not to talk to strangers. All of Tithe is strangers and half of them are from other centuries. How do you avoid that?",
            "I know the hymns from before and the hymns from after. They're the same hymn. Nobody changed a word of the hopelessness.",
        ],
        beaten=[
            "Oh. So that's the part nobody rehearses.",
            "Tell the choir the last note was flat. I did it on purpose. It's the first thing I ever chose.",
            "I'm not sorry. I'm very tired of being sorry.",
            "Can you sing something? I've only heard the loud ones. A man from after says there are quiet ones. He wouldn't hum any.",
            "Thank you for not being nicer. The nice ones are the ones who lie.",
        ],
        after=[
            "The priest says the voice breaks at fourteen. In the Parish it breaks at nineteen because the years run longer. I'm moving.",
            "I'll sing at your funeral. It's the only job in the parish with a regular wage.",
            "Everyone in my row wants to be good. I'd settle for being able to leave. In any century.",
            "The altar boy next to me sold his candles to a man from after for a coin of his own year. He's the only one who's learned how God works.",
        ],
    ),
    "T_SISTER": dict(
        seen=[
            "I nurse the dying for the parish. Fourteen this month. It means the ward's full and the fund is healthy.",
            "The ones from before ask for a priest. The ones from after ask the glass to hold their hand. I give them a pillow either way.",
            "Half my patients are from before. They can't believe we have antibiotics. The other half are from after. They can't believe we don't have better.",
            "They call me Sister because the hospital wanted a word that sounds like family and charges like a hospital. Billing runs on three clocks, so it's always overdue.",
            "Some Thursdays the Overlap opens a window on a plague year. Same smell, different century. I keep the curtains drawn. It spares the patients.",
            "Compassion is a muscle. Mine's very strong. It has lifted the dying of every century we get. It could lift you clean off the ground.",
        ],
        beaten=[
            "Lie still. I've said it to so many. It sounds different from this side.",
            "Don't pity me. I've rationed it for forty years and there isn't any left.",
            "Sister's the wrong word. They should have called me Clerk of the Last Hour.",
            "A pillow, please. It's the only mercy in the building that's the same in every century and has no fee.",
        ],
        after=[
            "The ward has nine beds and eleven patients. The two extra are from before and won't mind the floor. We solve the rest with arithmetic.",
            "I washed the bodies for twenty years, of every century. Nobody washes mine. That's the contract.",
            "We say passed away because dumped needs a licence and the licence office is on the 1923 floor.",
        ],
    ),
    "T_ALTARBOY": dict(
        seen=[
            "I carry the wine. I've never carried all of it. Father pretends not to count and I pretend not to drink. It's the one thing all three zones agree on.",
            "I hear what the booth hears if I stand at the right pillar. The whole parish is a small disaster in a good hat. I keep files.",
            "I told Father God is dead. He said ask a man from after. I did. The man wouldn't say, which I think is worse.",
            "I'm twelve and I know three things. Everyone is for sale, everyone is overpriced and the wine is watered. I water it from the tap in the 1911 sacristy.",
            "I ring the bell where people look up. I ring it three times, once a zone. Triple the collection, same boy.",
            "Candles cost a dollar. I sell them for a dollar fifty to the ones from after, who pay in whatever they carry. I own six kinds of coin now.",
        ],
        beaten=[
            "Ow. Oh. So that's what that is. I thought Father was being poetic.",
            "I sold the collection plate yesterday to a man from after. Don't let them look under the pulpit.",
            "Tell the bell I'm sorry. It never did anything wrong. It just hung there ringing, like the rest of us.",
            "Don't light a candle. They cost a dollar fifty.",
        ],
        after=[
            "I worked out what the sacrament costs. It's less than the wine. Nobody reads the books. The books are in three calendars.",
            "Father says I'll make a fine priest. He says it like a threat. He's from before. He's right.",
            "Children aren't innocent. We're just people with no leverage yet. The ones from after already have it. They're terrifying.",
        ],
    ),
    "T_HOODIE": dict(
        seen=[
            "Camus said imagine Sisyphus happy. I'm trying. The boulder is rent and the hill is this block. The hill moves every Overlap.",
            "I don't have a plan. Plans are for people with a future. I have Tuesday. Up in the Parish it's thirty hours long. That's plenty.",
            "I'm not angry. Angry is a feeling and I sold mine for bus fare. The bus was from 1963. It still took cash.",
            "Nobody sees my face. The ones from before think it's a monk's hood. The ones from after think it's a brand.",
            "I wait in the dark because light costs money. Same reason I stay quiet. Quiet is free in every zone.",
        ],
        beaten=[
            "Good. Take the corner. It was never mine. I just stood on it the longest.",
            "I'll take that as an answer. I didn't know there was a question.",
            "Tell nobody. Nobody's the only one who'd listen anyway.",
            "It's not so bad down here. About the same as up there in the Overlap. Quieter.",
        ],
        after=[
            "I tagged every wall in the district. They paint over it by morning, in whichever decade they're painting. We have an arrangement.",
            "People from before say a hoodie is scary. People from after say it's retro. It's a cheap coat that says please don't ask. You asked.",
        ],
    ),
    "T_PUNK": dict(
        seen=[
            "No gods, no landlords, no cover charge. Okay, a small cover charge. The amps are on a payment plan from a bank that doesn't exist yet.",
            "Anarchy means no rulers. In this city I get rulers from every century at once. It's a very crowded anarchy.",
            "We play the club on Ninth. It's 1977 on the left side of the room and 2034 on the right. Nobody agrees on the beat.",
            "Burn it down, I say. The city never stays burnt. It comes back in a different century with a worse landlord. Watch me get creative with your face.",
            "I got a tattoo that says NO FUTURE. A guy from after told me I'm technically wrong. I told him to get out.",
        ],
        beaten=[
            "Okay, that's actually very punk. You weren't even in the band. You just ended it.",
            "I wanted a loud death. This one's a bit muted. Can someone turn the amps up.",
            "Great. Now I'm a martyr for something and I don't even know what.",
            "Stage dive me into the grave. I hear the pit is lovely.",
        ],
        after=[
            "Selling out would be nice. A man from after offered me a deal in a currency that doesn't exist yet. I took the exposure.",
            "Our first album was called Landlord. The second was Eviction. We peaked at the third, Condo. The fourth is from after and we haven't written it.",
            "The cops love us. We play the same three chords as their sirens, from two different decades.",
        ],
    ),
    "T_BUSKER": dict(
        seen=[
            "I play for tips. Last month I got eleven dollars, a button and a coin from the year 2080. The coin was the most sincere thing anyone gave me.",
            "I busk outside the cathedral. The acoustics are holy and the bishops are deaf. The bell goes three times a day so I play in the gaps.",
            "Music is the only thing all three zones hear the same. Even a man from before taps his foot. I live on the foot.",
            "I play one song. It's about a girl I never met, from before the Turn I think. The crowd doesn't care. That's the point of a crowd.",
            "Everybody walks past. It's a kind of applause if you squint. Fast applause, in whichever zone.",
        ],
        beaten=[
            "Take the guitar. It has four strings left and two of them lie.",
            "The last song is free. It's the only one I wrote that I meant.",
            "Play it at my funeral. Don't play it well. Nobody ever has, in any century.",
        ],
        after=[
            "I wrote a hymn about this city. The clergy loved it and asked for a version without the words. The glass played it back to me in 2050.",
            "Somebody dropped a button in my case again. It's from the year 2080. I'm keeping the button.",
        ],
    ),
    "T_ENFORCER": dict(
        seen=[
            "Weber said the state holds the monopoly on legitimate violence. I'm a subsidiary. The franchise fee is reasonable in any zone.",
            "I collect for the parish. Not the tithes. The interest on the tithes. Parish interest runs thirty hours a day.",
            "I've never hurt anyone who didn't owe. Everyone owes. Even the ones from after. They owe for the future.",
        ],
        beaten=[
            "Tell them the account is settled in all three zones. Tell them I closed it myself.",
            "I always knew I'd be paid in kind.",
        ],
        after=[
            "The thing about debt is the interest outlives the debtor across centuries. It's the closest thing I've seen to an immortal soul.",
        ],
    ),
    "T_DRIFTER": dict(
        seen=[
            "I walk because standing still is where they get you. I've been walking since before the Turn. The Turn's still where I left it.",
            "Heraclitus said you can't step in the same river twice. I've stepped in the same puddle eleven years running. Different century, same wet.",
            "Every town has a church and a jail on the same street. Here they're from different eras. I sit between them and watch who gets there first.",
        ],
        beaten=[
            "Good place for it. There's a crack in the pavement here that I know by name.",
            "Don't bury me in this city. Feed me to the road. It's the one thing that's the same age everywhere.",
        ],
        after=[
            "The road goes on. It's the one thing in the city that's the same age at both ends. I'm told it ends at the sea.",
        ],
    ),
    "T_ACCOUNTANT": dict(
        seen=[
            "Double entry means every good deed has a matching sin on the other page. I keep one ledger per zone. You're in the red in all three.",
            "I counted every person in this district in all three zones. The totals never agree. I was told to average them. The average is nobody.",
            "I work in a government office from 1923 with a computer from 2041. The forms still take six weeks. I find that very reassuring.",
            "I'll make this simple. Your life is an expense. I've been asked to find savings. The forms come from after, so it's pre approved.",
        ],
        beaten=[
            "You've balanced the books. Violently, but balanced.",
            "Please attach a receipt to my body. For next of kin or the next audit, whichever comes first, in whichever zone.",
        ],
        after=[
            "Death is the final write off. It's the only line item that balances in all three zones.",
        ],
    ),
}
