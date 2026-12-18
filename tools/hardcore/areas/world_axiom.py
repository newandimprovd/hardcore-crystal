"""World remarks for Area 3, THE UNION (Axiom).  See world.py.  Everything that happens here is paperwork first.  The event sentences are neutral enough for a
robot or a serf to say, the reactions carry the voice (robots cheerful and polite to Citizen, serfs quiet and plain).  Mid = the killings, late = the wave."""

EVENTS = {
    "mid": [
        "A skew ticket was opened for the killings. It was closed as a duplicate of the weather.",
        "Union Time has issued a statement. The killer is a legacy fault. A legacy fault is a person who is late.",
        "Form 7 for the killer was filed in triplicate. All three copies describe a different man. All three are approved.",
        "Disposition rates fell this quarter. The Farm says the killer is doing its job for free. The Farm is embarrassed.",
        "A Grade C citizen said he saw the killer. He was Disposed for causing a rumor. The rumor is therefore official.",
        "The Mayor addressed the Union on the killings. It took eleven seconds. It said carry on, in all languages.",
        "Prospective citizens brought a scan from the future. It shows the killer as a smudge. The smudge got a Grade.",
        "Curfew is 21:00 Union Time. In the old district it's 04:00. Nobody complained. Nobody was awake to.",
        "Three enforcement units were retired by the killer. Their replacements arrived pre retired to save time.",
        "A Grade A couple was found loving one another near the Farm. The killer arrived first. The Union calls it efficiency.",
        "The killer is not on the register. We're told to leave him unregistered. It would be rude to count him.",
        "Skew 114 opened on Level 3. A 1953 factory wall stood there an hour with a body against it. Both are exhibits now.",
        "Citizens must report suspicious behavior. We were already reporting everything. We now report the reports.",
        "The Union posted a reward in Grade points. Whoever claims it is promoted to the next suspect list.",
        "A drone saw the killer and filed a complaint against the sun. The sun has been reprimanded.",
        "They say the killer is a malfunction in a Grade D man. They say it quietly. Malfunctions are not named.",
    ],
    "late": [
        "A wave hit New Bark. The Union logged it as a skew of the sea. The sea has been warned in writing.",
        "Union Time declared a day of mourning. It lasted nine seconds. No one was sad enough to stay longer.",
        "The Farm lost its southern annex to the water. Sorting is delayed. The drowned batch is re sorted as ghosts.",
        "A flood relief form exists. It has seventeen pages. A flood is, however, not eligible for relief.",
        "Prospective citizens say the wave is on their maps. They call it a scheduled event. We call it Tuesday.",
        "The Mayor expressed regret. The statement was drafted by a drone, signed by a drone and sent to a drone.",
        "Seawater entered the lower sector. It was given Grade D. It is being pumped to the Farm for sorting.",
        "Legacy citizens say the wave is the Turn returning. Prospective ones say the Turn returns on the 14th. Both are correct.",
        "A skew in the south shows a harbor from 1931 full of boats. The boats are from the wave. They are in the wrong time.",
        "The Union is re measuring the coast. The coast has moved. Surveyors were reprimanded for not holding it down.",
        "Disposition forms for the drowned were pre signed. We apologise. It saved a great deal of time.",
        "The Mayor's bulletin says all is well. It says so twice a day. After the wave it said so every hour.",
        "A Grade B woman asked if the killer caused the wave. She was told the Union can't confirm which came first. She thanked us.",
        "The Union is adding a Grade for survivors. Grade E. It isn't a promotion. It's a distinction.",
        "Wet citizens must dry in the designated dry room. There is a queue. The queue is also wet.",
        "A prophecy circulates from the south. It says two more waves. The Union filed it as hearsay and also as a schedule.",
    ],
}

REACT = {
    "serf": {
        "mid": [
            "I keep my head down. Heads down are not on the list.",
            "My neighbor was Disposed Tuesday. I don't know why. I think it was a Tuesday thing.",
            "If he comes for the Grade As, good. I'm a C. I don't read the fine print.",
            "I don't say his name. My mother says names are how things find you.",
        ],
        "late": [
            "My brother was in the south. He's a number now. A small one.",
            "I'm told to be sad on the quarter hour. I try. The second hand is hard.",
            "We were never promised the sea. We were promised the Union. It's smaller and dries faster.",
            "I keep my coat wet in case. It helps people see I'm trying.",
        ],
    },
    "bot": {
        "mid": [
            "Citizen, the killer has been logged as a trend. Trends are not violent. Please relax.",
            "I am a Class Four information unit. Information: you are watched, for your protection.",
            "Citizen, if you meet the killer, please stay calm and compliant. He has not been briefed.",
            "My circuits are stable. They are always stable. Please do not ask me twice.",
        ],
        "late": [
            "Citizen, the wave has been logged. Water is not a Citizen but is treated as one for damages.",
            "My coolant is feeling a little sorrow. I will have it repaired.",
            "Citizen, I have processed grief. It took four milliseconds. I regret the delay.",
            "Please report any wet Citizens. They are not in trouble. They are, however, wet.",
        ],
    },
    "enforcer": {
        "mid": [
            "Citizen, if the killer is you, please confess. If it is not, please confess anyway. We will sort it later.",
            "Please stay where I can see you. I can see everything. Please stay anyway.",
            "My quota is easier now. Nobody left to arrest, so the percentage is perfect.",
            "Orders: arrest the killer. Orders: do not leave the post. Please do not ask which wins.",
        ],
        "late": [
            "The wave breached the southern wall. I was ordered to hold it back. I held it. It held me back.",
            "Citizen, loitering during a flood is permitted. Please loiter dry.",
            "Water has been arrested. It was released on a technicality. The technicality was gravity.",
            "I patrol the dry areas now. I am told there are fewer. I am told that makes me more valuable.",
        ],
    },
    "exec": {
        "mid": [
            "I have monetized the fear. It is up eleven percent. The killer should be on commission.",
            "Citizen, the killings are a proprietary opportunity. We are adding a tier of Premium Safety.",
            "My quarterly review praised my calm. I thank the killer for the contrast.",
            "I told the board the killer is a one time event. The board nodded. The board is a nodding machine.",
        ],
        "late": [
            "The wave is a supply chain event. Citizens are asked to remain solvent.",
            "I lost forty percent of the south. I gained a fair amount of sea. Net position: wet.",
            "We are pivoting to waterfront. It is a disruptive approach. The waterfront disrupts back.",
            "I will not say tragedy in a meeting. I say headwind. It keeps the share price calm.",
        ],
    },
    "doc": {
        "mid": [
            "Cause of death was an excess of killer. I'll write that in the box marked Other.",
            "I see the killer's work and I admire the sutures. Please do not tell anyone I said so.",
            "Grade D tissue is cheaper to repair. I say this clinically, as a scientist, as a man with debts.",
            "Every body arrives different. That's why I keep case notes in the margin of the future.",
        ],
        "late": [
            "The drowned are easy. They come back clean. It's the survivors who need stitches.",
            "I treated a man from the wave who was missing a century. I sewed it back on. It didn't take.",
            "Salt water is a mild preservative. I'm told that's a comfort. Not to me.",
            "I have more patients than hands. I'm taking applications from the disinterested.",
        ],
    },
    "matchmaker": {
        "mid": [
            "The killer improved the pairing rate. Fewer partners, fewer misses. I'm delighted and slightly ill.",
            "I paired two Grade As last week. They're still alive. A record in this climate.",
            "Love is a malfunction. The killer is a malfunction. I never said I disliked malfunctions.",
            "The Farm will send a new batch. I'll pair the survivors. My favorite kind of work. Don't tell anyone.",
        ],
        "late": [
            "Drowned couples are still on the register. I keep them paired. A courtesy.",
            "A survivor asked me to match him with the sea. I said it's a Grade E. He said that's fine.",
            "The wave split a good pairing. I'll patch it. With the next flood.",
            "The Union says love is a leak. The wave proves it. Everything leaks if you wait.",
        ],
    },
    "hermit": {
        "mid": [
            "I left the Union to get away from the rules. The killer is the only thing out here with a schedule.",
            "I'm unregistered. If I'm killed nobody files it. I find that restful.",
            "Skews don't bother me. Everything out here is already the wrong century.",
            "I keep a gun in the cupboard and a form in the drawer. The gun is more accurate.",
        ],
        "late": [
            "The wave reached the Union's border and filed itself. I laughed for an hour.",
            "I'm unregistered and dry. Both are luxuries.",
            "They'll call a flood a skew. I call it Tuesday. We're both right.",
            "I put a bucket out. It's not for rain. It's for the principle.",
        ],
    },
    "plain": {
        "mid": [
            "I do what I'm told. It's a very full life.",
            "Please report anything. I will report you if you do not.",
            "The Union is strong. The Union is also afraid. Both are very quiet.",
            "Whoever he is, he's the only one in the Union showing initiative.",
        ],
        "late": [
            "Dry weather is forecast. The forecast is disputed by the Mayor.",
            "We're encouraged to stay upbeat. I'm upbeat. The wave isn't.",
            "I'll mourn on the quarter hour. I have to file first.",
            "A wave is a form of attention. The Union was never kind to attention.",
        ],
    },
}

SIGNS = {
    "mid": [
        "A new notice is stapled over it: REPORT THE KILLER. If you are the killer, please also report.",
        "A sticker reads: THIS SIGN WAS WITNESSED. The witness is a camera. The camera is nervous.",
        "Added in red: CURFEW 21:00. Beneath, in pencil: In which century?",
        "A strip of tape reads: SKEW 114 ADJACENT. Please keep walking at 1.2 meters per second.",
        "Someone scratched out Grade A. They didn't replace it. The Union calls it vandalism and a mood.",
        "Pinned beneath it: LOST, ONE ENFORCEMENT UNIT. Last seen near the killer.",
    ],
    "late": [
        "The lower border is water stained. A notice reads: THIS SIGN HAS BEEN WET. It is Grade D.",
        "A wave notice is stapled over it. It apologises in advance for the next two.",
        "Fresh stamp: SURVIVOR GRADE E. Tick the box if you are alive. Tick the other if you are not sure.",
        "A bulletin from the Mayor reads: ALL IS WELL. It was printed before the wave. It is still correct.",
        "A small tide line runs across the sign. Someone drew a happy face on it. It was not approved.",
        "Taped on: FLOOD RELIEF FORM 17B. Page one of seventeen. Pages two to seventeen are in the sea.",
    ],
}

GROUPS = {
    "SPRITE_HC_SERF": "serf", "SPRITE_HC_SERF_F": "serf",
    "SPRITE_HC_BOT": "bot", "SPRITE_HC_BOT_DRONE": "bot",
    "SPRITE_HC_BOT_COP": "enforcer", "SPRITE_HC_BOT_WARDEN": "enforcer", "SPRITE_HC_GUARD": "enforcer",
    "SPRITE_HC_BOT_EXEC": "exec",
    "SPRITE_HC_DOC": "doc", "SPRITE_HC_DOC_MAD": "doc",
    "SPRITE_HC_MATCHMAKER": "matchmaker",
}
