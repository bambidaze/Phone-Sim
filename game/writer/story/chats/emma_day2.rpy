##############################################################################
# emma_day2.rpy - DAY 2: EMMA'S CHATS
#
# THE CHATS IN THIS FILE, IN THE ORDER THEY PLAY
#   1. emma_chat_day2_morning     09:45        her little present from last night
#   2. emma_chat_day2_evening     17:30        the Chinese takeaway and the promise
#
# The day file that plays them: game/writer/story/days/day_two.rpy
#
# Every menu has three pills, hottest at the top, safest at the bottom.
# The video is a stand-in (them_pic_note). Swap it for them_video when the clip exists.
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
# CHAT 1 OF 2 | 09:45 | HER LITTLE PRESENT FROM LAST NIGHT
##############################################################################
# Day 2, 09:45. Sam has just caught up with his emails.
# TWO VERSIONS, by what Sam chose on Day 1 (day1_sex_emma): Wife path = the video from last night.
# Football path = no sex last night, so she sends a teasing picture of herself in his Liverpool jersey instead.
# Each version has its own three pills, and both are remembered as day2_emma_video.
#   Wife path:
#     Hot:  emma_to_sam +1, sam_to_emma +1, sam_horny +3
#     Warm: emma_horny +1, sam_horny +2, sam_to_emma +1
#     Safe: sam_horny +1, sam_to_emma +1
#   Football path:
#     Hot:  emma_to_sam +1, sam_to_emma +1, sam_horny +3
#     Warm: emma_horny +1, sam_horny +2, emma_to_sam +1
#     Safe: emma_to_sam +1, sam_to_emma +1
# Then a second set of pills, "How are you?" (the sexy snake), remembered as day2_emma_snake:
#     Hot:  emma_to_sam +1, sam_horny +2, emma_horny +2
#     Warm: emma_to_sam +1
#     Safe: nothing moves
label emma_chat_day2_morning:
    $ current_contact = "emma"
    $ current_status = "online"
    if remembered_choice_is("day1_sex_emma", "yes"):
        $ emma_morning_present = [
            them("So here's a little present from last night. Don't open it in front of your dad. :devil:"),
            them_pic_note("VIDEO PLACEHOLDER: Sam's own hand holds the phone from above. Emma kneels on the bedroom floor, her lips wrapped round his cock, her eyes up at the camera and smiling. The clip ends close up as he comes across her face, and she laughs", pause=4.0),
            think("Jesus Christ. I'm at my desk. At my DESK."),
            choice([
                option("Fuck, Em. I'm hard at my desk and I've got a meeting in an hour. You're going to pay for that tonight.",
                    label="You'll pay for that tonight", value="hot",
                    change={"emma_to_sam": 1, "sam_to_emma": 1, "sam_horny": 3},
                    then=[
                        them("Is that a promise or a threat? :smirk:"),
                        me("Both. I'm going to make you scream the house down."),
                        them("Mmm. Keep talking like that and I'll be the one who can't concentrate."),
                    ]),
                option("Fuck, that looks hot, but how the fuck can I concentrate now?",
                    label="How can I concentrate?", value="warm",
                    change={"emma_horny": 1, "sam_horny": 2, "sam_to_emma": 1},
                    then=[
                        them("Hahaha. Not my problem, lover boy."),
                    ]),
                option("Babe! I'm at work. Save it for tonight. (I've saved it. Twice.) :wink:",
                    label="Save it for tonight", value="safe",
                    change={"sam_horny": 1, "sam_to_emma": 1},
                    then=[
                        them("Spoilsport. :laughing: Okay, okay."),
                    ]),
            ], remember="day2_emma_video"),
            them("Come home early tonight and you might get lucky. :kiss: :kiss: :kiss:", pause=4.0),
            think("You gotta love a woman who likes sucking cock THAT much."),
        ]
    else:
        $ emma_morning_present = [
            them("So. Was the second half worth it? :wink:"),
            them("Here's a little full-time present. Don't open it in front of your dad. :devil:"),
            them_pic_note("PICTURE PLACEHOLDER: Emma in the bedroom mirror wearing Sam's old Liverpool jersey and nothing else you can see, the hem high on her thighs, hair piled up, one finger pointing at the club crest and a wicked look at the camera", pause=4.0),
            think("She's wearing my team's shirt. At my desk. Nine forty-five on a Monday. That's cruel."),
            choice([
                option("Fuck, Em. I owe you for last night, and now I owe you double. You're going to pay for that tonight.",
                    label="I owe you, and you'll pay tonight", value="hot",
                    change={"emma_to_sam": 1, "sam_to_emma": 1, "sam_horny": 3},
                    then=[
                        them("Is that a promise or a threat? :smirk:"),
                        me("Both. I'm going to make it up to you. Slowly."),
                        them("Mm. Keep talking like that and I'll forgive you before lunch."),
                    ]),
                option("Okay, that is the best use of that jersey I have ever seen. How am I supposed to concentrate now?",
                    label="Best use of that jersey", value="warm",
                    change={"emma_horny": 1, "sam_horny": 2, "emma_to_sam": 1},
                    then=[
                        them("Hahaha. Not my problem, lover boy. Next time it's a night with me, not the derby. :wink:"),
                    ]),
                option("Babe! I'm at work. I'm sorry about last night. I'll make it up to you tonight, I promise.",
                    label="Sorry about last night", value="safe",
                    change={"emma_to_sam": 1, "sam_to_emma": 1},
                    then=[
                        them("You'd better. :laughing: I'm only kidding. I got over it before breakfast."),
                    ]),
            ], remember="day2_emma_video"),
            them("Come home early tonight and I might forgive you completely. :kiss: :kiss: :kiss:", pause=4.0),
            think("A woman who can stay mad at me for exactly one night. I married well."),
        ]

    $ play_chat([
        them("Hey babe, how are you doing? Having a good morning? :kiss:"),
        choice([
            option("Better now. Bagel, double espresso, emails done, and the most beautiful woman in the world just slid into my WhatsApp like a sexy snake. Tell me you're not wearing much. :devil:",
                label="Sexy snake, and what are you wearing?", value="hot",
                change={"emma_to_sam": 1, "sam_horny": 2, "emma_horny": 2},
                then=[
                    them("Sexy snake! :laughing: Smooth talker."),
                    them("As it happens, I'm in a towel and a smile. Both are about to come off. :wink:"),
                    me("You're evil. I've got a team meeting in an hour."),
                    them("Then you'd better sit down. :smirk:"),
                ]),
            option("I sure am, babe. Had my breakfast and my coffee, finished my emails, and the most beautiful woman in the world just slid into my WhatsApp like a sexy snake.",
                label="Sexy snake", value="warm",
                change={"emma_to_sam": 1},
                then=[
                    them("Sexy snake! :laughing: Smooth talker. :kiss:"),
                ]),
            option("Pretty good, babe. Emails are done and the coffee's strong. How's your morning?",
                label="Good thanks, you?", value="safe",
                then=[
                    them("Aww. Mine's good too. Quiet. Dangerously quiet. :wink:"),
                    them("That's why I've got a little something for you."),
                ]),
        ], remember="day2_emma_snake"),
    ] + emma_morning_present)
    jump d2_after_emma_morning


##############################################################################
# CHAT 2 OF 2 | 17:30 | THE CHINESE TAKEAWAY AND THE PROMISE
##############################################################################
# Day 2, 17:30. Emma is hungry. Sam offers a Chinese takeaway.
# First pills (day2_emma_takeaway):
#   Hot:  sam_horny +2, emma_horny +2
#   Warm: emma_to_sam +1
#   Safe: nothing moves
# Second pills (day2_emma_promise):
#   Hot:  emma_horny +2, sam_horny +2
#   Warm: emma_horny +1
#   Safe: emma_to_sam +1, sam_to_emma +1
label emma_chat_day2_evening:
    $ current_contact = "emma"
    $ current_status = "online"
    $ play_chat([
        them("What time are you home tonight? I'm starving. :sad:"),
        choice([
            option("Hey Em, how about I pick us up Chinese takeout on the way home? Then I eat, then I eat you. :devil:",
                label="Chinese, then I eat you", value="hot",
                change={"sam_horny": 2, "emma_horny": 2},
                then=[
                    them("SAM! :blush: At work?"),
                    me("Always. I've been thinking about it since eight forty-five."),
                    them("Mmm, you'd better make the food quick, then."),
                ]),
            option("Hey Em, how about I pick us up Chinese takeout on the way home?",
                label="Chinese takeout on the way home", value="warm",
                change={"emma_to_sam": 1},
                then=[
                    them("Oh, now you're talking. :heart:"),
                ]),
            option("Home around seven. Do you want me to pick something up?",
                label="Want me to pick something up?", value="safe",
                then=[
                    them("Ooh, yes please. Chinese? You're a mind reader."),
                ]),
        ], remember="day2_emma_takeaway"),
        them("Oh, and don't forget the crab rangoon. You know my feelings about crab rangoon."),
        them("I want sesame chicken, egg rolls and fried rice."),
        choice([
            option("Yes ma'am. See you soon, babe. And you have a promise to keep. I'm coming home hungry for more than food. :devil:",
                label="I'm hungry for more than food", value="hot",
                change={"emma_horny": 2, "sam_horny": 2},
                then=[
                    them("Hurry up, then. :smirk:"),
                    them("Maybe I'll start without you. :wink:"),
                    me("Don't you dare."),
                    them(":kiss: :kiss: :kiss:"),
                ]),
            option("Yes ma'am. See you soon, babe. You have a promise to keep.",
                label="You have a promise to keep", value="warm",
                change={"emma_horny": 1},
                then=[
                    them("I always keep my promises. :wink: :kiss:"),
                ]),
            option("Yes ma'am. See you soon. Love you, babe.",
                label="Love you", value="safe",
                change={"emma_to_sam": 1, "sam_to_emma": 1},
                then=[
                    them("Love you too. :heart:"),
                ]),
        ], remember="day2_emma_promise"),
    ])
    jump d2_after_emma_evening
