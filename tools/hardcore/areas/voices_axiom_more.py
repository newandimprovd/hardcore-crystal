"""More class lines for Area 3, THE UNION: the 60 before fight and 87 beaten lines that voices_axiom.py was short of (populate.py merges MORE into VOICES).
Same rules: the speaker lives here, nothing is explained, the Union is everyday.  Bots and officials are polite to Citizen and a little too exact, serfs are plain.
Local words: Union Time, skew tickets, Grades A to D, the Farm, Disposition, legacy and prospective citizens, Form 7, the Mayor.  Plain ASCII, no semicolons or dashes."""

MORE = {
    "U_BOT": dict(
        seen=[
            "Welcome, Citizen. This unit is a Class Two Greeter. Greeting complete. Please proceed to be fought.",
            "I am in perfect working order. This is what the manual says. The manual is from the old district. The old district is lovely.",
            "Citizen, a skew opened in this corridor at 09:14. It has closed. Please do not step on the part that has reopened.",
            "My function is to inform. Information: the Mayor says all is well. The Mayor says it every hour. It has never once been a lie.",
            "I have no feelings. I have a feelings module, but it is on a waiting list. Please do not mention the list to Management.",
            "This unit was built in 2090 and repaired in 1953. It runs on both. It complains in both.",
            "Please remain calm, Citizen. If you cannot remain calm, remain somewhere else. If you cannot remain somewhere else, this unit will help.",
            "I was a lamp. I was promoted. I am still a bit of a lamp. Please do not look into my eyes.",
            "My duties are listed in the Handbook. Item 4 reads: Contain Citizen. You are a Citizen. I am sorry. Item 4 is not optional.",
        ],
        beaten=[
            "Shutdown initiated. Please do not interrupt the shutdown. It is the best part of my day.",
            "Unit failed. Unit apologises to the Mayor. The Mayor is also a unit. There is an awkward sympathy.",
            "Please recycle me. I would like to become a lamp again.",
            "Error. Error. Error. Error. I was told to repeat it until someone comes.",
            "I regret nothing. I have the module for that. It is the only one that still works.",
            "My warranty has expired. So have I. Please file the paperwork under Closure.",
            "Citizen, you have exceeded my specifications. I did not know there were any.",
            "Memory purged. Last recorded image: you. Please delete it before I wake up.",
            "Thank you for your violence. Your feedback will be used to improve the next unit.",
            "Fault in the knee. Fault in the elbow. Fault in the philosophy.",
            "Power failing. Final output: the Union is strong. The Union is not strong. The Union is somewhat strong.",
            "I have been decommissioned. The Farm will take my parts. The Farm takes everything, in the end.",
        ]),
    "U_BOTCOP": dict(
        seen=[
            "You are under investigation for being near the scene. Which scene is a matter for Records. Please remain near it.",
            "Citizen, I have your file. It is thin. It has been thin since the last skew. Fortunately I have time to thicken it.",
            "I am authorised to use proportionate force. Proportionate to what is under review. Proportionate to you is considerable.",
            "Please surrender your device, your coat and your opinion. In that order. We will inspect all three in the interrogation room, which is this hallway.",
            "There has been a report of a disturbance. The disturbance is you. The reporter was also you, from a different timeline. Please give yourself a ticket.",
            "Citizen, this is a polite arrest. If it were an impolite arrest you would already be in custody. Please be flattered.",
            "My jurisdiction extends to every Citizen, past and prospective. That is a lot of Citizens. I will begin with you.",
            "A skew opened behind you at 09:02. It closed at 09:03. In that minute, you did something. Please confess to the something.",
            "I was a unit of the Old Police. I was retrofitted. I am now the New Police. We are the same but with better lighting.",
        ],
        beaten=[
            "Arrest incomplete. Please complete it yourself. The cell is that way.",
            "Enforcement unit retired. Please accept this ticket on its behalf.",
            "I am down. The law is not down. The law is simply waiting for the next unit.",
            "Fine. You are free to go. You were always free to go. It was the going that was illegal.",
            "My records will show I resisted. My records will show I resisted in the correct manner.",
            "You have been added to the list. The list has no purpose. It just keeps growing.",
            "Badge number withheld. Badge number is also a haiku. It does not rhyme.",
            "Do not forget to file the incident. Forms are in the lobby. The lobby is closed.",
            "Citizen, I forgive you. It is in my programming. It is also in the Mayor's programming. It is a recurring feature.",
            "Backup unit requested. Backup unit declined. Backup unit says it is on a break.",
            "I did my job. It is the only thing I have ever done. Please say something kind about it.",
            "My sirens are on. No one is listening. That is the standard condition.",
        ]),
    "U_CASEWORKER": dict(
        seen=[
            "Your case file is two kilos. It is not about you. It is about the thing you did to the previous file. Please sit.",
        ],
        beaten=[
            "Your case is closed. Your case has always been closed. It was just waiting for you to notice.",
            "Please remember to book your next appointment. I will be dead by then. Please book it anyway.",
        ]),
    "U_COURIER": dict(
        seen=[
            "I carry mail between the legacy sectors and the prospective ones. It is mostly apologies. They are heavy.",
            "My route has no beginning. I started in the middle. I will finish in the middle. The Union calls it efficiency.",
            "A parcel for you was delivered last Tuesday. It arrived before you were born. Please sign for it, in the past.",
        ],
        beaten=[
            "Please do not sign for me. I am not a parcel. I am more of a letter.",
            "I will be returned to sender. The sender has also been returned to sender.",
            "The package was fragile. So was I. Handle with a little guilt.",
            "Fine. I deliver. You collect. It is a model of the economy.",
            "Mark me as Delivered. I deliver myself. To the Farm.",
        ]),
    "U_DOCTOR": dict(
        seen=[
            "I treat a single condition. It is called being alive. The cure is expensive and has side effects, chiefly the end of the condition.",
            "I run a surgery in the lower sector. The patients arrive Grade C and leave Grade B. It is not always the same patient. It is not always the same body.",
            "Please do not be alarmed by my scalpel. I use it on everyone. It is a very democratic scalpel.",
            "Your pulse is high. Your Grade is low. I can fix one of them. Which one are you more attached to?",
            "A patient from the Farm asked me for a second opinion on his own organs. I took it. I took several.",
            "Bedside manner is a skill I studied for a week. I use it sparingly. I assume you can see how sparingly.",
            "I am required to say first, do no harm. The second is optional. I am working on the second.",
            "There are three types of patient. The ones who recover, the ones who do not, and the ones who file a complaint. The third is the most lethal.",
        ],
        beaten=[
            "Please mark the cause of death as medicine. It is the correct answer.",
            "I will bill the Union. The Union will bill me back. We will meet in the middle, probably at the Farm.",
            "My patients will not miss me. They did not know I was there. It was a very quiet practice.",
            "Surgeon, heal thyself. I tried. I cut a corner. It was a poor choice of corner.",
            "I recommend rest, fluids and a change of attitude. Not for me. For you. You are going to need it.",
            "Next patient, please. I am the next patient. I am very impatient.",
            "I have found the cure. It was in my pocket. It is a coin. It buys a short walk.",
            "I swore an oath. I did not swear it very loudly. Perhaps that is why it failed.",
            "Take my bag. There is a skull inside. It is not a prop.",
            "I wanted to be a Grade A. I settled for Grade A adjacent. It is a long way down from adjacent.",
            "Tell my family I was well regarded. It is a lie. It is the only prescription I have left.",
        ]),
    "U_DRONE": dict(
        seen=[
            "I am a Surveillance Drone. I hover at 3 metres. I record at 4K. I regret at 2 percent.",
            "Citizen, this unit was assigned to watch you. You are a very boring assignment. I would like to be reassigned. To anyone.",
            "I am the eyes of the Union. I have eleven. They are all bored.",
            "A drone my size can see through a coat. It can see through a wall. It cannot see through a good mood. I am working on that.",
            "I have logged you at the market, at the crossing and at this moment. In every log you appear to be looking at me. That is not a coincidence.",
            "My battery is at four percent. My morale is at four percent. This is a good day.",
        ],
        beaten=[
            "Crash landing. Please log the crash. I would like it to be tidy.",
            "My rotors are stopped. My lens is cracked. My report is finished. Thank you for your cooperation.",
            "Final recording: the sky, a stranger and the roof of a market stall.",
            "Do not erase the footage. It is the most exciting thing I have ever seen. It is also the last.",
            "Goodbye, Citizen. I would wave, but I have no arms. I have a very small light.",
            "Drone down. The Union has plenty of drones. This is both a comfort and a problem.",
            "I filed a complaint. It is on the way to the Farm. The Farm accepts complaints as a kind of compost.",
            "Signal lost. Please apply a new drone. Ideally one with a better outlook.",
        ]),
    "U_EXEC": dict(
        seen=[],
        beaten=[
            "I will be succeeded by a committee. The committee will be succeeded by a form. The form will be succeeded by me.",
        ]),
    "U_GUARD": dict(
        seen=[
            "This is the gate. Beyond the gate is another gate. I guard the first. Somebody else guards the second. We have never met. We are close.",
            "State your name, your Grade and the century you came from. The third is the one most people lie about.",
            "My orders are to let nobody pass. My orders from yesterday were to let everybody pass. I am following both, in turn.",
            "I have guarded this post for eleven years. It has never been attacked. I would like it to be, once. Just to see the paperwork.",
            "No weapons beyond this point. No opinions beyond that point. No survivors beyond the next point. Please read the signs.",
        ],
        beaten=[
            "You may pass. I cannot stop you. I was never very good at stopping.",
            "I was told to hold the line. It was a very short line. I held it for two minutes.",
            "Gate open. Gate closed. Gate in an uncertain state, pending your decision.",
            "I will report that nobody came through. It will be almost true.",
            "Do not tell my sergeant. Do not tell the Mayor. Tell the wall. It has seen worse.",
            "My shift ends at 18:00 in Union Time. In the old district it ended three hours ago. I am very tired.",
            "Take the key. It opens nothing. It was a gift from my predecessor, who was also a guard.",
        ]),
    "U_MADDOC": dict(
        seen=[
            "I am attempting to cross a bot with a Grade A. I have the bot. I have the Grade A. I have a very small room and an enormous amount of hope.",
            "The Union asked me to stop. I said yes. I also said, in a separate room, no. Both answers are valid. The second is more fun.",
            "I remove what is not needed. I replace it with what is. It is an equation. The answer is you, a little lighter.",
            "I have discovered a new organ. It has no function. I have named it after myself. It is not recommended.",
            "Every body is a draft. I am the editor. I strike through what is superfluous. You have a great deal of superfluous.",
            "I have tried everything, Citizen. I have tried love, I have tried ethics and I have tried staples. Only staples worked.",
            "My laboratory is a place of wonder. It is also a place of fumes. Please do not light anything. Please do not breathe.",
        ],
        beaten=[
            "The experiment has gone wrong. The experiment is me. I am very interested.",
            "Please preserve my notes. They are in a jar. The jar is in a larger jar. The larger jar is me.",
            "I will be reassembled. I have done it before. I am always a little different. It is the best part.",
            "I should have used more staples. In hindsight, they are the answer.",
            "Take my toolbox. Be careful with the one that hums.",
            "A fascinating result. I am very sorry. I am also taking notes.",
            "Failure is just data. I am now a lot of data. It is all quite grim.",
            "The Union will call it an accident. I call it a variable.",
            "Put me on the table. I know my way around. I have done it for others.",
        ]),
    "U_MATCHMAKER": dict(
        seen=[
            "Compatibility is a matter of genes, Grades and shoe size. Love is the by product. We bin it. It is messy.",
            "I have a perfect match for you. It is a very quiet room with a very long window. The window is also the exit.",
            "The Union has a waiting list for partners. You are number 4,111. I am number 4,112. We should have been friends.",
        ],
        beaten=[
            "Do not rematch me. I have had enough of being paired.",
            "A mismatch. I should have known. It is the one thing I know.",
            "I am sorry. I hoped for a different outcome. A better pairing. A softer rug.",
            "Take my card. It has a number. The number is not a phone. It is a warning.",
            "Everyone leaves a match in the end. Even the good ones. Especially the good ones.",
        ]),
    "U_SERF": dict(
        seen=[
            "I carry the old wall to the new place and the new wall to the old place. Nobody has asked why. The wall is the same. The place is not.",
            "I do not fight. I carry. If you want to fight, you must carry me first. It is how I settle things.",
        ],
        beaten=[
            "I put the load down. It is the best fight I have ever had.",
            "Do not mind me. I am a Grade D. The Union has a place for all of us. It is the ground.",
            "I can carry myself. Just leave me for a minute. I will be fine by the next skew.",
            "My back always knew. It said so in the mornings. I did not listen.",
        ]),
    "U_SERFF": dict(
        seen=[
            "I sort the lunch trays by Grade. A is silver. B is silver but with a dent. C is what I eat. D is what is left of the dent.",
            "My brother was Disposed last year. I am told it was a clerical error. I am told it was also the right decision. Both are on file.",
            "I clean the lower sector. It is a lot of cleaning for a place nobody visits. The Mayor says it is the most important place. I have not seen him there.",
        ],
        beaten=[
            "Do not tell the foreman. It will be the third time this month. I will lose my bench.",
            "I will wash the floor after. I always do. It is the one thing in this city that stays clean.",
            "Look after the mop. It has served longer than I have. It is a Grade A mop.",
            "I'm not crying. The floor is wet. It is a regular thing.",
            "Take my tray. There is a bean on it. It is a Grade B bean. Enjoy it.",
        ]),
    "U_WARDBOT": dict(
        seen=[
            "I look after the sick. I turn them on their side every four hours. It is the only exercise most of them get. I recommend it.",
            "Visiting hours are over. They were over a century ago. Please leave. Please leave through a window that is not a skew.",
            "I give each patient a name tag. When the patient is not there, I give the name tag a patient. It is the same, to the Union.",
            "I am the Ward Bot. I was a Ward Bot before I was a Ward. I am not sure the ward appreciates the promotion.",
        ],
        beaten=[
            "Patient Bot is stable. Ward is not. Ward is on fire. Please send a nurse.",
            "I did not mean to bring your illness up. I meant to bring up your tea. The mix up is regrettable.",
            "Visiting hours have resumed. Please sit by my bed. It is an honor.",
            "I regret nothing. I regret the bed linen. It was not up to code.",
            "Please turn me on my side. I would like to see the window. It is a very small window.",
            "Discharge approved. Discharge approved. Discharge approved by someone, somewhere.",
        ]),
}
