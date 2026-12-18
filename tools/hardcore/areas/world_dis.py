"""World remarks for Area 5, DIS.  See world.py.  Dis is only reached through the crater, so only the late tier ever shows (LATE_ONLY).  The damned and the staff
meet the player's work as an intake problem: the Queue has a new section and it grows.  Local words: the Stillness, the Queue, the Registry, the Ice, the Sleeper."""

LATE_ONLY = True

EVENTS = {
    "late": [
        "The Queue grew by four hundred this season. The Registry opened a new section. Intake calls them the Recent.",
        "The Recent arrive confused. They ask what they did. Intake says it isn't about what you did. It's about what he did.",
        "Somebody sends us souls faster than the Registry can file. The Magistrates asked him to slow down. He didn't reply.",
        "A wave came to the Lake from above. It was warm. We were scandalised. The Ice does not accept warmth.",
        "The Roman section complains about the newcomers. Too many from 2040. They're the loud ones.",
        "A crater opened in the world above. The Sleeper stirred. Staff say it was a dream. Staff say that about everything.",
        "The Sleeper has a visitor coming. We were told by memo. The memo is dated the day of the betrayal.",
        "The Florentine section petitioned against the Recent. It was signed in 1302 and stamped in 2040. It was accepted.",
        "The fire eaters raised their rates. A killer is good for business. Even in Dis a killer is good for business.",
        "The Recent say the one who sent them is a boy. We laughed. Then we checked the Registry. He is thorough.",
        "The Magistrates assigned a clerk to follow his case. The clerk hasn't returned. The clerk is now a case.",
        "Someone from the crater asked for the manager. We pointed at the Lake. He thanked us and went to look.",
        "Demons were promoted to cover the Recent. Promotion in Dis means a larger desk and a smaller window.",
        "The Ice is thin in the east. The damned there are afraid. Fear in Dis counts as a form of warmth.",
        "The Stillness has not changed. It's still three in the afternoon. It's a very busy three in the afternoon.",
        "The Registry's ledger ran out of ink. The Magistrates blamed the killings. The ink blamed the Magistrates.",
        "A queue jumper from 2090 tried to skip ahead. He was given a century of waiting. It took four seconds.",
        "A rumor says the Sleeper is next on the list. The rumor was filed as a rumor. The filing was filed as a threat.",
        "The Recent bring news from above. Everyone is dead or about to be. The Queue found it very restful.",
        "Intake was told to be friendly with arrivals. We smile. It frightens them. It frightens us too.",
    ],
}

REACT = {
    "witch": {"late": [
        "I brewed something for the Recent. It's mostly hot water and regret. They love it.",
        "The Ice isn't the worst. The worst is the paperwork. I'd freeze for a clerk.",
        "Somebody has to tell the damned they're doing fine. I do it for a fee.",
        "I read the stars here. They're painted on the ceiling. They say the same thing every time.",
    ]},
    "firebreather": {"late": [
        "Business is up. The Recent are cold and want warmth. I give them the warmth. And the bill.",
        "My fire is the only one in Dis that isn't taxed. I'm told that will change.",
        "I swallowed a flame yesterday. It said hello. We're still talking.",
        "They say it's three o'clock. For me it's the next customer.",
    ]},
    "imp": {"late": [
        "I'm an imp, third class. I poke the Recent. They scream in interesting accents.",
        "I got a raise. The boss said it's the Recent. I said thanks. He said it's the Recent.",
        "I filed a request to see the one who sends them. The reply was a laugh. A lovely laugh.",
        "I'm only an imp. Don't ask me about the Sleeper. Ask me about snacks.",
    ]},
    "brute": {"late": [
        "I don't think. That's what keeps me strong. Thinking is for Magistrates.",
        "More of them come. I carry them. My back is a ledger. It's full.",
        "Someone sends more than I can lift. I'd like a word. I'd like two.",
        "I dropped one of the Recent in the Lake. He said thank you. I'm confused.",
    ]},
    "damned": {"late": [
        "I've been here since the betrayal. This is the first time the Queue moves. It's him. I think it's him.",
        "I used to be afraid. Now I'm in the Queue. A fine place to learn manners.",
        "The Recent ask what they did. I tell them it doesn't matter. It's three o'clock. It's always three.",
        "I'm in the Roman section. We're patient. Patient since Caesar, and Caesar is still ahead of me.",
    ]},
    "shade": {"late": [
        "I used to be someone. The Recent are still someone. It makes me sad in a vain sort of way.",
        "The cold gets in. It's all right. I've nothing for it to take.",
        "I watch them arrive. Some wave. Some are me from a different Tuesday.",
        "He'll arrive too. They always do. I'll save him a seat. It's the polite thing.",
    ]},
    "warden": {"late": [
        "I'm told to keep order. The Recent aren't orderly. I'm told to allow for novelty.",
        "The Queue is at capacity. I asked for more Queue. Management says it will be provided.",
        "There are no escapes from Dis. Only dull attempts. I write them up.",
        "I'll watch the crater side. If he comes, I file. If he stays, I file twice.",
    ]},
    "jester": {"late": [
        "The Recent need a laugh. I tell them a joke about the Sleeper. They stare. The best kind of silence.",
        "A man walks into the Lake. That's it. That's the joke. It's very popular.",
        "I juggled three souls. I dropped one. A Florentine. Nobody noticed.",
        "They say the one above is a boy with a bag. I'd love to see him do a bit.",
    ]},
    "judge": {"late": [
        "I judge the Recent by the date of their treachery. The date is always yesterday. A pleasant simplification.",
        "The Registry has a ruling on him. Drafted, signed and sealed. It says Wait.",
        "I was a judge above. I'm a judge here. The robes are colder. The verdicts are the same.",
        "Justice in Dis is the same as justice above. Only louder.",
    ]},
    "hermit": {
        "late": [
            "I hid from the Queue for a century. The Recent make hiding easier. Nobody counts anymore.",
            "The edge of Dis is quiet. Only the Ice cracks. I keep a record.",
            "I was never in the Registry. I fell between two ledgers. A beautiful place.",
            "If you're the one they speak of, I have nothing for you. I have a chair.",
        ],
    },
    "plain": {"late": [
        "It's three in the afternoon. It's always three. Don't let the Recent tell you otherwise.",
        "The Queue moves. That's new. I don't know how to feel.",
        "Something is coming. I can feel it in the Ice. The Ice says it's a mood.",
        "Welcome to Dis. Take a number. The numbers are in the Lake.",
    ]},
}

SIGNS = {
    "late": [
        "A fresh stamp reads RECENT. The ink is still wet. It will stay wet. It is three in the afternoon.",
        "Beneath it, an Intake note: PLEASE DO NOT ASK WHAT YOU DID. IT IS NOT THAT KIND OF PLACE.",
        "A queue chart is pinned under it. A new line has been drawn at the bottom. It is very long.",
        "Scratched into the post: HE IS COMING. Beside it, in neater writing: HE IS ALREADY HERE.",
        "A Magistrate's memo is nailed on: The Registry is overwhelmed. Please die more slowly.",
        "A small candle burns below it. It has burned since the betrayal. It is still three.",
    ],
}

GROUPS = {
    "SPRITE_HC_WITCH": "witch", "SPRITE_HC_FIREBREATHER": "firebreather", "SPRITE_HC_IMP": "imp",
    "SPRITE_HC_BRUTE": "brute", "SPRITE_HC_DAMNED": "damned", "SPRITE_HC_SHADE": "shade",
    "SPRITE_HC_WARDEN": "warden", "SPRITE_HC_JESTER": "jester", "SPRITE_HC_JUDGE": "judge",
}
