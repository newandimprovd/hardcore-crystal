"""World remarks for Area 4, THE LOTUS COAST.  See world.py.  Hospitality never closes: staff and guests receive the killings and the wave as service events.
Mid = the killings, late = the wave.  Local words: the Season, the Long Weekend, the wings, checking out, the Forgotten, the Villa, the ferry."""

EVENTS = {
    "mid": [
        "Management regrets a guest checked out early in the Baths. The pool was drained and refilled with the same guest.",
        "The killer isn't on the guest list. The front desk says he's a walk in. We never turn away a walk in.",
        "The Grand Hotel posted a notice about the killer in the Edwardian font. Nobody could read it. It's on brand.",
        "A man at the Marina bet on the killer at four to one. The house lost. The casino was thrilled.",
        "The ferry docked before it left again. The killer wasn't on it. He isn't a ferry person.",
        "Room service was asked to deliver to the killer. The tray came back empty. Tip included.",
        "They say the killer is a guest on the third floor. Every floor has a third floor. We checked them all.",
        "Checking out is up ninety percent. All inclusive covers it. The small print is thrilled.",
        "A sunbather was found in a lounger with a smile and no pulse. The lifeguards call it the best kind of check out.",
        "The Villa on the hill sent down for extra ice. Nobody asks what for. The staff hum when they carry it.",
        "The Forgotten at the bar say the killer will be remembered. They say it bitterly. They've waited since 1931.",
        "The Long Weekend is two hours longer this week. Staff are told it's a promotion for the guests.",
        "A tourist asked when the killer leaves. We said the Season never ends. He said not him. We looked away.",
        "The Baths have a new rule: no killing in the water. The pool is for drowning only. It's in the brochure.",
        "A Marina croupier offers odds on who's next. He uses the guest register. We're told the register is public.",
        "A swimmer from before says he saw the killer at the Roman end drying his hair. He looked like any guest.",
    ],
    "late": [
        "The wave hit New Bark and the Coast sent flowers. They went by ferry. The ferry docked before it left.",
        "The tide rose three feet at the Baths. The Romans were delighted. The Marina is already charging admission.",
        "The sea has been told it isn't a guest. It's on no register. It's being treated as a walk in.",
        "All inclusive now includes the wave. We were told on a notice that got wet.",
        "The ferry hit a body from New Bark. It apologised. It still docked before it left.",
        "The Grand Hotel declared the wave an additional service. A fee of eleven guineas applies.",
        "The Long Weekend hasn't stopped. It's still Friday evening. The wave arrived on a Friday. Everything does.",
        "The Villa shut its shutters during the wave. The hill stayed dry. The cellar did not.",
        "A guest from the south asked for his room back. We said it's under water. He asked for a view. We said, again, water.",
        "The Forgotten at the bar say the wave is a good sign. For once somebody else is being forgotten.",
        "The Marina serves a wave themed cocktail. It's mostly salt. It's selling out.",
        "A Roman says the sea took his city once before. He says it was ruder then. He says it with fondness.",
        "Bodies wash up on the beach. We call them late arrivals. Management hopes they enjoy their stay.",
        "The lifeguards save everyone eventually. After the wave, eventually got longer.",
        "A tourist photographed the wave and posted it. It was from 1931. It was the same wave. The photograph is lovely.",
        "They closed the south beach for a morning. It reopened by noon. The Season never ends and neither does the beach.",
    ],
}

REACT = {
    "tourist": {
        "mid": [
            "I came for the sun. The killer is a bonus. I'll tell everyone back home. If I ever get home.",
            "It's all very authentic. The danger, I mean. Is it included in the package?",
            "My wife says we should leave. I said it's Friday. It's always Friday. She hasn't spoken since.",
            "I've seen better killers in Rome. But this is cheaper and the cocktails are free.",
        ],
        "late": [
            "We missed the wave by two hours. We're very proud. We took a photo of where it wasn't.",
            "The brochure didn't mention water. I'll write a review. Three stars. The sea was rude.",
            "I'm staying another decade. A wave makes the place more interesting.",
            "We're from after. We saw this on the news. It's strange being in the news before you're born.",
        ],
    },
    "sailor": {
        "mid": [
            "The sea's the one thing here without a killer. It only has the ferry.",
            "I know the ferry. It docks before it leaves. I've tried to catch it for twenty years. It's lovely.",
            "Whoever he is, I've sailed with worse. They had better teeth and worse manners.",
            "I'm not scared of him. I'm scared of the shore. The shore keeps me.",
        ],
        "late": [
            "The sea took a town. I felt it in the rigging like a bad tooth.",
            "I'd say the sea is sorry but I know the sea. It's never sorry. It's busy.",
            "The wave pushed my boat two miles inland. The boat likes it. It's seeing the countryside.",
            "I'll sail to New Bark tomorrow. There's no New Bark. I'll sail to where it was. Same thing, less cheese.",
        ],
    },
    "sunbather": {
        "mid": [
            "Don't talk about it. I'm tanning. Death is a shadow and shadows ruin the color.",
            "The sun's out. The sun is always out. The killer can't touch a good mood.",
            "I check out in July. Or August. We'll see. The Season doesn't tell me.",
            "You look pale. That's a joke. Everyone's pale. We've been waiting for a change in the weather.",
        ],
        "late": [
            "The wave cooled the sand. I put a towel down and it's still warm underneath. Everything is warm underneath.",
            "I tanned through the wave. I now match the sea. A nice complement.",
            "I like the sea in the morning. It's the only thing here that doesn't ask how I am.",
            "Stay with me. The sun's out. The wave was Tuesday. It's Friday now.",
        ],
    },
    "forgotten": {
        "mid": [
            "He'll be remembered. They always are. It's the rest of us who stay at the bar.",
            "I was at the bar when the killer came in. He ordered a soda. The barman remembered him. Ugh.",
            "Nobody remembers my century. I think that's why I'm still here. Or the reverse.",
            "I wish he'd forget me properly. I was hoping for the quick version.",
        ],
        "late": [
            "The wave came for the remembered ones. I'm safe. I'm thoroughly forgotten.",
            "Even the sea forgot me. It went round my chair. I took it as a compliment.",
            "I'm told the drowned will be remembered. They get plaques. I get the bar.",
            "At last others are in my situation. I feel very welcoming.",
        ],
    },
    "lifeguard": {
        "mid": [
            "I save everybody. Mostly for the logbook. The killer I log as a drowning. It's easier.",
            "Please swim between the flags. The killer prefers open water. Management prefers the flags.",
            "I've saved three hundred this Season. The Season is thirty years. The math is polite.",
            "I can't save everyone. I save the ones in the shallow end. It's a rule. The rule is old.",
        ],
        "late": [
            "I swam out into the wave. I came back. I have nothing else to say about it.",
            "The wave took the flags. I replaced them with towels. Nobody could tell.",
            "I rescued four people and a horse. The horse isn't on the register. I'm adding it.",
            "The sea isn't a patient. It's a pool. A very big one. Please do not run beside it.",
        ],
    },
    "waiter": {
        "mid": [
            "The killer ordered nothing. We took it as a threat. We took it as a tip. We're not sure.",
            "May I suggest the dinner special. It's the same as lunch but the killer hasn't been in yet.",
            "If you cannot finish your meal it can be boxed. If you cannot leave, the box is free.",
            "Tips are down. People keep checking out before dessert. I take it personally.",
        ],
        "late": [
            "The wave washed out the kitchen. We served it as a seafood special. It sold very well.",
            "I carried a tray through the water and nobody noticed. That's what service is.",
            "Management says the wave is a feature. I've been told to say it with feeling.",
            "I served a drowned man a drink. He didn't ask for it. It was house policy.",
        ],
    },
    "clinician": {
        "mid": [
            "Sunburn is down. Stab wounds are up. The pharmacy is moving into a different aisle.",
            "I prescribe rest. I also prescribe the killer's absence. The pharmacy has neither.",
            "All patients on the Coast have the same condition. The Season. It's not terminal. It's terminal enough.",
            "I'm paid in a currency from after. The currency is a joke. The joke is mine.",
        ],
        "late": [
            "I treated forty cases of water. Water in the lungs, water in the head, water in the notes.",
            "Hypothermia is rare here. The wave made it a hobby.",
            "The sea was cruel. I can't write cruel in a chart. I write unfavourable.",
            "My waiting room is wet. So are the patients. At least the magazines are from the right century.",
        ],
    },
    "swimmer": {
        "mid": [
            "I swim every lap as if it's my last. It's a fine way to keep fit.",
            "The killer doesn't swim. I checked. He avoids water. That's the one advantage I have.",
            "I only swim the shallow end now. The deep end has opinions.",
            "My coach says hold your breath. I've held it since the Season began. It's a lot.",
        ],
        "late": [
            "The wave pushed me down a lane. I counted it as a personal best.",
            "I found a coin on the bottom. It was from New Bark. I'm keeping it. It's wet.",
            "The pool tastes of sea. I went back in. I'm not proud. I'm hydrated.",
            "I won't swim the south side. I swim the north. The south has opinions and bodies.",
        ],
    },
    "hermit": {
        "mid": [
            "I left the resort to get away from the smiling. The killer smiles too. I should have gone further.",
            "Up here the Season doesn't reach. It's a weekend I never agreed to.",
            "Check out. Check in. I stopped. Now I just check.",
            "I came up the hill to be alone. Everyone on the hill came for the same reason. It's very crowded.",
        ],
        "late": [
            "I could see the wave from here. It looked like a long weekend ending.",
            "The resort is wet. The hill isn't. I've never felt so smug and so sad.",
            "The sea took the beach. I never liked the beach. Still.",
            "I don't swim. Never did. I feel vindicated and I feel sick.",
        ],
    },
    "plain": {
        "mid": [
            "Management says enjoy your stay. Management has said it for thirty years.",
            "I don't want to know. I'd like a drink first.",
            "Everyone's very relaxed. It's a dangerous kind of relaxed.",
            "If you hear screaming it's the water park. Probably.",
        ],
        "late": [
            "It's still Friday. I checked. It's still the Season.",
            "I'm told the wave is a wake up call. I'm already awake and a little damp.",
            "I'm not leaving. I came for a weekend. It's a long weekend. We're on the third decade.",
            "The sea was loud. I've decided to like it. Mostly I'm just wet.",
        ],
    },
}

SIGNS = {
    "mid": [
        "A laminated notice is taped beside it: GUESTS ARE KINDLY REMINDED THAT CHECKING OUT IS FINAL.",
        "A new line has been added to the brochure: The Management is not responsible for the killer.",
        "Beneath it, in lipstick: HE WAS HERE. Under that: HE'S ALWAYS HERE. Under that: THE BAR IS OPEN.",
        "A small card reads: PLEASE DO NOT FEED THE KILLER. Someone added: TOO LATE.",
        "A lifeguard tag hangs from it. It reads SAVED: 0. It is the tally of the week.",
        "A flyer: SEE THE VILLA. TOURS HAVE BEEN SUSPENDED. THE VILLA HAS NOT.",
    ],
    "late": [
        "A water mark ripples across the sign. The Management calls it a feature.",
        "Taped on: THE WAVE IS INCLUDED IN YOUR RATE. THE SEA IS NOT.",
        "Beneath it, a child's drawing of a wave with a smile. It is signed by the wave.",
        "A plaque is screwed under it: IN MEMORY OF THE SOUTH. WISH YOU WERE HERE.",
        "Salt has crusted the corners. Someone wrote ALL INCLUSIVE in it with a finger.",
        "A new line is stuck on: THE FERRY DOCKS BEFORE IT LEAVES. THE WAVE DID NEITHER.",
    ],
}

GROUPS = {
    "SPRITE_HC_TOURIST_M": "tourist", "SPRITE_HC_TOURIST_F": "tourist",
    "SPRITE_HC_SAILOR": "sailor",
    "SPRITE_HC_SUNBATHER": "sunbather", "SPRITE_HC_BEACH_BUM": "sunbather",
    "SPRITE_HC_FORGOTTEN": "forgotten",
    "SPRITE_HC_LIFEGUARD": "lifeguard",
    "SPRITE_HC_WAITER": "waiter", "SPRITE_HC_RESORT_BOSS": "waiter",
    "SPRITE_HC_CLINICIAN": "clinician",
    "SPRITE_HC_SWIMMER_F": "swimmer", "SPRITE_HC_SWIMMER_M": "swimmer",
}
