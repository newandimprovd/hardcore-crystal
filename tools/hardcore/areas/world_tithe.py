"""World remarks for Area 1, TITHE CITY.  See world.py.  The city has noticed the killings the way it notices weather: as one more thing that happens
in three centuries at once.  Mid = the killings are known (and the killer is a legend with the wrong description), late = the tidal wave news."""

EVENTS = {
    "mid": [
        "They say the killer is seven feet tall and from after. I say he's a kid with a bag. Nobody wants my version.",
        "Another body turned up in the Overlap. Half of it was from 1911. The coroner is billing two centuries.",
        "The glass at the bus stop says a killer is loose. It says it hourly in Latin. It never says where.",
        "Lowtown says the killer was seen at noon. Midtown says noon too, three hours later. He's a busy man.",
        "The Parish bells rang for the dead twice this week. Nobody died here. They're ringing in advance.",
        "A man from after told me who is next. He read it off his phone and got the spelling wrong. Comforting.",
        "The Overlap swallowed a tram queue yesterday. We're calling it the killer to keep the paperwork simple.",
        "Precinct Nine posted a reward. Lowtown pays cash, Midtown pays glass, the Parish pays blessings.",
        "They arrested a man for the killings under 1974 rules and freed him under 2031 rules. He walked out a hero and a corpse.",
        "The Cathars in the basement say the killer does God's work. The Lutherans on the roof say it's their job.",
        "My cousin from before swears the killer wears a hat. Killers all wore hats where he's from.",
        "Funerals are up. The undertaker ran out of Tuesdays and buries on Thursdays now. Thursday is booked till the Turn.",
        "The cash machine at the bank started confessing. It says it knows who's next. The manager had it blessed.",
        "They sell Killer Tours now. Same route as the funerals. The guide is from after and cries on cue.",
        "The Old Build lift stuck between floors with six people in it. The killer or the lift. We'll know at the Turn.",
        "Someone leaves trainer badges on gravestones. Midtown calls it tribute, Lowtown littering, the Parish tithe.",
    ],
    "late": [
        "A wave took a town called New Bark. The news came in three zones. In the Parish version the sea apologised.",
        "They say the water came as one wave and left in a different century. Insurance is sending an adjuster from after.",
        "The glass on Church Street prays for the drowned. It does the Latin and the weather. Both are grim.",
        "My sister was from New Bark. She's in the Overlap now, damp and mildly offended. She says the water was rude.",
        "There's tide in the Lowtown gutters this week. Nobody knows whose. We put up a Lost sign for the sea.",
        "The mayor declared three days of mourning. Lowtown took three, Midtown one, the Parish is on day nine and thriving.",
        "Fish turn up on the old tram line. They're from 1911. They look surprised, which suits them.",
        "Some say the killer caused the wave. Some say the wave caused the killer. We take bets both ways.",
        "The Cathars say the Flood was the first draft. The Lutherans say the second. The boiler is on fire.",
        "Boats cost more than houses in the south now. A house costs more than a sandbag. By 1911 rates it's a bargain.",
        "The relief fund raised eleven thousand and a horse. The horse is doing most of the work.",
        "There's an election for who gets to be sorry about it. Nobody wants to win. Turnout is excellent.",
        "A glass screen on Church Street keeps showing the sea. It isn't broadcasting. I think it misses it.",
        "I used to fear the Turn. Now I think the wave was a smaller Turn that went wrong in a wetter direction.",
        "A man from after says the wave is in the schedules. He says there are two more. He says it like a train time.",
        "The Parish lit candles for New Bark. Tuesday candles. They burn out before anyone arrives.",
    ],
}

REACT = {
    "beggar": {
        "mid": [
            "The killer's good for trade. Fewer people, but the ones left are scared and tip.",
            "If he comes for me, tell him I owe him nothing. Then tell him I'd take anything.",
            "Nobody looks scared of me anymore. First time in years I feel overlooked.",
            "I sleep in the Overlap now. The old century is quieter and its dead are polite.",
        ],
        "late": [
            "The wave took my cardboard. The sea has no right. It's the only landlord I had.",
            "Tragedy is good for cups. I filled mine by noon and by one the Turn took it.",
            "Spare something for the drowned. Mostly for me. The drowned are fine.",
            "When the sea gets this far I'll sell it a ticket. First customer in years who can't walk off.",
        ],
    },
    "choir": {
        "mid": [
            "We sing at funerals now. Four a day. Our F sharp has gone flat from tiredness.",
            "The Parish pays us per mourner. Whoever's doing this keeps us in biscuits.",
            "A tenor from before says the killer's choir has better acoustics. In the alley.",
            "We rehearsed the Dies Irae so often it started rehearsing us.",
        ],
        "late": [
            "We sang for the drowned. The wave was sixty meters. Our top note was ashamed.",
            "Mass for New Bark had no coffins. The altar boys carried towels.",
            "The Parish gave us a hymn about the sea. It's mostly sighing. Easy to learn.",
            "The wave took a boy soprano. We wrote the part for a goat. Nobody can tell.",
        ],
    },
    "suit": {
        "mid": [
            "The killer's bad for the quarter. The funeral sector is up though. I'm rebalancing.",
            "I hedged on him in 1974 prices. I'm very nearly rich in a decade that's gone.",
            "Murder is just attrition with a human face. My firm calls it a restructure.",
            "I told my wife I'd be home before the killer. She asked if that was a promise or a threat.",
        ],
        "late": [
            "I'm long on boats and short on New Bark. In an hour I'll be short on boats. Zones, you understand.",
            "The wave put a dent in the southern portfolio. The dent is mostly water. Wet assets are assets.",
            "Please tell the sea my firm accepts all damages as a tax loss.",
            "Disasters are the only honest market. They never pretend the dead are optional.",
        ],
    },
    "clergy": {
        "mid": [
            "Confession is double booked. Half the penitents are the killer's, half are his victims. Same booth, poor draught.",
            "I pray for the killer in the morning and the victims in the afternoon. Evenings are for paperwork.",
            "God sees all. He's just late filing.",
            "The Parish sold indulgences for the next one. The queue goes round the Old Build twice.",
        ],
        "late": [
            "The Flood was a clerical error. I'd know. Mine was the signature.",
            "I blessed the sea. The sea thanked me in Latin and kept coming.",
            "We lit three hundred candles for New Bark. That's one more than we have sinners.",
            "The wave was not punishment. Punishment has paperwork. This was weather with ambition.",
        ],
    },
    "cop": {
        "mid": [
            "No leads. Which is progress. In 1974 I'd have had a confession by lunch and the wrong man by dinner.",
            "I have the description. Tall, from after, invisible. We're checking the invisible ones first.",
            "Quota's up. The brass want arrests. I'm arresting anyone with a motive. That's everyone.",
            "Don't leave town. Not that you could. The Overlap just sold the exit.",
        ],
        "late": [
            "The wave took the evidence room in the south. And the cell. We call that a clean slate.",
            "Water jurisdiction is a grey area. Eleven hours to decide whose it is. Meanwhile no arrests. Clean sheet.",
            "We're investigating the sea. Last seen leaving. Armed and moist.",
            "The killer is still at large. The sea is slightly larger. I'm told to chase the one with fewer witnesses.",
        ],
    },
    "street": {
        "mid": [
            "I could do better. No offence to the guy. He's good. A little tidy for my taste.",
            "If I were him I'd work the rich side. The poor ones keep dying for free.",
            "Whoever he is, he's got range. I got mugged by a fella from 2060. His knife was a phone.",
            "I'd join him. Heard he's hiring. Heard he pays in Tuesdays.",
        ],
        "late": [
            "The wave washed my corner clean. I felt sad. Then I found wallets in the gutter and felt different.",
            "Looting is legal at high tide. Old Parish law. Don't look at me. I read it.",
            "I lost my crew in the wave. Two were from after. They'd have drowned later anyway.",
            "Kid, enjoy the sea air. It's the last free thing in Tithe.",
        ],
    },
    "hermit": {
        "mid": [
            "I don't go into the city anymore. The killer can have my share of the Overlap.",
            "Out here the dead are quiet. In the city they're from three zones and all talking.",
            "Nobody visits me. I'm told that's the point of being found out here.",
            "Let him come. I've waited years for company that doesn't ask for change.",
        ],
        "late": [
            "The wave didn't reach me. I'm on a hill and I'm still hurt.",
            "I always said the sea would sort us out. I take no joy. Some joy.",
            "The city is wetter and I'm no happier. At least the weather has an excuse.",
            "I'm stopping up the well. Salt gets in everything. It's the world's lawyer.",
        ],
    },
    "plain": {
        "mid": [
            "Whoever he is, I hope he's tidy. The Overlap dislikes a mess.",
            "I lock my door in all three centuries now.",
            "It's none of my business. That's how we've survived.",
            "Funny how a city of ghosts is still frightened of dying.",
        ],
        "late": [
            "We'll rebuild. Or we'll be rebuilt. It never asks.",
            "The sea belongs to nobody. Not even the Parish can tithe it.",
            "Terrible business. I took the day off. Two, in Parish time.",
            "I hope they got out. Though I hope they didn't, if they were from after.",
        ],
    },
}

SIGNS = {
    "mid": [
        "Someone pinned a note under it. Seen him. 7 ft. From after. Reward in 3 currencies.",
        "A fresh stamp says VICTIM COUNT UPDATED. The number is handwritten and keeps changing.",
        "Scrawled underneath: HE'S IN THE OVERLAP. Under that: NO HE'S NOT. Under that: a drawing of a horse.",
        "A Parish leaflet is stuck over it. Pray For The Next One. Hours vary.",
        "A pencil note below says: Please do not leave bodies here. This is a public sign. The Management.",
        "Posted below in red: CURFEW 9 PM. Which zone's 9 PM is a matter for the courts.",
    ],
    "late": [
        "The lower half has run in the wet. The upper half apologises for any inconvenience.",
        "A poster is pinned under it. Lost, one sea. Last seen near New Bark. Do not approach.",
        "Someone drew a tiny wave at the bottom. Beside it, in another hand: Too late.",
        "A relief fund notice is pasted across it. Donate in cash, glass or horse.",
        "Below, in marker: THE WAVE WAS ONLY THE FIRST. Under that: a man from after says so.",
        "A candle burns on the ledge below it. Lit Tuesday. It is still Tuesday here.",
    ],
}

GROUPS = {
    "SPRITE_HC_BEGGAR": "beggar", "SPRITE_HC_CHOIR": "choir",
    "SPRITE_HC_SUIT": "suit", "SPRITE_HC_SUIT_F": "suit",
    "SPRITE_HC_PRIEST": "clergy", "SPRITE_HC_NUN": "clergy",
    "SPRITE_HC_COP": "cop",
    "SPRITE_HC_HOODIE": "street", "SPRITE_HC_THUG": "street", "SPRITE_HC_PUNK": "street",
}
