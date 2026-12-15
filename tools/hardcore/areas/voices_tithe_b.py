"""More class voices for Area 1, TITHE CITY (15 December): extra lines for the big classes (cops, suits, priests, beggars, nuns, bankers) and a first set
for the classes that had none (sisters, altar boys, hoodies, punks, buskers, enforcers, drifters, accountants).  voices_tithe.py merges MORE into VOICES.
Same rules as there: one specific idea per line, paraphrase never fake-quote, adult and dark, no explicit sex, plain ASCII, no semicolons or dashes."""

MORE = {
    "T_COP": dict(
        seen=[
            "They say a cop who takes nothing is dangerous. I'm very safe. I take everything, then a little more for the walk home.",
            "Foucault wrote that the prison manufactures the criminals it claims to cure. We keep the book at the front desk as a mission statement.",
            "I'd love to say I'm corrupt. That implies I was honest once, and that's a rumor from my academy days.",
            "I don't hit people. I escort them into the concept of pain. Please, the door's this way.",
            "Justice is blind, so I keep the body camera off. Call it solidarity.",
            "I once arrested a man for loitering in his own cell. The paperwork was lovely. We framed it.",
        ],
        beaten=[
            "I'm dying in the line of duty. Which duty? The one with overtime.",
            "Don't worry about the paperwork. It never worked before either.",
            "I believed in order once. It lasted until the first shift.",
            "Tell my wife the car is in the impound. Tell her it always was going to be.",
        ],
        after=[
            "We have a saying on the force. Nothing happened. We say it before. We say it after. We say it in our sleep.",
            "Evidence has a half life. Ours is about forty minutes, usually by the river.",
            "My badge is real and my gun is real. My reasons are a rumor I started myself.",
        ],
    ),
    "T_SUIT": dict(
        seen=[
            "You can't be evicted from the soul. Mine's paid off. Sadly it's in a district I don't own yet.",
            "Marx said the bourgeoisie tore asunder the motley feudal ties without pity. I read it on the plane and found it very encouraging.",
            "I love the poor. Honestly. They keep the numbers honest and they are the only people who always show up.",
            "Every window in this tower is a slot I could fill with a person or a plant. Plants never complain. I'm lobbying the board.",
            "Philanthropy is rent paid to your conscience. Mine is current through March.",
            "A recession is when the poor get noticed. The rest of the time it's just economics.",
        ],
        beaten=[
            "My bonus is cancelled. I understand. It's an unusual way to read a performance review.",
            "You're fired. No wait, that's me. I've been doing it backwards.",
            "Tell the board I fought. Tell them I made it quarterly.",
            "What a waste. I had a corner office. I could see the whole city and none of it was mine, it turns out.",
        ],
        after=[
            "At the top there's a view and a very small room. I thought I was lonely. It was just altitude.",
            "I never met the man who owns me. His secretary says he's thrilled.",
            "Every contract I signed had a clause about happiness. I assumed it was boilerplate. It was a trapdoor.",
        ],
    ),
    "T_PRIEST": dict(
        seen=[
            "The Church survived Rome, the Reformation and the printing press. It will survive you and invoice your estate.",
            "Nietzsche called Christianity a slave morality. I find that very flattering. Slaves are loyal and they show up on Sundays.",
            "Original sin is the best product ever launched. Everyone is born in debt and nobody can find the lender.",
            "In thirty years I've heard three real confessions. The rest was gossip with a sorry on the end.",
            "If there is no God, who counts the collection? I do. I count it nightly. That is the proof.",
        ],
        beaten=[
            "Last rites, last rites. Somebody fetch me a priest. Oh. Right.",
            "I stand here shriven, absolved and slightly overdrawn.",
            "It was God's will. I like saying that. It means the blame has left the building.",
        ],
        after=[
            "My predecessor was found at the bottom of the bell tower. The inquiry said gravity. The congregation said grace.",
            "I've buried more people than I've baptised. The numbers are the only thing in this church I don't make up.",
        ],
    ),
    "T_BEGGAR": dict(
        seen=[
            "I keep a cup and the cup keeps me. It's the most stable relationship I've ever had.",
            "Everyone says they'd give if they could. I've never met anyone who could.",
            "The meek shall inherit the earth. I've been in that queue eleven years. The queue is a damp pavement.",
        ],
        beaten=[
            "I'll take the blow. Free things are scarce.",
            "Tell them I died in the open. It's cheaper than indoors.",
        ],
        after=[
            "The rich have lawyers. The poor have each other. I have a pigeon, who's loyal and eats more than he should.",
        ],
    ),
    "T_NUN": dict(
        seen=[
            "I was a bride of Christ for nineteen years. The divorce was quiet. He didn't contest and neither did anyone else.",
            "Mother Superior says every sin is the same sin in different shoes. I've been collecting the shoes.",
            "I teach the children arithmetic and the catechism. The catechism is easier to pass.",
        ],
        beaten=[
            "I won't ask for mercy. It has been rationed since my vows.",
            "Put me in the chapel. It's the only warm room in the city and God hates a cold corpse.",
        ],
        after=[
            "They'll say I fell on a rosary. They'll say it with a straight face and a long one.",
        ],
    ),
    "T_BANKER": dict(
        seen=[
            "I was audited by God once. It went badly. He said the books were clean and the man was not.",
            "I keep a spreadsheet on everyone in this district. Yours has a cell that says unlikely to survive Q2. A tidy forecast, I think.",
        ],
        beaten=[
            "I've always believed in diversification. Please check my other bodies.",
        ],
        after=[
            "Trust is a currency. I've counterfeited it for thirty years and nobody noticed the difference.",
        ],
    ),
    "T_SISTER": dict(
        seen=[
            "I nurse the dying for the parish. Fourteen this month. It's a nice number. It means the ward is full and the fund is healthy.",
            "People ask what I do for the ones who won't get better. I give them a pillow and a blessing. Sometimes the order differs.",
            "Camus wrote that a plague shows there is more to admire in people than despise. Camus never had to bill the families.",
            "They call me Sister because the hospital wanted a word that sounds like family and charges like a hospital.",
            "I hold their hands at the end. It's the one part of the job they can't overcharge for, so I do it quickly.",
            "Compassion is a muscle. Mine is very strong. It could lift you clean off the ground. Shall we test it?",
        ],
        beaten=[
            "Lie still. I've said it to so many. It sounds different from this side.",
            "Don't pity me. I've spent forty years rationing it and there isn't any left.",
            "Sister is the wrong word. They should have called me Clerk of the Last Hour.",
            "A pillow, please. It's the only mercy in the building that doesn't have a fee.",
        ],
        after=[
            "The ward has nine beds and eleven patients. We solve that with a slow, regular arithmetic.",
            "I washed the bodies for twenty years. Nobody washes mine. That's the contract.",
            "We say passed away because dumped needs a licence.",
        ],
    ),
    "T_ALTARBOY": dict(
        seen=[
            "I carry the wine. I've never carried all of it. Father pretends not to count and I pretend not to drink. It's called ritual.",
            "I hear what the booth hears if I stand at the right pillar. This whole parish is a small disaster in a good hat. I keep files.",
            "Nietzsche said God is dead. I said so to Father and he asked who then was paying me. I've been quiet since.",
            "I'm twelve and I know three things. Everyone is for sale, everyone is overpriced and the wine is watered. I water it.",
            "I ring the bell at the part where people look up. It's the only moment anyone in this city looks up. I'd like to see what happens if I stop.",
            "Candles cost a dollar. I sell them for a dollar fifty and call it inflation. Father says I'm gifted.",
        ],
        beaten=[
            "Ow. Oh. So that's what that is. I thought Father was being poetic.",
            "I sold the collection plate yesterday. Don't let them look under the pulpit.",
            "Tell the bell I'm sorry. It never did anything wrong. It just hung there ringing, like the rest of us.",
            "Don't light a candle. They cost a dollar fifty.",
        ],
        after=[
            "I worked out what the sacrament costs. It's less than the wine. It's a scandal and nobody reads the books.",
            "Father says I'll make a fine priest. He says it like a threat and he's right.",
            "Children aren't innocent. We're just people who haven't got leverage yet.",
        ],
    ),
    "T_HOODIE": dict(
        seen=[
            "Camus said imagine Sisyphus happy. I'm trying. The boulder is rent and the hill is this block.",
            "I don't have a plan. Plans are for people with a future. I have Tuesday. Tuesday's plenty.",
            "I'm not angry. Angry is a feeling and I sold mine to buy bus fare. There wasn't a bus.",
            "Nobody sees my face. It's the one thing I own in this city that depreciates slower than everything else.",
            "I wait in the dark because light costs money. Same reason I stay quiet. Quiet is free.",
        ],
        beaten=[
            "Good. Take the corner. It was never mine. I just stood on it the longest.",
            "I'll take that as an answer. I didn't know there was a question.",
            "Tell nobody. Nobody's the only one who'd listen anyway.",
            "It's not so bad down here. About the same as up there. Quieter.",
        ],
        after=[
            "I tagged every wall in the district. They paint over it by morning. We have an arrangement. They need me to keep painting.",
            "People say a hoodie is scary. It's a cheap coat that says please don't ask. You asked.",
        ],
    ),
    "T_PUNK": dict(
        seen=[
            "No gods, no landlords, no cover charge. Okay, a small cover charge. The amps are on a payment plan.",
            "Anarchy means no rulers. I'm the only one in the band who understands that, and also the drummer's landlord.",
            "I got a tattoo that says NO FUTURE. The artist said the spelling was wrong. It should have said NO REFUNDS.",
            "Bakunin said the passion for destruction is a creative passion. Fine. Watch me get creative with your face.",
            "Rebellion is a market. I'm just the brand with the worst margins.",
        ],
        beaten=[
            "Okay, that's actually very punk. You weren't even in the band. You just ended it.",
            "I wanted a loud death. This one's a bit muted. Can someone turn the amps up.",
            "Great. Now I'm a martyr for something and I don't even know what.",
            "Stage dive me into the grave. I hear the pit is lovely.",
        ],
        after=[
            "Selling out would be nice. Nobody's offered.",
            "Our first album was called Landlord. The second was Eviction. We peaked at the third, which was called Condo.",
            "The cops love us. We play the same three chords as their sirens.",
        ],
    ),
    "T_BUSKER": dict(
        seen=[
            "I play for tips. Last month I made eleven dollars and a button. The button was the most sincere thing anyone gave me.",
            "Nietzsche said without music life would be a mistake. He never played for tips or he'd have found other mistakes.",
            "I play one song. It's about a girl I never met. The crowd doesn't care. That is the point of a crowd.",
            "Everybody walks past. It's a kind of applause if you squint. Fast applause.",
            "I busk outside the cathedral because the acoustics are holy and the bishops are deaf.",
        ],
        beaten=[
            "Take the guitar. It has four strings left and two of them lie.",
            "The last song is free. It's the only one I wrote that I meant.",
            "Play it at my funeral. Don't play it well. Nobody ever did.",
        ],
        after=[
            "I wrote a hymn about this city. The clergy loved it and asked for a version without the words.",
            "Somebody dropped a button in my case again. I'm keeping the button.",
        ],
    ),
    "T_ENFORCER": dict(
        seen=[
            "Weber said the state holds the monopoly on legitimate violence. I'm a subsidiary. The franchise fee is reasonable.",
            "I collect for the parish. Not the tithes. The interest on the tithes.",
            "I've never hurt anyone who didn't owe. Everyone owes. It's a very clean policy.",
        ],
        beaten=[
            "Tell them the account is settled. Tell them I closed it myself.",
            "I always knew I'd be paid in kind.",
        ],
        after=[
            "The thing about debt is the interest outlives the debtor. It's the closest thing I've seen to an immortal soul.",
        ],
    ),
    "T_DRIFTER": dict(
        seen=[
            "I walk because standing still is where they get you. I've been walking since the war. The war is still where I left it.",
            "Heraclitus said you can't step in the same river twice. I've stepped in the same puddle eleven years running. Different river, same wet.",
            "Every town has a church and a jail on the same street. I sit between them and watch who gets there first.",
        ],
        beaten=[
            "Good place for it. There's a crack in the pavement here that I know by name.",
            "Don't bury me in this city. Feed me to the road.",
        ],
        after=[
            "The road goes on. I'm told it ends at the sea. I'm told a lot of things by people who don't walk.",
        ],
    ),
    "T_ACCOUNTANT": dict(
        seen=[
            "Double entry means every good deed has a matching sin on the other page. I've audited you. You're in the red.",
            "I counted every person in this district. The number falls every year and the budget stays the same. That's efficiency.",
            "Kafka understood the system. He just filed it under fiction. I file it under Q3.",
            "I'll make this simple. Your life is an expense. I've been asked to find savings.",
        ],
        beaten=[
            "You've balanced the books. Violently, but balanced.",
            "Please attach a receipt to my body. For next of kin or the next audit, whichever comes first.",
        ],
        after=[
            "Death is the final write off. It's the only line item nobody disputes.",
        ],
    ),
}
