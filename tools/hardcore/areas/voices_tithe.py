"""Class voices for Area 1, TITHE CITY (14 December).  The old pools (a1_text.py) hand any line to any class, so a priest could speak a cop's quip.
Here each class has its own worldview, said in its own words: `seen` is what the person says on sighting you (who they are and what they believe),
`beaten` what they say when you win, `after` what they say if they are still standing afterwards.  populate.py draws these first, once each and
never twice, and falls back to the area pools when a class has run out.  Rules for the writing: one specific idea per line and not just a joke,
paraphrase never fake-quote, no name dropping without a point, adult and dark, no explicit sex.  Plain ASCII, no semicolons or dashes."""

VOICES = {
    "T_COP": dict(
        seen=[
            "I'm not here to catch criminals. A caught criminal is a closed file. I'm here to keep the file open and the overtime coming.",
            "Civil forfeiture is a sacrament in this city. You hand me your property and I give you a receipt. Mostly the receipt is a bruise.",
            "Do you know why the lights in a precinct never go off? Nobody trusts what they'd see. Come here, I'll show you the dark.",
            "My quota is eleven arrests a week and the city has one decent person left. You look like a decent person. Sorry. It's arithmetic.",
            "They taught us that a badge is a promise to the public. The public is a rumor. The badge is real. Guess which one I protect.",
            "I watch because watching is the job. Whether anything happens is a separate department and I've never met them.",
        ],
        beaten=[
            "Fine. Write it up. Nobody will read it, but it's important that it exists.",
            "The strange thing is I feel nothing. I assumed the pension would be in there somewhere.",
            "You hit like you're on commission. Don't worry. I've been dead on the inside longer than I've been a cop.",
            "Put me down as resisting. I want it on record that it was the only thing I ever did right.",
            "That's assault on an officer. Congratulations, you finally have something to be proud of.",
            "I always wondered who'd arrest me. It's a quiet kind of relief to find out it's weather.",
        ],
        after=[
            "I'll write this as a fall down some stairs. The city has plenty of stairs and no witnesses.",
            "Every cop in Tithe pays the same tithe upward. I just wanted to be paid downward once.",
            "Don't tell the captain I lost. He bets against us and he's losing the bet.",
            "You're not the first thing that's gone wrong here. You're just the first that told me before it did.",
            "My partner says the city runs on trust. He says it while checking my pockets.",
        ],
    ),
    "T_PRIEST": dict(
        seen=[
            "Augustine said the city of God and the city of man are tangled together until the end. I run the tangle. The fee is modest.",
            "Confession is the oldest database on earth. You tell me your sins and I tell the district who owes whom. We call it forgiveness. It balances.",
            "Why does God allow suffering? A free market in grief. I merely arrived early and bought up the pews.",
            "The parish rolls were burned in a fire last spring. We were very sorry. We are also now owed by everyone.",
            "Doubt is a gift, my child. I sell the cure for it. It comes in a collection plate and it is not returnable.",
            "I used to believe. It was exhausting. This is better. This is merely a job with candles.",
        ],
        beaten=[
            "So the sermon ends the way every sermon does. With someone looking at the ceiling and waiting.",
            "I forgive you. It costs nothing, which is why I do it so often.",
            "If there is a judgment I would like to point out that I always paid my tithe to myself on time.",
            "Heaven appears to be a long queue. Here at least the queue has a roof.",
            "Don't be afraid, child. The thing in the dark isn't God. God would at least have called ahead.",
            "I've heard ten thousand confessions and they were all the same one. Yours is just louder.",
        ],
        after=[
            "The collection box is warm because the guilt is warm. Take what you want. It will not make you lighter.",
            "I taught a hundred boys to pray. Ninety were afraid. Ten were ambitious. Both groups sing very loudly.",
            "There's a rumour that the bells ring themselves when someone dies. They do. I've been oiling the ropes since morning.",
            "Mercy comes from the Latin for wages, you know. I have always found that very honest of it.",
        ],
    ),
    "T_NUN": dict(
        seen=[
            "Simone Weil said attention is the rarest form of generosity. I am paying you the most attention anyone ever has. Do not waste it.",
            "Pascal bet on God because the odds were good. I bet on the Church because the odds were fixed. Both of us are still here.",
            "I took vows of poverty, chastity and obedience. I kept two. Guess which one the diocese noticed.",
            "I do not pray for you. I pray against what you're about to do. It's a small, clerical distinction but I am proud of it.",
            "The convent was closed for repairs. The repairs are me. I am applying them to you now.",
            "Sister Agnes says the soul is a long hallway with one door at the end. She never says what the hallway is for.",
        ],
        beaten=[
            "Ah. So the Lord does have a sense of humor. It's the cruel kind. I've missed it.",
            "I forgive you, and I will not forget. These are different muscles and I've trained both.",
            "Kneel for me, if you must. The floor in here is cold and I won't be needing it.",
            "My last prayer is for a short purgatory with a good view of you.",
            "Thank you. I've doubted since the first week and it feels good to be sure of something.",
        ],
        after=[
            "You hit a nun. That's one of the three sins even the sinners won't forgive. The other two are tax and decency.",
            "I kept a ledger of every sin I saw. It's three volumes. Yours is on the first page and the first page is on fire.",
            "Chastity was never the hard vow. The hard one was the silence. Everyone I wanted to tell is dead or ordained.",
            "The bishop says suffering is purifying. He says it from a heated room, with a little hand bell.",
        ],
    ),
    "T_SUIT": dict(
        seen=[
            "I don't evict anyone. The market does. I merely hold its coat and send the invoice.",
            "Rent is the only honest religion. You can see your god, he has an address, and he comes on the first of the month.",
            "I own the building you were born in, the building you'll be buried from, and the lease on the grave. Synergy.",
            "Look at that skyline. Every light is a family I could ruin before breakfast. I say so with great respect.",
            "A home is a place you can't afford yet. Once you can afford it, it's an asset. Either way it isn't a home.",
            "Gentrification is just compound interest wearing an apron. I'd love to give you the tour. The tour is a fight.",
        ],
        beaten=[
            "Well. That's a hostile takeover. I respect the form, if not the execution.",
            "My lawyers will call yours. Yours, I mean. Your lawyer is dead. That's their problem.",
            "I feel cheated. I'd like to speak to a manager. Oh, that was me.",
            "Take the keys. They open a door you can't afford, in a city you shouldn't live in.",
            "Nothing personal. That's what I say before I ruin people. It sounds different from this side.",
        ],
        after=[
            "The thing about owning everything is nobody ever stops to ask if you're all right.",
            "My father said a man's worth is what he can hold. I held too much. It leaked.",
            "I was a nice person once. It was a three-year contract. They didn't renew.",
            "The city sold me the air rights. I never found a way to breathe them.",
        ],
    ),
    "T_BANKER": dict(
        seen=[
            "Interest is original sin, friend. You owe more than you borrowed because borrowing is a kind of sin and time is the priest.",
            "Max Weber said the Protestant ethic built capitalism. I said it made the vault. We're both proud of the paperwork.",
            "I don't lend money. I lend hope and invoice the difference. It sells better than gold.",
            "Debt is the only sacrament that compounds. Baptism fades. Communion fades. A good mortgage grows in the dark.",
            "Everyone dreams of being free. Nobody dreams of being solvent. I make a living from the gap.",
            "Capital has no loyalty and no skin. I am its representative, so naturally I am very proud of the arrangement.",
        ],
        beaten=[
            "That wasn't a fair fight. It was a hostile liquidation, and I regret not seeing the signs.",
            "I accept the loss. Please note that the loss is accepted at the prevailing rate.",
            "The interesting thing about dying is there's no overdraft. It's refreshingly final.",
            "I always imagined someone would eventually collect. I didn't think it would be so personal.",
            "Write it off. Everything gets written off eventually. That's the one thing the bank and the grave agree on.",
        ],
        after=[
            "I told them every portfolio is a prayer. They laughed. I've been right for thirty years and nobody pays for correct.",
            "The vault is empty. I know because I'm the one who emptied it. Nobody ever asks the banker where it went.",
            "I used to dream I was rich. Now I dream I'm audited. It's a nicer dream, it ends with someone caring.",
            "I loved a woman once. She asked me to value her. I returned a number. She didn't take the offer.",
        ],
    ),
    "T_BEGGAR": dict(
        seen=[
            "Diogenes told Alexander the Great to stand out of his sun. I'm asking you to stand out of my shade. Same dignity. Smaller empire.",
            "I'm the only honest accountant in this district. I put exactly what I own on the pavement in front of me.",
            "You can look away if you like. Everyone does. It's the only exercise this block gets.",
            "I was a respected man once. Then I became a cheap one. The city has no price for respected.",
            "Spare change? Spare anything. I'm not proud. Pride was the first thing they repossessed.",
            "Poverty is a lesson. The tuition is the lesson. The teacher is hunger and he's very bad at marking.",
        ],
        beaten=[
            "Ah. Now I own nothing and you've taken that too. Your efficiency is a credit to the city.",
            "I'm warm. Isn't that funny. I haven't been warm since the war.",
            "Tell the cold I'll be a while.",
            "You're the first person who looked at me in months. A bit rough, the introduction.",
            "I forgive you. It's a luxury I never had to pay for.",
        ],
        after=[
            "I keep a blanket for the dead. There's no use for it but someone should have it.",
            "The priest gives me a coin on Sundays. I give it back on Mondays. We both feel generous and nothing changes.",
            "Hunger is honest. The only liar on this street is the man giving you a tract.",
            "I was a clerk. I counted other people's money for thirty years. My own was always short by one digit.",
        ],
    ),
    "T_THUG": dict(
        seen=[
            "Hobbes said life is nasty, brutish and short. I just supply the short.",
            "Nothing personal. The city has no room for personal. It has room for protection and I'm the protection.",
            "Everybody here is afraid of somebody. I work out who, then I sell them protection from the somebody. It's the only honest supply chain.",
            "I do violence because it's the only job where the manager doesn't pretend to like me.",
            "Give me what's in your bag. Then I'll tell you what's in mine. It's a better story than yours.",
            "You walked into my corner. That's a sin around here. The penance is a hospital. Maybe a mortuary.",
        ],
        beaten=[
            "Huh. So that's what the feeling's called. I'd always heard it was worse.",
            "Take the knife. It's just a knife. It was never going to open anything I wanted.",
            "My mother wanted me to be a priest. She's going to be so pleased. It's a clean death. Almost clerical.",
            "I'm not scared. I'm just very, very surprised at how it ends. It doesn't even rhyme.",
            "Don't tell the boss I went easy. I did not go easy. It's just that you were not.",
        ],
        after=[
            "I'm not a bad guy. I'm a guy in a bad economy. The economy is more violent than I am.",
            "I wanted to be a carpenter. They asked for a deposit. I asked for a different life. We settled on a knife.",
            "The cops take my money on the corner and the church takes it on Sundays. I'm the only honest tax in town.",
            "They say crime pays. They never say how long the payments take.",
        ],
    ),
    "T_CHOIR": dict(
        seen=[
            "Kierkegaard said anxiety is the dizziness of freedom. I'm eleven and I feel it every time I look at the ceiling.",
            "I sing about heaven because earth has no vacancies. The landlord says it's a metaphor. The landlord also sits in the front pew.",
            "Father says I have the voice of an angel. The angels, from what I can tell, are not being paid either.",
            "My whole life is a rehearsal. The performance is always next week. Next week is a rumour.",
            "They told me not to talk to strangers. You're a very particular kind of stranger. I'd like to see what happens.",
            "I know all the hymns by heart. I know none of the reasons. That's what faith is, I think. A good memory.",
        ],
        beaten=[
            "Oh. So that's the part nobody practises.",
            "Tell the choir the last note was flat. I did it on purpose. It's the first thing I ever chose.",
            "I'm not sorry. I'm very, very tired of being sorry.",
            "Can you sing something? I've only ever heard the loud ones.",
            "Thank you for not being nicer. The nice ones are the ones who lie.",
        ],
        after=[
            "The priest says the voice breaks at fourteen. I think it's the only honest thing a body does.",
            "I'll sing at your funeral. It's the only job in the parish with a regular wage.",
            "Everyone in my row wants to be good. I'd settle for being able to leave.",
            "The altar boy next to me sold his candles for sweets. He's the only one who's actually learned how God works.",
        ],
    ),
}


def _merge():
    from .voices_tithe_b import MORE
    for cls, kinds in MORE.items():
        d = VOICES.setdefault(cls, {})
        for kind, lines in kinds.items():
            d.setdefault(kind, []).extend(lines)


_merge()
