"""World remarks for Area 2, THE COMMUNE (Grove).  See world.py.  The Commune has no police, no clocks and no walls: news arrives by talking stone and by tithe folk
on the road, and every disaster is received as one more guest at the fire.  Mid = the killings are talked about, late = the wave."""

EVENTS = {
    "mid": [
        "The talking stones say a killer walks the Wheel. The stones also say the Wheel is a circle, so he'll meet himself.",
        "Tithe folk came through Spring Valley frightened. They say a boy kills for sport. We gave them soup and a second opinion.",
        "A man was found in Winter Valley holding his own boots. Winter keeps people well preserved. That's the worst part.",
        "At first fire we argued whether he's from before or after. Both sides agreed he's from nowhere and on his way here.",
        "The sitters locked their doors. The Commune has no doors, so they're locking the idea of one.",
        "The Long Dusk grew shorter this week. Nobody has seen that before. We blame the killer. We blame everything on somebody.",
        "A woman from late fire says the killer collects badges like acorns. The squirrels resent the competition.",
        "Summer Valley held a vote on whether to be afraid. It passed by one stone. The stone abstained.",
        "They say he never rests. Wrong. Nobody here rests either. We just call it the Wheel.",
        "A child asked if the killer eats what he kills. We said no. The child looked disappointed. Children are efficient.",
        "My uncle walked the Wheel three times to avoid him. On the fourth lap the Wheel kept going and my uncle didn't.",
        "Autumn Valley burns leaves for the dead. It's always Autumn there, so the dead are many and the leaves are free.",
        "Someone carved the killer's face on a tree. It looks like everyone. That's the likeness that frightens us.",
        "A trader sells charms against him. They're rocks from before. They work every time he doesn't come.",
        "The elders met at the long fire and decided to wait. The Commune solves everything by waiting. Not all of it stays solved.",
        "Spring Valley's flowers wilted in a ring along the road he took. Or it's blight. We prefer the story with a villain.",
    ],
    "late": [
        "A wave took a town in the south. The Commune felt it through the soles of our feet. Mostly the old people.",
        "The river ran backwards for an hour. Winter Valley froze it that way. It's art now.",
        "The talking stones were very sorry about the wave. They said so in seven languages. None was the sea's.",
        "Salt turned up in the Summer Valley wells. The sitters panic. The Commune says seasoning is free.",
        "We took in tithe folk from the flood. They keep asking where the walls are. We keep pointing at the horizon.",
        "A fisher from before says the sea has finally finished what the ice began. He says it the way you say grace.",
        "The wave came to the foot of the first valley and stopped. Some say respect. Some say it was the stones.",
        "The Long Dusk lasted longer after the wave. Some say it was grieving. I say it was dusk being itself.",
        "Sea fish are in the Spring Valley streams. They look at the trees like they've been lied to.",
        "A man from after says the wave was scheduled. He says two more are coming and they're printed on his arm.",
        "We lit the late fire for the drowned. The first fire joined, in silence. It never joins for anyone.",
        "The sitters say it proves the wisdom of staying put. The drowned were sitters. We left that unsaid.",
        "A child brought a conch to the fire and asked if the sea is dead. We said not yet. The conch hummed.",
        "The Wheel is longer now. A new path goes round the damp part. Nobody wanted it. It's already crowded.",
        "A shaman says the water is not the wave. The wave is a mood and the water was where it chose to land.",
        "Some say the killer and the wave are the same. Both arrive politely and leave a lot of rearranging.",
    ],
}

REACT = {
    "hippie": {
        "mid": [
            "Violence is a spectrum. He's just at the loud end.",
            "I sent him good vibes. They bounced. I sent them again with soup.",
            "Everyone's the killer in some timeline. Make peace with that and it's quieter.",
            "I offered him a flower in a vision. He took the stem and left the flower. Symbolic, I think.",
        ],
        "late": [
            "The sea took the cities. About time something did.",
            "I was at peace until the salt arrived. Now I'm at peace with salt. A lateral move.",
            "Don't mourn the drowned. Their ledger is the sea's now. That's called progress, kind of.",
            "Wave, killer, Long Dusk. It's all one breath. I'm just trying to exhale at the right time.",
        ],
    },
    "bather": {
        "mid": [
            "I bathe with my back to the water now. If he comes, I'd rather he finds me from behind.",
            "The hot spring doesn't stop for killers. It never stops for anything. That's why I trust it.",
            "In a pool we're all equal and all naked. The one place he can't tell who's strong.",
            "Wash hard. Whoever's next will want to look their best.",
        ],
        "late": [
            "The spring turned salty. I went in anyway. It tastes like grief and soup.",
            "Bathing used to be about getting clean. Now it's about floating a little longer than you should.",
            "The wave never reached us but my bathwater came out sorry. I kept it warm anyway.",
            "I tell myself the drowned would want me clean. I can't prove it. It's a good reason to wash.",
        ],
    },
    "elder": {
        "mid": [
            "I've seen three killers in two centuries. They all started politely. Watch the polite ones.",
            "In my day the killer was the weather. Now he has a name and a following. Progress.",
            "The old fire taught me all things pass, killers especially. The trouble is they pass through you.",
            "I'd tell him to stop but it's the Long Dusk and moving is hard. Someone else will have to.",
        ],
        "late": [
            "I've lived through the ice, the plague and the dusk. The wave is one more guest. Pour it tea.",
            "The sea is older than I am. It might outlive the grievance.",
            "I told my granddaughter the wave is the world clearing its throat. She asked what it will say.",
            "In my day you buried your drowned in the ground. Now the ground is under the water. The jokes write themselves.",
        ],
    },
    "forager": {
        "mid": [
            "Mushrooms grow where the dead lie. I'm having a great year and I don't feel good about it.",
            "I carry a stick now. For the dog. For the killer. Mostly for the dog.",
            "He walks the Wheel like I do. I'd tell him which valley has the best berries, but then he'd be happy.",
            "I stopped picking near the trail. Whatever he leaves, the badgers get first. They're ruthless.",
        ],
        "late": [
            "Sea lettuce washed into Spring Valley. It's edible. I'm making a stew out of tragedy.",
            "The wave brought driftwood. Good for fires. Fire is still the oldest way to say sorry.",
            "The tide pools it left are full. I'm having a great year again and I still don't feel good.",
            "I'll walk the damp part of the Wheel tomorrow. Fresh ground never has the same sorrows twice.",
        ],
    },
    "kid": {
        "mid": [
            "I want to be the killer when I grow up. Mum says stay in school. The school is a tree.",
            "Is he scary? I think he's busy. Mum's busy and she's scary too.",
            "I have a stick. It's a sword now. I'll defend the Wheel. I'll defend my left side.",
            "We play Killer now. Whoever's It has to act tired. That's the hard part.",
        ],
        "late": [
            "We played Wave. I was the wave. I got to run over everybody. Nobody cried. I felt great.",
            "Where did the sea go? Mum says it went home. I want to go home too.",
            "I found a shell. It says things. They're mostly sad. I put it in my pocket.",
            "My cat is from before and it hated the wave. I told it the wave hated cats too.",
        ],
    },
    "fisher": {
        "mid": [
            "Fish don't care about killers. That's why I fish. The one honest relationship.",
            "A man from after says the killer is a lad with a pack. I said so is everyone. He said this one sleeps in it.",
            "The river's quiet since the killer. Fewer folk. The fish are thinning less and I feel bad about it.",
            "I've been casting three days. Nothing bites. Even the fish are keeping their distance.",
        ],
        "late": [
            "Sea fish in the river. Big ones. I caught a flounder that cried. I let it go. It came back.",
            "The wave brought me a boat. The boat brought me a body. I returned the body.",
            "I'm told the wave is the sea's way of fishing for us. I wish it'd use better bait.",
            "My lucky spot is under water and my hat is in a tree. Both acts of nature.",
        ],
    },
    "shaman": {
        "mid": [
            "The spirits keep giving me one name. I'm told it's the wrong name. The spirits are persistent.",
            "I read the bones. They said Be Careful. They say that every day. This week they meant it.",
            "The killer is a hole in the world. Holes get filled. I'm just not sure with what.",
            "I asked the dead what they thought. They said Quiet. Whoever's doing it is good at that.",
        ],
        "late": [
            "The wave was the world's breath after a long hold. Now it exhales. That's the damp.",
            "I read the sea in a bowl. It showed me a bowl. I put another bowl on top. It showed me me.",
            "The spirits are crowded. They've asked for the drowned to be moved to a larger dream.",
            "I burned sage for New Bark. It smelled of toast. The spirits are very casual about grief.",
        ],
    },
    "birder": {
        "mid": [
            "The birds know. They've gone quiet along the Wheel. Even the crows keep their distance.",
            "I logged a rare warbler the same hour as a body. The ornithological society is torn.",
            "The killer doesn't scare the birds. They've seen worse. They're mostly dinosaurs.",
            "He's a rare species. Hard to spot, never lingers, leaves bad droppings. I'm taking notes.",
        ],
        "late": [
            "Gulls on the Wheel. Hundreds. They cry like they know something. Gulls always do.",
            "The wave brought three species I've never logged. I'm not sure I'm happy. I'm taking notes.",
            "A tern landed on my shoulder and wept. Terns don't weep. This one hadn't read that.",
            "The flyway moved. Birds reroute over the damp now. Their route is the new Wheel.",
        ],
    },
    "hermit": {
        "mid": [
            "I left the Wheel to avoid the news. The news came by crow.",
            "Killers come and go like seasons. I'm still wearing last year's.",
            "I don't leave this glade. The glade keeps its own counsel and mine.",
            "If he comes by, tell him the kettle's on. It's always on. Nobody comes.",
        ],
        "late": [
            "I heard the wave. It sounded like a very large woman sitting down.",
            "The glade is damp. It didn't use to be. I take it personally.",
            "I'll tell you what I told the sea. I'm busy.",
            "The Wheel is longer now. I don't walk it. I wave at it from here.",
        ],
    },
    "plain": {
        "mid": [
            "I don't lock the Commune. I lock my heart. Different thing.",
            "Something's coming down the Wheel. I'd like to hear it from a stone.",
            "There's soup at the long fire. People who are afraid should eat.",
            "Whoever he is, he's welcome at the fire. We'd just like to know where to sit.",
        ],
        "late": [
            "The Commune makes room. It always does. Sometimes by shoving.",
            "A wave. A dusk. A killer. A Tuesday. We say all things pass. We say it quickly.",
            "Come to the fire later. Everyone talks at once. It's the only way anything gets said.",
            "The sea came and went. I can't say it was kind. It left the ground softer.",
        ],
    },
}

SIGNS = {
    "mid": [
        "Someone carved a small face beside it. The eyes are scratched out. The sign looks ashamed.",
        "A strip of red cloth is tied to it. The Commune ties red when someone doesn't come home.",
        "Below, in charcoal: Do not walk the Wheel alone. Under that: You will anyway.",
        "A stone on the ledge below it murmurs that someone is coming. It doesn't say who.",
        "Fresh chalk: The Long Dusk shortens. Under that: Don't be so sure.",
        "A bundle of dry flowers hangs from the post. The tag says: For the one we couldn't stop.",
    ],
    "late": [
        "Seawater has stained the lower half. The upper half is promising to dry.",
        "A shell is nailed beside it. If you hold it to your ear it says nothing helpful.",
        "A new arrow is painted beneath it. It points uphill. It's unsigned, like most prophecy.",
        "Salt crusts the post. Someone licked it. The salt was unimpressed.",
        "A row of small stones lines the base. One for each drowned. The new ones are talking.",
        "Chalked below: THE WHEEL HAS A NEW LEG. It's the damp one. Walk lightly.",
    ],
}

GROUPS = {
    "SPRITE_HC_HIPPIE_M": "hippie", "SPRITE_HC_HIPPIE_F": "hippie",
    "SPRITE_HC_BATHER_M": "bather", "SPRITE_HC_BATHER_F": "bather",
    "SPRITE_HC_ELDER_M": "elder", "SPRITE_HC_ELDER_F": "elder",
    "SPRITE_HC_FORAGER": "forager", "SPRITE_HC_HIKER": "forager",
    "SPRITE_HC_KID_M": "kid", "SPRITE_HC_KID_F": "kid",
    "SPRITE_HC_FISHER": "fisher", "SPRITE_HC_SHAMAN": "shaman", "SPRITE_HC_BIRDER": "birder",
}
