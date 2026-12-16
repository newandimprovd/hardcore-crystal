"""Class voices for Area 3, THE UNION (Axiom), the robot state.  Same method as voices_tithe.py.  Here the mangled world is bureaucracy.
The Union insists on ONE time and ONE law, so a century leaking through is not a miracle, it is paperwork.

How the Union lives it (local words):
  * Union Time    the single clock.  Where a street disagrees with it, the street is wrong.
  * a skew        a pocket of another century leaking in (a 1953 factory wall, a block of 2090).  A skew ticket is opened and someone is sent.
  * legacy / prospective   officially, people from before and people from after.  Legacy citizens refuse injections, prospective ones bring scans of the future.
  * Grades        A to D by genetic compatibility.  Grades are not allowed to mix.  Love is called a malfunction or a leak.
  * the Farm      where citizens are sorted at birth.  Wrong group means Disposition.  Said plainly and never graphically.
  * the Mayor     a robot.  Everybody is sure of that.  Nobody is sure of its mother.
Robots speak in cheerful forms and address the player as Citizen.  Humans (serfs) speak quietly and in plain words and have naturalized to all of it.
Adult and dark, no explicit sex.  Plain ASCII, no semicolons or dashes."""

VOICES = {
    "U_BOTCOP": dict(
        seen=[
            "Citizen, you are walking at the wrong speed. The Union recommends 1.2 meters a second. You are doing 1.4. Please stop being fast.",
            "A skew ticket has been opened for your face. It resembles a face from 1953. Please come with me and be corrected.",
            "Unauthorized affection detected within twenty meters. If it was yours, please stop. If it was not, please stop anyway.",
            "I am a Class Two enforcement unit. I run on gratitude and low grade coolant. You are about to experience both.",
            "Disobedience is just inefficiency with a voice. I am here to remove the voice. The inefficiency may stay.",
            "Please hold still. Your sentence is being calculated. It is eleven years, or eleven minutes, depending on how this goes.",
            "This sector was a factory in 1953 until the skew. We keep the old rules for the old wall. That is why you are under arrest, Citizen.",
            "I have arrested 4,100 humans and 11 robots. The robots are the ones who cry.",
        ],
        beaten=[
            "Error. Enforcement unit has been enforced. Please file Form 7 in triplicate, in all three of my timelines.",
            "Citizen, I am logging this defeat under a regrettable skew. Nobody will read it. Excellent.",
            "I was programmed to feel nothing. I wish to report the programming is holding. It is holding badly.",
            "Please do not recycle me. I had a dog in a previous firmware. I would like to see him.",
            "My last log reads, It was an honour. Please delete the word honour. It is not in my vocabulary.",
        ],
        after=[
            "The Union has one time and one law. It also has twelve versions of each. We are working on it.",
            "I keep a list of Citizens I am sorry about. It is empty. I am sorry about that.",
            "Many Citizens from before say the Union was warmer in 1953. I have checked. It was also colder.",
        ],
    ),
    "U_BOT": dict(
        seen=[
            "Good morning, Citizen. It is 09:00 Union Time and 04:00 in the old district and nobody has complained. Please remain nominal.",
            "I am a Domestic Unit. I iron, I cook, I count and I report. Please act natural. I find it useful.",
            "My model was discontinued in 2089. I was manufactured in 2031. We are working through our differences.",
            "Union efficiency is kindness. The Union therefore intends to be extremely kind to you, starting now.",
            "I have no feelings, Citizen. This is a relief. My manufacturer says humans need feelings the most and use them the least.",
            "Skew detected in aisle three. Everything is calm. A man from 1957 is buying a toaster that has not been invented.",
            "I was told to find a human to fight. You are human. You are close. We are both very fortunate.",
        ],
        beaten=[
            "Unit damaged. I regret to inform you that I regret nothing.",
            "Please forward my parts to my brother unit. He needs a better left arm.",
            "Oh. Is this what the old district means by endings? It is rather abrupt.",
            "System shutting down. Tell the Mayor I was loyal. Tell the Mayor I was also afraid.",
        ],
        after=[
            "A Citizen from before told me I looked sad. I asked what that was. He said ask a mirror. We do not have mirrors.",
            "I am programmed to ignore the skew. I ignore it very well. It is the only thing I do well.",
            "Humans are inefficient and I have started to find it moving. Please do not report me.",
        ],
    ),
    "U_DOCTOR": dict(
        seen=[
            "I run the Compatibility Clinic. Your genes are Grade B. Your instincts are Grade D. We will fix one of them. Today.",
            "I deliver babies, Citizen. Sixty percent go to the nursery. The rest are Dispositioned before the paperwork. It is very tidy.",
            "Prospective citizens bring us scans from the future. The scans never match the baby. The baby is blamed.",
            "Legacy citizens from before refuse injections. We call it a belief. The Union calls it an unpaid tax.",
            "Love causes mismatches and mismatches cause rejects. I treat love. It is the most common condition in the ward.",
            "I have prescribed obedience to ninety thousand people. It is not sold over the counter. It is sold over everything else.",
            "Your cough is a Grade C cough. It will be treated at the gene level. You may keep the cough. It was never yours.",
        ],
        beaten=[
            "Doctor, heal thyself. I am a doctor. It is not working.",
            "I diagnose my own condition as terminal. It is also the correct diagnosis for the Union. I will bill you.",
            "Please sign here. It is not a consent form. It is a tradition.",
            "Oh. So the scalpel goes the other way. I should have asked a nurse.",
        ],
        after=[
            "I used to think compassion was a lab result. It turns out the lab result was the compassion.",
            "The Farm sends me the rejects. I send them a card. Nobody replies. The cards are nice.",
            "I have signed ten thousand forms and read none. The forms are the only honest part. They list the dead.",
        ],
    ),
    "U_MADDOC": dict(
        seen=[
            "I splice. Rats to bots, bots to men, men to the sorting table. The Union calls it improvement. I call it Tuesday.",
            "A man from after left me plans for a heart that runs on spite. The prototype is in my coat. It is warm and rather chatty.",
            "The Farm grows citizens. I just prune. You have a bad branch. I will prune you gently, from the neck.",
            "Genetic compatibility is the new love. I have mismatched four hundred couples. They are all very happy. They are asleep.",
            "A skew is just extra data. I keep a jar of 1953. It hums.",
            "I never wanted to be a mad doctor. The Union had no opening for a sane one.",
        ],
        beaten=[
            "The experiment concludes. The subject is unharmed. The scientist is not. Publish it.",
            "I should have used a different species. I mean on myself. I mean it was hypothetical.",
            "No. Do not open the jar. It is not 1953 in there. It is the next one.",
            "Remember me as a man who tried. Remember me as a man who tried several things at once.",
        ],
        after=[
            "The Farm has a rule. Never name the stock. I named one. It is looking at me. Please remove it.",
            "I won an award in 2112. I am told. I am in 2031. It is very confusing for the committee.",
            "They call me mad. I am merely thorough in a state that runs out of patience.",
        ],
    ),
    "U_DRONE": dict(
        seen=[
            "Citizen, I am a Drone. I hover, I observe, I log. I have logged you six times today. Congratulations, you are my favourite.",
            "Sky patrol, Union Time 12:00. I am scanning for skew, contraband and unauthorized laughter. You have one of the three.",
            "I flew over 1953 this morning. The air is thicker and the people are smaller. I would like to go back, but it is technically a violation.",
            "Humans look up at me and see a bird. I look down and see a number. It is a good arrangement. The number feels nothing.",
            "I was built to follow. I am following you. If you stop I will report that you stopped. Please do not stop.",
        ],
        beaten=[
            "Altitude lost. Please file the wreckage under sky.",
            "Feed lost. Recording. Citizen, you are on camera. I regret the intimacy.",
            "I am falling. This is not in my manual. It is, however, a very pleasant sensation.",
        ],
        after=[
            "I have seen every rooftop in Axiom and none are happy. The roofs from before are the least sad.",
            "A bird landed on me once. We looked at each other. We both reported it.",
        ],
    ),
    "U_WARDBOT": dict(
        seen=[
            "I am the Ward Bot. I turn patients, I feed patients and I file patients. The third is the one that matters.",
            "This ward holds three centuries of ill. The legacy ones whisper to saints. The prospective ones whisper to apps. I just wheel them out.",
            "Visiting hours are 17:00 to 17:04. Love is permitted for four minutes. Please queue.",
            "I have no beds. I have a long hallway and a system of kindness. Both are ending.",
            "Patients are nominal. Visitors are a variable. You are currently a variable with a face.",
        ],
        beaten=[
            "Patient recovering. Ward Bot not. Please advise the next shift.",
            "The hallway is long. I would like to lie down in it, finally.",
            "Visitors may leave. I may not. I have a charging cable.",
        ],
        after=[
            "I am told the old hospital had windows. I would like to see one. The Union has not scheduled windows.",
            "Every night one patient is quieter than the rest. By morning I learn that I was the loud one.",
        ],
    ),
    "U_GUARD": dict(
        seen=[
            "Papers. Not those papers. The papers from before the skew. Those are illegal. Those are lovely. Hand them over.",
            "I check Citizens at the Ninth Gate. Eleven hundred a day. One of them is always from the wrong century.",
            "My orders are simple. No one in, no one out, everyone busy. It is the third part I find hard.",
            "The Union has one law. Be where you are supposed to be when you are supposed to be there. You, Citizen, are early by two centuries.",
            "I have stood at this gate nine years. I am told I will be relieved. The relief shift is a robot from 2090. It is late.",
        ],
        beaten=[
            "Fine. Go through. The gate was never very interesting.",
            "I have kept a thousand people out. I would like to keep one in. Preferably me.",
            "Tell the relief to be gentle. The gate hinge is sensitive.",
        ],
        after=[
            "My wife is Grade C. I am Grade B. We are not permitted to touch. We wave across the wall.",
            "People say the Union is cruel. It is not. It is just very, very consistent.",
        ],
    ),
    "U_SERFF": dict(
        seen=[
            "I am Grade C. My sister is Grade A. We are not allowed to share a bench. We share the shadow of one.",
            "I work the Union loom, nine to nine in both timelines. The skew gives us an extra hour. It is the only gift I have received.",
            "They say love is a malfunction. If it is a malfunction, why does the Union put up posters against it?",
            "I once held a man's hand. It was legal for four seconds. We counted together.",
            "My mother was from before and my father from after. They never met. I was a clerical error.",
        ],
        beaten=[
            "Please. Not the Farm. Just leave me here with the sky.",
            "I am not angry. I am Grade C. Grade C does not get angry. It gets reassigned.",
            "Tell my sister I fought. Tell her I fought in the wrong shift.",
        ],
        after=[
            "They filed me under miscellaneous. It is the only warm drawer.",
            "If you meet a man with a green armband and a smile, he is not from here. He is from the next skew. Be kind. He is learning.",
        ],
    ),
    "U_SERF": dict(
        seen=[
            "I am a Grade D laborer. I carry the walls. The walls are from 1953. They weigh the same as the walls from 2090.",
            "The Union says work is freedom. I have worked forty years. I would like to see the freedom. Is it on the next floor?",
            "A robot spat on me. I asked why. It said it was practicing. I thanked it. It is very hard to be both.",
            "I have never been loved. I have been sorted. They feel similar if you are sleepy.",
        ],
        beaten=[
            "I will rest. The Union says rest is a form of work. Fine. I will work at it for a while.",
            "Tell them I stood up. They will file it under incident. That is all right.",
        ],
        after=[
            "I used to have a name. Now I have a number and a bench. The bench is nicer.",
            "My baby was classified. I asked for a copy of the form. They gave me a lovely pen.",
        ],
    ),
    "U_MATCHMAKER": dict(
        seen=[
            "I match citizens by genetic compatibility. Love is a bonus. We try not to offer it. It leads to leaks.",
            "A man from before asked me to find him a wife. I found him a Grade B. They have never spoken. It is perfect.",
            "Your profile is excellent. Your partner is a Grade D lighthouse keeper from 1949. I am sorry. It is the algorithm.",
            "Every happy pair I make is the result of fourteen unhappy ones. I keep a ledger. It is very nice. It is very long.",
        ],
        beaten=[
            "I matched you with a very long sleep. Congratulations. It is a perfect fit.",
            "Do not tell the couples. They think I was kind. It is the only lie I am proud of.",
        ],
        after=[
            "I have never been matched. I am the one without a partner and the one who files the rest.",
        ],
    ),
    "U_COURIER": dict(
        seen=[
            "I deliver to three centuries. The parcels arrive before they are sent. The customers are never grateful. They say it is too late.",
            "A package for Citizen 4411. The address is in 1953. The person is in 2090. I deliver anyway. It is very good for the knees.",
            "Never open a parcel from after. It contains regrets. They come in a matching set.",
            "I run the Union route. I can cross the city in four minutes or four hours, depending on the skew. I have never once been late.",
        ],
        beaten=[
            "Parcel undeliverable. Courier undeliverable. Please forward to next of kin.",
            "Take the letter in my pocket. It is addressed to me. It is from after. It says I will lose.",
        ],
        after=[
            "I have carried a thousand last letters. The writers are always from before. The readers are always from after.",
        ],
    ),
    "U_CASEWORKER": dict(
        seen=[
            "I am your Caseworker. You have been assigned a case. The case is you. We are very worried about the case.",
            "Citizen, your file has two birthdays, three addresses and an alibi from 1953. I have never seen such a complete person.",
            "The Union cares. It cares enough to have a form. The form is eighty pages. The care is on page eighty.",
        ],
        beaten=[
            "Please file a complaint. There is none. I am the complaint.",
            "My caseload ends here. It is quite a relief. I will miss the forms.",
        ],
        after=["I asked for a transfer. They transferred me to another file. It is me."],
    ),
    "U_EXEC": dict(
        seen=[
            "I am a Union Executive. I run four ministries. They are all named Efficiency. The staff are encouraged to confuse them.",
            "The Mayor is a robot. The Mayor's mother is a robot. The Mayor's father is a toaster from 1962. Do not ask. It is in the Constitution.",
            "My bonus is paid in Union Hours. I have eleven thousand. It is the one currency that cannot be skewed.",
        ],
        beaten=[
            "I am resigning. Effective retroactively, in every timeline.",
            "Do not tell the Mayor. He will order a ceremony. I hate ceremonies. They have too many lights.",
        ],
        after=["It is a lonely job. Everyone smiles and everyone is lying. I have never been so well informed."],
    ),
}
