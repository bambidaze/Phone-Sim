##############################################################################
# megan_day2.rpy - DAY 2: MEGAN'S CHATS
#
# THE CHATS IN THIS FILE, IN THE ORDER THEY PLAY
#   1. megan_chat_day2            about 15:10  she thanks Sam, they get to know each other, she asks to add him on InstaGab
#   2. megan_chat_day2_evening    about 20:20  she has been looking at his InstaGab, and asks a clever question
#
# The day file that plays them: game/writer/story/days/day_two.rpy
#
# Megan is the new head of the AI department, very clever, dry and polite. Her
# flirting is gentle. She is first a contact in Day 2 (writer_game_setup.rpy).
#
# THE LINES YOU USE (the full list is at the top of chat_helpers.rpy)
#   them("text"),                the other person sends a message
#   me("text"),                  the player sends a message
#   think("text"),               the player's private thought
#   them_pic("name", "words"),   a picture (the words are optional)
#   choice([option("..."), ...]) reply buttons; change={...} moves counters
#                                (the guide is at the top of chat_choices.rpy)
#   <sam_nm> <emma_nm> <tammy_nk> ...   the names the player chose
# Every line inside a chat ends with a comma. Typing dots, pauses and times
# are automatic.
#
# HOW A CHAT WORKS
#   1. It is a label that starts with   $ current_contact = "emma"
#   2. It plays its lines with           $ play_chat([ ... ])
#   3. It ends by jumping back to the day file, which moves the clock on.
#
# IF SOMETHING GOES WRONG
#   Look at the line the error names AND the lines just above it. The usual
#   causes: a missing comma, a missing quote mark, a missing bracket. The user
#   manual has a full rescue guide under "When something goes wrong".
##############################################################################

##############################################################################
# CHAT 1 OF 2 | about 15:10 | SHE THANKS SAM AND ASKS TO ADD HIM ON INSTAGAB
##############################################################################
# Day 2, about 15:10. Megan thanks Sam, then asks to add him on InstaGab.
# After the chat, her friend request arrives (day_two.rpy, d2_megan_request).
# HOW THIS CHAT WORKS (a conversation is a chain of choices, each one a step on a path)
#   Sam leans in (Hot), stays friendly (Warm) or stays professional (Safe). Megan reads him
#   and makes her own move, and the pills after that depend on what she did. She is feeling
#   him out: every Hot line has a harmless reading, so nobody's apple cart is upset.
#     Exchange 1  (day2_megan_x1)  the car park and the van, "you made the room easier"
#     Exchange 2  (day2_megan_x2)  "do you have a tell?"          (Hot and Warm paths)
#     Exchange 3  (day2_megan_x3)  "what should I read into that?" (only after Hot in exchange 2)
#                                  Hot: the ADHD line, then the air-conditioning joke
#                                  (day2_megan_ac), then the reports "by text, or by DM"
#                                  (day2_megan_report)
#   Then the InstaGab ask (day2_megan_add), the confession and "what did you find?"
#   (day2_megan_peek1), the sunhat and the dare (day2_megan_peek2), and her sign-off
#   with the Dublin necklace story left unfinished (day2_megan_end).
#   megan_heat counts his Hot or Warm picks in exchanges 1 to 3 (0 to 3). It words the ask
#   and the sign-off. The dare only comes if he was Hot in all three (megan_all_hot).
# What moves (most Sam can earn in this chat is megan_to_sam +2, sam_attraction_megan +2):
#   Exchange 1 Hot: sam_attraction_megan +1.   Exchange 2 Hot: megan_to_sam +1.
#   InstaGab Hot (the confession): megan_to_sam +1, sam_attraction_megan +1.
#   InstaGab Warm (bad decisions): megan_to_sam +1.   Everything else moves nothing.
# Sam's thoughts about her body show only when he is restless (sam_horny 40 or more);
# the extra one after the dare needs urgent (70 or more).
# Chat 2 (the evening) reads these remembered picks to call back what happened.

default megan_heat = 0

label megan_chat_day2:
    $ current_contact = "megan"
    $ current_status = "online"

    # ---- The air-conditioning beat (reached only by a Hot answer to "what should I read into that?") ----
    $ megan_report = choice([
        option("I'll report back regularly. In detail. Would you like the written reports emailed, or by text?",
            label="I'll report back. In detail", value="hot",
            then=[
                them("Oh, I think by text will be just fine, Sam. Or by DM."),
            ]),
        option("I'll keep you posted.",
            label="I'll keep you posted", value="warm",
            then=[
                them("Please do. I like to know how things are going."),
            ]),
        option("I'll let you know what facilities say.",
            label="I'll tell you what facilities say", value="safe",
            then=[
                them("Thank you. That would be helpful."),
            ]),
    ], remember="day2_megan_report")

    $ megan_ac = choice([
        option("Good thinking. Facilities will hear about it first thing. We should keep a log of when it flares up, in case it's a recurring fault.",
            label="Good thinking. We should keep a log", value="hot",
            then=[
                them("Then it's an ongoing fault. Be sure to keep me informed. Strictly professionally. :)", pause=3.5),
                megan_report,
            ]),
        option("Very likely the air conditioning. I'll get facilities on it first thing.",
            label="Very likely the air conditioning", value="warm",
            then=[
                them("Thank you. Facilities first, then. And if the lapses carry on, we'll know it wasn't the air conditioning."),
            ]),
        option("Possibly. I'll ask facilities to check it.",
            label="Possibly. I'll ask facilities", value="safe",
            then=[
                them("Thank you. Please do. I'd hate for anyone to be uncomfortable."),
            ]),
    ], remember="day2_megan_ac")

    # ---- Exchange 3: "What should I read into that?" Sam gives a compliment, at three levels ----
    $ megan_x3 = choice([
        option("When you walked in my ADHD woke up. I've had trouble concentrating on work ever since.",
            label="When you walked in my ADHD woke up", value="hot",
            then=[
                think("Passed off as a joke. Mostly."),
                them("Is that a diagnosis or a compliment?"),
                them("I'll take it as both. It's the nicest thing anyone's said to me all week.", pause=3.0),
                them("I do have to admit there was something about the room earlier. I had trouble concentrating too, at some points."),
                them("Maybe we should have the air conditioning checked. It might have got a little too hot in there, and that would explain the lapses. What do you think, Sam?", pause=4.0),
                megan_ac,
            ]),
        option("That you're easy to listen to. I wasn't bored for a second.",
            label="You're easy to listen to", value="warm",
            then=[
                them("That's a lovely thing to say. Thank you."),
            ]),
        option("That it was a long day and I was listening.",
            label="It was a long day. I was listening", value="safe",
            then=[
                them("Then I'll take it as a quiet compliment. Thank you."),
            ]),
    ], remember="day2_megan_x3")

    # ---- Exchange 2: "Do you have a tell?" ----
    $ megan_x2 = choice([
        option("I go quiet when I'm interested. People mistake it for boredom.",
            label="I go quiet when I'm interested", value="hot",
            change={"megan_to_sam": 1},
            then=[
                think("I've never said that out loud. Why did I say it to her?"),
                them("Quiet when you're interested. That will make board meetings very informative."),
                them("You were quiet this afternoon. What should I read into that?", pause=3.5),
                megan_x3,
            ]),
        option("I tap the table when I'm thinking. My father calls it the sound of a man calculating.",
            label="I tap the table when I'm thinking", value="warm",
            then=[
                them("A calculating man. I'll watch the table in the meetings, then."),
                them("You made today easier than it should have been. I won't forget that."),
            ]),
        option("I'm told I check my watch. It's habit, not boredom.",
            label="I check my watch", value="safe",
            then=[
                them("Then I'll consider myself warned. Thank you for being straight with me."),
            ]),
    ], remember="day2_megan_x2")

    # ---- Exchange 1 and the whole conversation ----
    $ play_chat([
        them("Hi <sam_nm>. Thank you for your time today. I really appreciated it."),
        them("Your father is a generous host. A little overwhelming, but generous."),
        them("I rehearsed my introduction in the car park this morning. Out loud. Twice."),
        them("A man in a van watched the whole thing."),
        them("I'm telling you because you made the room easier today. I noticed.", pause=3.5),
        choice([
            option("I'd have paid to hear that introduction. The man in the van got the best seat in the house.",
                label="I'd have paid to hear it", value="hot",
                change={"sam_attraction_megan": 1},
                then=[
                    think("That came out warmer than I meant it to."),
                    them("You'd have been a harsh critic. I speak too fast when I'm nervous."),
                    them("You didn't look at me like someone being assessed. That's rarer than you'd think.", pause=3.5),
                    if_counter("sam_horny", at_least=40, then=[
                        think("Assessed. If she knew what I was assessing. Tits first, if I'm honest."),
                    ]),
                    them("I also touch my necklace when I'm nervous. Someone pointed it out in Dublin and I've never recovered."),
                    if_counter("sam_horny", at_least=40, then=[
                        think("She's wearing a necklace. I'm looking at the cleavage it points to. In my head. It's a text. I'm fine."),
                    ]),
                    them("Do you have a tell? Something people can see before you say anything?"),
                    megan_x2,
                ]),
            option("I'm glad. Nobody would have guessed you'd rehearsed.",
                label="Nobody would have guessed", value="warm",
                then=[
                    them("Good. I'll keep the van man's testimony out of the record."),
                    them("I speak too fast when I'm nervous, and I touch my necklace. Someone pointed it out in Dublin and I've never recovered."),
                    them("Do you have a tell?"),
                    megan_x2,
                ]),
            option("That's good to hear. Welcome to the team.",
                label="Welcome to the team", value="safe",
                then=[
                    them("Thank you, <sam_nm>. I'll keep the van man to myself in future."),
                ]),
        ], remember="day2_megan_x1"),
    ])

    # How warm did he get? One point for each Hot or Warm pick in the three main exchanges.
    $ megan_heat = 0
    $ megan_all_hot = False
    python:
        for megan_key in ("day2_megan_x1", "day2_megan_x2", "day2_megan_x3"):
            if remembered_choice(megan_key) in ("hot", "warm"):
                megan_heat += 1
        megan_all_hot = all(remembered_choice(k) == "hot" for k in ("day2_megan_x1", "day2_megan_x2", "day2_megan_x3"))
        remember_choice("day2_megan_all_hot", "yes" if megan_all_hot else "no")
    if remembered_choice("day2_megan_report") == "hot":
        $ megan_ask = "Since I mentioned DMs: your InstaGab is on the company profile. Would you mind if I added you?"
    elif megan_heat >= 3:
        $ megan_ask = "Before I lose my nerve: your InstaGab is on the company profile. Would you mind if I added you?"
    elif megan_heat >= 1:
        $ megan_ask = "By the way, your InstaGab is on the company profile. Would you mind if I added you?"
    else:
        $ megan_ask = "One practical thing. Your InstaGab is on the company profile. Would it be all right if I added you? It would help me learn who's who outside the meetings."

    # The dare only comes if he was Hot in all three main exchanges.
    if megan_all_hot:
        $ megan_dare = [
            them("Careful, Sam. I have an active imagination and a very professional job."),
            them("...", pause=3.0),
            them("Add me first. Then we'll see how brave you are.", pause=3.5),
            if_counter("sam_horny", at_least=40, then=[
                think("Brave. Right now I'm a lot of things, and brave is the polite one. Hard is another one."),
            ]),
            if_counter("sam_horny", at_least=70, then=[
                think("I'm so wound up that a text about a necklace is making me hard at my desk. Not a good state before a board meeting."),
            ]),
        ]
    else:
        $ megan_dare = [
            them("Careful, Sam. I have an active imagination and a very professional job."),
            them("I'll send the request now. Please don't read too much into the sunhat."),
        ]

    # ---- The InstaGab ask. Hot is the confession, Warm the coffee-and-bad-decisions joke, Safe the plain answer ----
    $ megan_peek2 = choice([
        option("I'm not much of a gentleman. The sunhat is a strong look, though. The rest I'm still thinking about.",
            label="Not much of a gentleman", value="hot",
            then=[
                think("I know exactly what I'm doing. That's the worst part."),
            ] + megan_dare),
        option("Then I'll be a gentleman. The sunhat gets full marks, though.",
            label="The sunhat gets full marks", value="warm",
            then=[
                them("Full marks. I'm having that framed."),
                them("I'll send the request now."),
            ]),
        option("Understood. Send the request whenever you're ready.",
            label="Send it whenever you're ready", value="safe",
            then=[
                them("Thank you. Back to being professional, then. Until the next meeting."),
            ]),
    ], remember="day2_megan_peek2")

    $ megan_peek1 = choice([
        option("A beach holiday. Greece, I think. Very professional sunhat.",
            label="A beach holiday. Very professional sunhat", value="hot",
            then=[
                them("The sunhat was doing a lot of heavy lifting. And a gentleman wouldn't mention the rest.", pause=3.5),
                if_counter("sam_horny", at_least=40, then=[
                    think("Greece. Sunhat. Sand. A bikini I'm not going to think about, and I'm thinking about those boobs in it."),
                ]),
                megan_peek2,
            ]),
        option("Mostly conference photos. You looked very organised.",
            label="Conference photos. Very organised", value="warm",
            then=[
                them("Organised is the kindest word for it. I'll send the request now, so you can stop lurking."),
            ]),
        option("Only briefly. I wanted to know who I'd be working with.",
            label="I wanted to know who I'd work with", value="safe",
            then=[
                them("Very sensible. I'll send it now, properly this time, so nobody has to chicken out."),
            ]),
    ], remember="day2_megan_peek1")

    $ play_chat([
        them(megan_ask),
        choice([
            option("Funny you ask. I found yours the day I heard you were joining. I got as far as the Add button and chickened out.",
                label="I found yours first, and chickened out", value="hot",
                change={"megan_to_sam": 1, "sam_attraction_megan": 1},
                then=[
                    think("I just said that out loud."),
                    them("You chickened out."),
                    them("Sam. I've been in this building for one day and you've already been through my photographs.", pause=3.5),
                    them("I'm choosing to be flattered. Cautiously."),
                    them("What did you find? I should know what my public record says."),
                    megan_peek1,
                ]),
            option("Not at all, <megan_nm>. Fair warning, my feed is mostly coffee and bad decisions. :wink:",
                label="Fair warning, bad decisions", value="warm",
                change={"megan_to_sam": 1},
                then=[
                    them("Bad decisions are my specialty. I do research on them."),
                    them("I'll be careful not to like anything too enthusiastically. It might look unprofessional. :smile:", pause=4.0),
                    think("Don't smile at the phone. Don't smile at the phone."),
                ]),
            option("Of course. It's in the company profile for a reason.",
                label="It's in the profile for a reason", value="safe",
                then=[
                    them("Fair point. I'll send it now."),
                ]),
        ], remember="day2_megan_add"),
    ])

    # ---- How she signs off (she ends it first, while it is still going well) ----
    if megan_heat >= 2:
        $ play_chat([
            them("I should go and pretend to be productive. You've made that surprisingly difficult."),
            them("I'll tell you the Dublin necklace story one day. It's a good one. :)", pause=3.5),
            choice([
                option("I'm going to hold you to that.",
                    label="I'm going to hold you to that", value="hot",
                    then=[
                        them(":fire:", pause=2.5),
                        them("You promise?"),
                        them(":laughing: :laughing: :laughing:", pause=3.0),
                        me("Then I look forward to it."),
                        them("Speak soon, Sam. :)"),
                    ]),
                option("I'll look forward to it.",
                    label="I'll look forward to it", value="warm",
                    then=[
                        them("So will I, now."),
                    ]),
                option("Good luck with the rest of the day.",
                    label="Good luck with the rest of the day", value="safe",
                    then=[
                        them("Thank you. And you."),
                    ]),
            ], remember="day2_megan_end"),
            think("Well. She is interesting."),
            think("Hmm. I wonder if she has any bikini shots. :devil:"),
        ])
    elif megan_heat == 1:
        $ play_chat([
            them("I'd better let you get on. Thanks again, Sam."),
            think("Well. She is interesting."),
            think("Hmm. I wonder if she has any bikini shots. :devil:"),
        ])
    else:
        $ play_chat([
            think("Hmm. I wonder if she has any bikini shots. :devil:"),
        ])
    jump d2_megan_request


##############################################################################
# CHAT 1B | about 16:40 | HER SHORT MESSAGE AFTER THE CHAT
##############################################################################
# A little later she sends a quick message. How warm it is depends on how warm Sam was in
# the chat above (megan_heat, and whether he was Hot in all three main exchanges). No points
# move here; the pick is remembered as day2_megan_late.
# The day file that plays it: day_two.rpy (d2_megan_late_notify).
label megan_chat_day2_late:
    $ current_contact = "megan"
    $ current_status = "online"
    if megan_all_hot:
        $ megan_late_opening = [
            them("Talking with you was more fun than I thought it would be."),
            them("I'm looking forward to getting to know you.", pause=3.5),
            them("I haven't forgotten I promised you a story. :)"),
        ]
        $ megan_late_hot = "It was more fun than I expected too. I'm looking forward to getting to know you as well, Megan."
        $ megan_late_warm = "Me too. It was a good first day."
        $ megan_late_safe = "Glad to hear it. See you tomorrow."
        $ megan_late_r_hot = [them("Good. Then I haven't misjudged it. See you tomorrow, Sam. :)")]
        $ megan_late_r_warm = [them("It was. See you tomorrow, Sam.")]
        $ megan_late_r_safe = [them("See you tomorrow.")]
    elif megan_heat >= 2:
        $ megan_late_opening = [
            them("Talking with you was more fun than I expected. Thank you for that."),
        ]
        $ megan_late_hot = "It was for me too. Thank you for the company, Megan."
        $ megan_late_warm = "Glad to hear it. It was a good first day."
        $ megan_late_safe = "Glad to hear it. See you tomorrow."
        $ megan_late_r_hot = [them("Good. See you tomorrow, Sam.")]
        $ megan_late_r_warm = [them("It was. See you tomorrow, Sam.")]
        $ megan_late_r_safe = [them("See you tomorrow.")]
    elif megan_heat == 1:
        $ megan_late_opening = [
            them("Thanks again for today. You made a first day much easier."),
        ]
        $ megan_late_hot = "Anytime. I enjoyed it, Megan."
        $ megan_late_warm = "Glad to help. See you tomorrow."
        $ megan_late_safe = "You're welcome."
        $ megan_late_r_hot = [them("Thank you, Sam. See you tomorrow.")]
        $ megan_late_r_warm = [them("See you tomorrow.")]
        $ megan_late_r_safe = [them("Thank you, Sam.")]
    else:
        $ megan_late_opening = [
            them("Thank you again for today. I'm glad to be part of the team."),
        ]
        $ megan_late_hot = "I enjoyed meeting you, Megan."
        $ megan_late_warm = "Glad to have you. See you tomorrow."
        $ megan_late_safe = "You're welcome."
        $ megan_late_r_hot = [them("Thank you, Sam. See you tomorrow.")]
        $ megan_late_r_warm = [them("See you tomorrow, Sam.")]
        $ megan_late_r_safe = [them("Thank you.")]
    $ play_chat(megan_late_opening + [
        choice([
            option(megan_late_hot, label="Same here", value="hot",
                then=megan_late_r_hot),
            option(megan_late_warm, label="Glad to hear it", value="warm",
                then=megan_late_r_warm),
            option(megan_late_safe, label="See you tomorrow", value="safe",
                then=megan_late_r_safe),
        ], remember="day2_megan_late"),
    ])
    jump d2_after_megan_late


##############################################################################
# CHAT 2 OF 2 | about 20:20 | SHE HAS BEEN LOOKING AT HIS INSTAGAB, AND ASKS A CLEVER QUESTION
##############################################################################
# Day 2, about 20:20, after dinner. Megan writes again, because she has been looking at
# Sam's InstaGab. (If Sam declined her request she says so, and the rest is the same.)
# She is very clever, and she asks Sam a smart question about his father's company.
#   photo, Hot:  megan_to_sam +2, sam_attraction_megan +2
#   photo, Warm: megan_to_sam +1, sam_attraction_megan +1
#   photo, Safe: nothing moves
#   idea,  Hot:  sam_corruption +1, megan_to_sam +2, sam_attraction_megan +1
#   idea,  Warm: megan_to_sam +1
#   idea,  Safe: nothing moves
label megan_chat_day2_evening:
    $ current_contact = "megan"
    $ current_status = "online"
    if remembered_choice("day2_megan_ig") == "accept":
        $ megan_open = [
            them("Apologies for the late message, <sam_nm>."),
            them("You looked at my InstaGab first, so I felt entitled to look at yours. Strictly fair."),
            them("I liked one of your pictures. I'd like it noted that you started it."),
        ]
        if remembered_choice("day2_megan_all_hot") == "yes" and remembered_choice("day2_megan_peek2") == "hot":
            $ megan_open = megan_open + [them("You accepted my request, so I'm counting that as brave.")]
        if megan_heat >= 2:
            $ megan_open = megan_open + [them("I haven't forgotten: I'll tell you the Dublin necklace story soon. It deserves a better audience than a phone.")]
    else:
        $ megan_open = [
            them("Apologies for the late message, <sam_nm>."),
            them("I notice you haven't answered my friend request. I'm choosing to believe you've been busy."),
            them("It isn't important. I'd just like it noted that I asked nicely. :smile:"),
        ]
    $ play_chat(megan_open + [
        think("It's eight o'clock at night. She's thinking about me, and I'm sitting on my own couch. I'm married, and I know I'm married."),
        choice([
            option("Started it? I'll allow it. I'm glad it was that picture and not the one of me asleep on the couch. :wink:",
                label="I'll allow it. Glad it wasn't the couch", value="hot",
                change={"megan_to_sam": 2, "sam_attraction_megan": 2},
                then=[
                    them("The one asleep on the couch. I've seen it. It was very flattering."),
                    them("I'm teasing. There isn't one. But now I'm curious. :smile:"),
                ]),
            option("Ha. I'll allow it. Just this once.",
                label="I'll allow it, just this once", value="warm",
                change={"megan_to_sam": 1, "sam_attraction_megan": 1},
                then=[
                    them("Generous. I'll try to deserve it."),
                ]),
            option("No problem. It was a vacation picture. I'd forgotten it was there.",
                label="It was a vacation picture", value="safe",
                then=[
                    them("A lovely holiday, I imagine."),
                ]),
        ], remember="day2_megan_photo"),
        them("Can I ask you something less frivolous? You grew up around your father's company. I've been there for one day."),
        them("Does it need artificial intelligence? Or does it only want it, because everyone else has some?"),
        choice([
            option("Honestly? I think it needs you. I'd love to hear what you'd do with a free hand. Over a coffee, maybe. :smile:",
                label="It needs you. Over coffee, maybe?", value="hot",
                change={"sam_corruption": 1, "megan_to_sam": 2, "sam_attraction_megan": 1},
                then=[
                    them("A coffee. That's a very reasonable proposal."),
                    them("I'll bring a whiteboard. You'll hate me within the hour."),
                    me("I doubt that."),
                    them("We'll see. :smile:"),
                ]),
            option("Both, I think. Come and show me which one.",
                label="Both. Show me which", value="warm",
                change={"megan_to_sam": 1},
                then=[
                    them("That is exactly the right answer. I'll prepare a short demonstration."),
                ]),
            option("I think that's a question for the board, <megan_nm>.",
                label="One for the board", value="safe",
                then=[
                    them("Diplomatic. You've been listening to your father."),
                ]),
        ], remember="day2_megan_idea"),
        them("Thank you for being kind to me today, <sam_nm>. It matters more than you'd think."),
        them("Goodnight. I find I'm looking forward to Tuesday.", pause=4.0),
        think("So am I. That's the problem."),
        think("<emma_nm> is on the couch next to me, eating the last of the crab rangoon. And I'm smiling at another woman's message."),
    ])
    jump d2_after_megan_evening
