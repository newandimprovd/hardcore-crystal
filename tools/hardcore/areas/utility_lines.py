"""The plumbing lines of givers, hermits and duellists (bag full, here is your prize, not today), in the voice of each area.  Every line is two halves from two
pools, dealt as a shuffled list of all pairs, so a thousand hermits do not say the same sentence: with 8 and 8 phrases an area has 64 different bag full lines,
with 6 and 6 it has 36 prize lines and 36 refusals.  Dealt in generation order, so a rebuild gives the same lines."""
import random

from .world import area_of

POOLS = {
    "tithe": {
        "room": (
            ["Your bag is full. Even the Parish rations less.", "No room in that bag. The zones got smaller.", "You can't carry another thing. The Overlap would take it, but I wouldn't.",
             "That bag is stuffed like a collection plate.", "Your pockets are tithed out. Empty one and come back.", "Full again. You collect like a Cathar landlord.",
             "The bag is full. Mine used to be. Then the Turn.", "I'd hand it over but you've nowhere to put it."],
            ["It will keep. Things keep here. Or they don't. Come back and see.", "I'll hold it till the bells change. Either hour.", "I'm not going anywhere. The street won't let me.",
             "Make room. I'll wait in whatever century you like.", "Go on, drop something. The gutter is hungry.", "No hurry. Time here is a rumor.",
             "Come back lighter. I've nothing else on.", "The gift will wait. It's very patient. It's from before."]),
        "pay": (
            ["Here. A prize from the collection plate.", "Take this. It was a donation. I didn't ask whose.", "You earned this. Don't tell the Parish.",
             "Prize money. Spend it before the Turn.", "A winner's cut. I took the rest.", "Here. It was in my pocket. It may have been yours already."],
            ["Keep it. I'd only lose it to the Overlap.", "I won't need it. I'm from before.", "Don't thank me. Thanking is taxed.",
             "I've lost to better. Not often. But I've lost.", "It's a good one. I kept it clean.", "Go on. I'm not in the mood to haggle."]),
        "no": (
            ["Fine. Another day.", "Not today? The city isn't going anywhere.", "Another time then.", "Suit yourself.", "Keep your sword sheathed. For now.", "I'll wait. Waiting is Tithe's trade."],
            ["I'm always here. Where else would I go?", "I'll keep the tram warm.", "Come back when you've found your nerve.", "I'll be in the Overlap if I'm not here.",
             "The bells will tell me when.", "Ask and I'll fight. It's the one thing here that's free."]),
    },
    "grove": {
        "room": (
            ["Your pack is full. The Wheel never asks that much.", "No room in your bag. The valleys have a rule about hoarding.", "You carry a lot for someone walking. Put something down at the fire.",
             "That pack is heavy. It will teach you the Wheel the hard way.", "Full already. Spring would say give. Winter would say keep. I say empty.", "A stone would carry less. Drop something and come back.",
             "Your bag is stuffed like a sitter's larder.", "I'd give it but the pack won't take it."],
            ["It'll keep. I keep. We're alike.", "Come back after the Long Dusk. A good time for giving.", "I'll be here. The seasons are in no hurry.",
             "Walk off some weight. Walk the Wheel. Return lighter.", "It's not going anywhere. Neither am I. We're sitters today.", "The gift will wait by the fire. Fires wait well.",
             "Go lighten up. The valley will tell you what to drop.", "Take your time. Nobody here is on time."]),
        "pay": (
            ["Here. The valley sends this.", "A winner's gift. The Wheel gives, the Wheel takes.", "Take it. It grew on me.",
             "A prize from first fire.", "Your reward. Bring it back if you get lonely.", "Here. I found it lying on a stump."],
            ["Keep it. I'd carry it till Winter.", "I won't miss it. The Wheel brings more.", "Don't thank me. Thank the stones.",
             "You win, I walk. That's the Commune.", "A fair trade. Skill for a thing.", "Go. The next valley will ask the same."]),
        "no": (
            ["Not today then.", "The Wheel will turn again.", "Another lap, then.", "No hurry. The dusk is long.", "Walk on. I'll still be here.", "Fine. Think it over by the fire."],
            ["I'm a sitter today.", "The valley keeps my place.", "Ask again in Spring.", "Come back with soup. I fight better fed.", "A stone will tell me when you return.", "I'll be here. The fire is warm."]),
    },
    "axiom": {
        "room": (
            ["Citizen, your inventory is at capacity. Please dispose of something.", "No available storage in your bag. It is a Grade D bag.", "Your carry allowance has been exceeded. It is a small allowance.",
             "The Union limits personal property. Your bag is the limit.", "Capacity error. Please remove an item and resubmit.", "Your pack is full. I would offer a form but it would not fit.",
             "Item rejected. Reason: you. Please adjust.", "I cannot issue this to a full bag. It would violate nothing, but I will still stop."],
            ["I will hold it for you. The hold fee is a smile.", "Return when your pack is lighter. I will be in the same pose.", "Your item is on a waiting list. You are first. You are the list.",
             "Please make room and come back. Time is on the Union's side.", "The item will wait. All things wait in the Union. It is a core service.", "Do not worry. It is a standard delay. Standard delays last until the Turn.",
             "Come back after the next skew. It may have storage.", "This is logged as a pending transfer. Please do not make it pending forever."]),
        "pay": (
            ["Prize dispensed. Receipt follows.", "Citizen, congratulations. You are entitled to this.", "Reward authorised. Authorisation was automatic.",
             "Winner's allotment issued. Please do not ask the amount.", "The Union honors your efficiency with this.", "Please take your prize. It is, as of now, your problem."],
            ["Keep it. Storage is not my division.", "Please do not file a complaint about the quality.", "It has been valued at Grade C. Do not argue.",
             "Thank you for taking part in my defeat.", "This item is yours. Please do not return it.", "I will log it under Charitable Error."]),
        "no": (
            ["Request declined. Please resubmit.", "Understood, Citizen. Duel deferred.", "Combat is optional. Stupidity is not.", "Please make a decision. Any decision.",
             "Your refusal has been noted.", "No problem. I will mark it as pending."],
            ["I will wait at this post. It is my post.", "Return when you are motivated.", "Skew permitting, I will be here.", "I am always here. It is my designation.",
             "Your delay has been recorded in triplicate.", "Please do not skip the form."]),
    },
    "lotus": {
        "room": (
            ["Your bag is full, sir. Even the resort has a baggage limit.", "No room in your tote. The cloakroom is full of people who stayed.", "That bag is jammed tighter than the ferry.",
             "You can't take another thing. Not even the sun fits in that bag.", "The bag is at capacity. Check something out and check back.", "A full bag is a happy tourist. Check one item out, though.",
             "I'd press it on you but you'd have to carry it, and you're dripping with stuff.", "The Season is generous. Your bag less so."],
            ["It'll keep. Everything keeps in the sun.", "I'll hold it at the desk. The desk never closes.", "Come back after your swim. I'm always here. It's the Season.",
             "Make room, then return. I'll be on the same lounger.", "No hurry. It's Friday evening. It's always Friday evening.", "Check something out and come back. Not like that. The other way.",
             "I'll wait. I've nothing else on. Nothing else is on at all.", "The gift will wait by the bar. It's company for the Forgotten."]),
        "pay": (
            ["Here, a prize from the house.", "A trophy from the Season. Wear it with the tan.", "Winner's souvenir. It comes with a drink.",
             "You win. The house wins too. Take this.", "Prize time. It's all inclusive.", "Here. Courtesy of the resort."],
            ["Keep it. The sun brings more.", "I've no use for it. I don't check out.", "Don't thank me. Tip the bar.",
             "It's yours. The towels are extra.", "Wear it. It matches the sea.", "I lost. It's Friday. Everything is fine."]),
        "no": (
            ["Not now? Of course. It's Friday.", "Another day then. They all look the same.", "Plenty of time. We have the Season.", "No pressure. This is a holiday.",
             "Take a drink first. Then decide.", "Suit yourself. I'll sit in the shade."],
            ["I'll be here. I'm always on shift.", "Come back after your swim.", "The offer stands. It stands near the bar.", "It's the Long Weekend. We'll fight on Monday.",
             "Ask the lifeguards. They'll say I'm reliable.", "The sun is patient. So am I."]),
    },
    "dis": {
        "room": (
            ["Your bag is full. Even the damned travel lighter.", "No room in that pack. The Queue is full of such people.", "You carry too much. Dis charges by the pound. Of flesh.",
             "A full bag. Impressive for someone who hasn't died yet.", "I can't give you that. Your bag is already guilty of something.", "Capacity reached. The Registry would call that a sin. I call it a bag.",
             "The bag is full. I'd say drop something, but things you drop here keep falling.", "That's all you can carry. In Dis it's all you can afford."],
            ["It will wait. Everything waits here. It's three o'clock.", "I'll hold it till the Stillness ends. Which is never. So I'll hold it.", "Come back. I'll be here. I've been here since the betrayal.",
             "Drop a few things, if you dare. They keep them in the Ice.", "Take your time. Nobody here is hurried.", "The item is yours. The delay is mine. We'll call it even.",
             "I've nothing better to do. In Dis that's a boast.", "Go lighten up. It's the one weight the dead can't hold."]),
        "pay": (
            ["Here. A prize for the winner. The Registry allows it.", "Take it. I was saving it for a better century.", "Prize issued under protest.",
             "A winner's token. Dis insists on that much.", "Take it. It was never mine. It was on loan from a sinner.", "Here. A reward. It's the only warm thing I own."],
            ["Keep it. I'd only lose it to the Ice.", "It's yours. I've no pockets anyway.", "Don't thank me. Thanking is a sin in the south ward.",
             "I lost. It happens. The Registry is used to it.", "It's three o'clock. I'm feeling generous.", "Go on. It'll vanish if I hold on."]),
        "no": (
            ["Not now? Fair. It's three in the afternoon.", "Another day. If any day comes.", "Fine. The Queue will wait.", "Take your time. It doesn't pass.",
             "Very well. The Registry will note the refusal.", "I'll sit. There's always the Ice."],
            ["I'll be here. I'm always here.", "The Stillness keeps me fresh.", "I've nothing else on. Nobody has.", "Ask again. I'll say yes. I always say yes.",
             "I'll count the minutes. They're all the same one.", "Come back when you're colder."]),
    },
    "purg": {
        "room": (
            ["Your bag is full. Even the dead don't carry that much.", "No room in your pack. The stuck have kept less.", "You're weighed down. The stairs will complain.",
             "That pack is heavy. It will drag you into the Abyss.", "Full bag. Lose something. The dark takes anything.", "I'd give it but you've nowhere for it to go.",
             "You carry too much for a place this thin.", "The pack is full. We've all been there. Then we were here."],
            ["It will wait. We're good at waiting.", "Come back lighter. I'm not going anywhere.", "I'm stuck. It's no trouble to hold a thing.",
             "Drop something. The cave will use it.", "No hurry. We have all the time that's left.", "Make room. The gift is patient. So am I.",
             "It's yours. It'll still be mine when you return.", "Go. Come back. We're always about."]),
        "pay": (
            ["Here. A prize from the dark.", "Take it. The stuck don't spend.", "Winner's share. The dead have no use for it.",
             "Prize. Your pocket will know what to do.", "Take it. I found it on the stairs.", "A prize. I stole it from a better ghost."],
            ["Keep it. I'd only lose it.", "No thanks needed. We're past thanks.", "I lost. The dead lose well.",
             "It's nothing. I'm dead. It's still something.", "Go on. The Abyss won't take it.", "Take it before I forget why."]),
        "no": (
            ["Not now? Fine.", "Another time then.", "I'll wait. Waiting is all we have.", "You know where I am.", "Walk on. The dark isn't going anywhere.", "No hurry. The stairs are slow."],
            ["I'll be here. I'm stuck.", "Ask again when you're braver.", "The dead are good at patience.", "Come back with a lantern.", "I'll keep the ghosts company.", "I've waited longer for worse."]),
    },
}

_decks = {}


def line(m, kind):
    """The next unused pair of halves for this area and kind: kind is 'room' (bag full), 'pay' (the prize) or 'no' (not today)."""
    area = area_of(m.name) or "tithe"
    key = (area, kind)
    if key not in _decks:
        a, b = POOLS[area][kind]
        pairs = [(i, j) for i in range(len(a)) for j in range(len(b))]
        random.Random(f"utility:{area}:{kind}").shuffle(pairs)
        _decks[key] = [pairs, 0]
    pairs, n = _decks[key]
    _decks[key][1] += 1
    a, b = POOLS[area][kind]
    i, j = pairs[n % len(pairs)]
    return f"{a[i]} {b[j]}"
