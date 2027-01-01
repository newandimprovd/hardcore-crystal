"""Class voices for Area 2, THE COMMUNE (Grove).  Same method as voices_tithe.py: every line is in the voice of a person who lives here and has
naturalized to the mangled world, so nobody explains it and nobody finds it strange.

How the Commune lives it (local words):
  * the Four Valleys   each valley is stuck in its own season (Spring, Summer, Autumn, Winter).  You walk from one to the next in an afternoon.
  * the Wheel          the walk round the four valleys that keeps you fed.  Everyone does it.
  * the Long Dusk      the west valley's evening lasts as long as it likes.  Nobody has ever seen it end.
  * first fire / late fire   people from before (flint, spear) and people who came later.  Both sit at the same fire.
  * from before / from after   same words as in the city.  Visitors from after carry talking stones.
  * the sitters        settled farmers.  The Commune finds staying in one place an odd hobby.
  * tithe folk         what the Commune calls the people of the cities.
No clothes talk beyond what the Commune would say.  Adult, plain speech, no explicit sex.  Plain ASCII, no semicolons or dashes."""

VOICES = {
    "G_HIKER": dict(
        seen=[
            "I'm walking the Wheel. Spring Valley by lunch, Summer by supper, Winter by the time my boots dry. Nobody here finds that remarkable.",
            "The Four Valleys never share a season. I pack for all four and wear none of it, like everyone here.",
            "A tithe folk man asked me the way to the city. I pointed at three different centuries. He thanked me and walked into the wrong one.",
            "My grandfather walked this trail with a flint knife. My grandson will walk it with a talking stone. Same trail, same blisters.",
            "Dusk is long in the west valley. Last Tuesday I ate three suppers. The fourth I was too full to fight you. Now I'm hungry, so.",
            "The sitters keep telling me to stay in one place. I keep telling them place is the thing that moves.",
            "I carry nothing and I'm very heavy. That's what the Wheel teaches. The weight is how many valleys you've left.",
        ],
        beaten=[
            "Well. That's the end of the trail. It doesn't bend. I'd have liked to see the Winter Valley once more.",
            "Leave my boots. They've walked all four seasons. They deserve the quiet.",
            "Down here the ground is warm. Odd. I thought I'd be cold.",
            "Tell the Wheel I stopped. It will keep going. It always does.",
        ],
        after=[
            "I've seen men from before and men from after share one fire and agree on nothing but the soup.",
            "The best map in the Commune is an old woman who remembers where summer was last month.",
            "I was a city man once, in Tithe. I came here to be nobody. Nobody turns out to be very busy.",
        ],
    ),
    "G_SPROUT": dict(
        seen=[
            "I'm seven springs old, or nineteen winters, nobody's sure. The valleys count differently. I'm either very young or extremely overdue.",
            "My mother is from before and my father is from after. The Commune says that's just a family. I say it's a headache.",
            "The Elders say we share everything. I shared my lunch. Then I shared yours. We're already getting along.",
            "I can name forty plants and every one of them can kill you. That's a good start for a person my size.",
            "A tithe folk man gave me a hat once. I wore it for a day and felt strange. Like carrying a roof.",
            "They say if you fight fair the berries taste sweeter. I'd like them to taste very sweet.",
        ],
        beaten=[
            "Ow. So that's what it feels like when somebody wins. Nobody warned us.",
            "Tell Mother I was brave. Tell Father I was early. He'll understand.",
            "Is the ground supposed to be this close?",
            "I only wanted a story. Now I'm in one.",
        ],
        after=[
            "The Elders say death is just the Wheel turning. I'd like to see it turn somewhere nearer.",
            "The Shaman gave me a root to chew. I saw three of me, from three centuries. They were all hungry.",
        ],
    ),
    "G_BIRDER": dict(
        seen=[
            "I logged a Fearow at dawn, again at dusk, and again the day before. The same bird, I think. Birds don't believe in the calendar either.",
            "A sparrow landed here on Monday and left on Thursday last week. I take notes. The notes are a mess and very happy.",
            "Eleven kinds of bird nest in the Long Dusk. I'd like to count them before it ends. It never ends. I've counted them nineteen times.",
            "The birds from after have bigger beaks and no fear of us. I find that honest.",
            "I came to watch birds. You are not a bird. You are louder, and you are moving toward me.",
        ],
        beaten=[
            "Please record this in my notebook. Unusual sightings. The defeat of a birder.",
            "My binoculars cracked. I can see everything now. It's rather unkind.",
            "The last thing I'll see is a bird. I'd like it to be a heron. Herons are very patient.",
        ],
        after=[
            "I've started a list of the dead. It's longer than my list of birds and much worse company.",
        ],
    ),
    "G_GRANNY": dict(
        seen=[
            "I raised nine children in three seasons. The valleys made it easy. The valleys did not make them polite.",
            "I've been old in the Spring Valley and young in the Winter. Spring was more fun. Winter was more honest.",
            "At my age you stop being modest and start being accurate. Your hips are bad. Mine are worse. Shall we begin?",
            "I knew your grandmother. In some valley, in some year. She had a nice laugh and a very small knife.",
            "A woman from after showed me her talking stone. I showed her my knitting. We each thought the other was a witch.",
        ],
        beaten=[
            "Fine. I've outlived worse. I'll just outlive this a little less.",
            "Tell the grandchildren I went out like a mammoth. Loud, and hard to carry.",
            "Don't weep. I've been waiting for a seat since the Long Dusk began.",
        ],
        after=[
            "The Commune shares everything. The old shared more. I've shared three husbands and one regret.",
            "I'm told there's a place where the old are put in a home. We just put them in the sun. It's cheaper and nobody complains.",
        ],
    ),
    "G_ELDER": dict(
        seen=[
            "I sit on the Council of the Fire. We decide things. Mostly we decide who sits where. It matters more than it sounds.",
            "In the first fire we had one law. Don't be the reason someone goes hungry. The late fire added forty rules and everyone is hungrier.",
            "The sitters say a man who plants has a home. I say a man who walks has a world. We've argued since before the Turn. It's pleasant.",
            "I remember the Commune before the valleys split. One season, one sun, one kind of bore. I miss the bore.",
            "People from after bring lessons. People from before bring tools. People from here bring supper. We take everything.",
        ],
        beaten=[
            "A fair fight. I'm told it's fairer than a Council. Put me down beside the fire.",
            "Tell the Council I resigned. It will want to argue about that for a year.",
            "I'd like the young to hear me say it. The old are not always right. Just earlier.",
        ],
        after=[
            "A leader here is whoever is least tired. I've been tired since the Spring Valley.",
            "We have no jail. We have a long walk to the next valley. It works better than a jail.",
        ],
    ),
    "G_SCOUT": dict(
        seen=[
            "I scout ahead for the Wheel. Today's report is spring in the east, snow in the west, and a stranger who walks like a fight.",
            "Rules of the trail. Don't wake the Shaman. Don't eat the red ones. Don't stay in the same season twice.",
            "I knew where summer was last night. Now it's on the other side of the ridge. The ridge doesn't say why.",
            "People from after use a stone that points the way. I use my nose. We both arrive late and both blame the ridge.",
        ],
        beaten=[
            "I was meant to report a stranger. I'll report that I lost.",
            "Tell the Wheel the trail ends here. I don't like it either.",
            "Nice work. Nobody scouted you. We should have.",
        ],
        after=[
            "I can find water in four seasons. I can't find where I put my feet.",
            "A man from before taught me to read the grass. A woman from after taught me to read the sky. Neither could read me.",
        ],
    ),
    "G_SHAMAN": dict(
        seen=[
            "I walk the three ages at night. The first fire, the late fire, the after fire. They greet me by different names and want different offerings.",
            "The mushrooms don't show me the future. They show me every year at once, like a crowded room, and ask me to pick one.",
            "I keep the Long Dusk. Without me it would fall into night, or into noon. I've forgotten which one I was warned about.",
            "The old gods and the new gods share one drum. I keep both beats. It's the worst rhythm in any valley.",
            "Come to the fire. We'll make a circle of the nine ages. The first age is already weeping with joy. It's just warm.",
        ],
        beaten=[
            "The spirits warned me. They said a stranger comes and ends the drum. I told them I'd handle it.",
            "I see them all now. Everyone I ever healed, standing in a ring. They're very tall.",
            "Put me by the fire. Feed it gently. The ash remembers.",
        ],
        after=[
            "A man from after told me the fire is a kind of chemistry. I told him the chemistry is a kind of fire. We shook on it and neither believed it.",
            "The dead don't haunt this place. They sit at the Council, tired and very polite.",
        ],
    ),
    "G_NATURISTF": dict(
        seen=[
            "Shoes are a costume from the tithe folk. We wear weather. Today it's a light drizzle and a decent breeze.",
            "I'm not shy. I was shy once, in 1952. It went away with the ration cards.",
            "People from before complain. People from after don't look up from their talking stones. I prefer the complaining. At least they're here.",
            "My head is a place I live in, like the Commune. Some rooms are bigger. Some are drafty. One is full of bees.",
        ],
        beaten=[
            "Well, that's everything I own on the ground. Help yourself. It's mostly leaves.",
            "Cover me with the cloak. Not for shame. It's cold where I'm going.",
        ],
        after=[
            "In the Commune nobody owns a life, even their own. It's a tenancy. It ends when the lease does.",
        ],
    ),
    "G_NATURISTM": dict(
        seen=[
            "I came from a city where a man could be arrested for a sunburn. Out here they just ask if I'd like some aloe.",
            "Nobody in the Commune owns a pair of shoes. A man from before tried to sell some for a flint. We gave him a berry.",
            "The weather is the only thing I fear. A fierce wind is a very honest critic.",
            "I haven't been indoors since the Turn. The sun tells me I look wonderful. The sun is a liar.",
        ],
        beaten=[
            "Ah. A fight in the open. How refreshing. Nothing to hide and nothing to win.",
            "Put my hat over my face. The sun's had enough of it.",
        ],
        after=[
            "Worry is a thing the cities invented to sell locks. The Commune has a cheaper cure. It's called not caring.",
        ],
    ),
    "G_ANGLER": dict(
        seen=[
            "The river runs three ways. One to the Spring Valley, one to the Winter, and one right back to where you cast. I fish the third.",
            "I caught a fish yesterday. I caught it again this morning. It was bigger. I think it's the same fish and I think it's winning.",
            "Fishing is patience. In this world patience takes about two seasons. I've learned to do it in one.",
            "A man from after sells lines that never break. A woman from before sells lines that always do. I use string and shame.",
        ],
        beaten=[
            "I've been waiting to be reeled in. Well, here it is.",
            "Throw me back. I'm too thin to keep.",
        ],
        after=[
            "The best part of fishing is nobody expects you to talk. I'm sorry for all of this talking.",
        ],
    ),
    "G_FLOWERKID": dict(
        seen=[
            "Peace, man. I walked in from the Flower Years in 1968 and the Commune said I could stay. They say the Flower Years are still going. Just not here.",
            "Love is the only law. That and the thing about the berries. Don't eat the berries.",
            "We hold hands with the first fire people at dusk. They think it's a hunting ritual. We let them.",
            "Peace isn't a slogan here. It's a chore. Somebody keeps the rota on a stone.",
        ],
        beaten=[
            "That's okay. I'm not mad. The universe is mad. I'm just tired.",
            "Peace, man. Make it quick, though. My mother's from 1968 and she's calling me for supper.",
        ],
        after=[
            "The kids from after say my generation was naive. I said that's the nicest thing anyone's said about us. They cried a little.",
        ],
    ),
    "G_URCHIN": dict(
        seen=[
            "I live under the big root. It's from before the Turn and it has sixteen rooms. Fifteen are full of other kids.",
            "I steal berries from the Elders. They know. It's a game. I won't tell them I know they know.",
            "My name is whatever the last person who fed me called me. This week it's Crumb.",
        ],
        beaten=[
            "I'm not crying. It's the Long Dusk. It gets in the eyes.",
            "Don't tell them. If they find out they'll feed me and I'll have to stop fighting.",
        ],
        after=[
            "Everybody here shares everything. I share my fleas. It's a start.",
        ],
    ),
    "G_FORAGER": dict(
        seen=[
            "I find what the valley drops. Today it dropped an apple, a clay tablet and a very confused man from 1963.",
            "The Four Valleys fruit in different months. I eat all year and get fat in two languages.",
            "People ask what's edible. Everything is edible once. That's the trick.",
        ],
        beaten=[
            "I forage. I did not forage for you. I didn't know you were on the menu.",
            "Plant a tree where I fall. I'd like to feed something.",
        ],
        after=[
            "I found a root that makes you remember what you did last winter. I ate half. I've stopped eating.",
        ],
    ),
    "G_DRUIDESS": dict(
        seen=[
            "The oak in the Autumn Valley is eleven centuries old and also a sapling. It's both. I ask it questions and it answers in leaves.",
            "I speak for the trees. They aren't saying much. Mostly it's please stop shouting.",
            "The circle of stones stands in four seasons at once. When the sun hits it right it's a calendar. When it doesn't it's a party.",
        ],
        beaten=[
            "The oak was right. It said I'd lose to a visitor. It's an annoying tree.",
            "Bury me under the old oak. I'd like to be a root. They have a better view.",
        ],
        after=[
            "A man from after cut a tree for a table. I asked the tree how it felt. It said light. I've never been so ashamed.",
        ],
    ),
    "G_BARD": dict(
        seen=[
            "I compose songs about the Wheel. They're long. The valleys are long. Everyone here has time.",
            "My last song was about a man who couldn't decide which century to die in. It ends well. He died in all of them.",
        ],
        beaten=["Make it a ballad. Rhyme where you can. Don't rhyme dead."],
        after=["A song only matters if the dead sing it. The dead here sing very low."],
    ),
    "G_DRUMMER": dict(
        seen=[
            "I keep the beat for the Commune. Three of the four valleys march to it. The fourth drags.",
            "The Shaman uses my drum to call the old gods. The new gods call me for requests.",
        ],
        beaten=["Hit it. Hit the drum. Please. One more."],
        after=["A good beat doesn't end. It just moves valleys."],
    ),
    "G_ELDRESS": dict(
        seen=[
            "I sit with the elder fire. The old men sit beside me and think they're in charge. It's a mercy to let them.",
            "I've been a girl, a mother and a grandmother in three different valleys. I look younger in the Winter one.",
        ],
        beaten=["Tell the fire I'll be late."],
        after=["The Council meets when the moon agrees. The moon rarely agrees."],
    ),
}
