##############################################################################
# emma_day1.rpy - DAY 1: EMMA'S CHATS
#
# THE CHATS IN THIS FILE, IN THE ORDER THEY PLAY
#   1. emma_chat_day1_outfit      14:00        she asks which outfit to buy
#   2. emma_chat_day1_bath        about 18:40  she messages from her hot bath (the househusband and maid's outfit banter)
#   3. emma_chat_day1             21:30        she tempts Sam upstairs (the wife or football choice)
#   4. emma_chat_night1           about 23:05  she asks for a glass of water, then the low battery thought
#
# The day file that plays them: game/writer/story/days/day_one.rpy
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
# CHAT 1 OF 4 | 14:00 | SHE ASKS WHICH OUTFIT TO BUY
##############################################################################
# Day 1, 2pm. Emma is out shopping with Tammy and asks which outfit to buy.
# The player picks one. Every path joins up again after the choice.
#   outfit 1 (first):  tammy_to_sam +1, wife_sharing +1
#   outfit 2 (second): nothing moves
#   outfit 3 (third):  emma_to_sam +1
label emma_chat_day1_outfit:
    $ current_contact = "emma"
    $ current_status = "online"
    $ play_chat([
        them("<sam_nk>, honey, I need your help."),
        them("I can't decide which outfit to get... <tammy_nm>'s trying to talk me into the first one, but I'm not sure I can get away with it, I'm not 19 any more."),
        them("I like the second option. I need your input babe."),
        them_pic("emma_outfit_1", "This is kinda daring, but I love how it makes my legs look. :blush:"),
        them_pic("emma_outfit_2", "Does my butt look big in this?"),
        them_pic("emma_outfit_3", "I'm really not sure about this one, I think it's too young for an old girl like me."),
        choice([
            option("The first one.", value="first",
                change={"tammy_to_sam": 1, "wife_sharing": 1},
                then=[
                    them("Are you sure honey? It's kinda daring."),
                    me("You're a babe, you've got this."),
                ]),
            option("The second one.", value="second",
                then=[
                    them("Haha, I know why you like this one. You have some kind of weird addiction to my butt."),
                    me("Yup, and I have no shame about it!"),
                ]),
            option("The third one.", value="third",
                change={"emma_to_sam": 1},
                then=[
                    them("Really <sam_nk>?! You still think I'm in my 20s, don't you!..."),
                    them("I think I'm going for option 2. Sorry babe, but I love you for choosing it."),
                ]),
        ], remember="day1_outfit"),
    ])
    jump d1_after_outfit


##############################################################################
# CHAT 2 OF 4 | about 18:40 | SHE MESSAGES FROM HER HOT BATH
##############################################################################
# Day 1, about 18:40. Emma is home from shopping and in the bath; Sam is downstairs
# cooking dinner. She sends a picture, then calls him a househusband and he jokes
# about needing a maid's outfit. Two sets of pills, hottest first. Every path joins up
# again after each choice. The chat ends by jumping to d1_after_bath, which plays
# dinner.
# The picture is a stand-in (them_pic_note). Swap it for them_pic when it exists.
#   First pills (day1_bath_pic):
#     Hot:  emma_to_sam +1, sam_horny +2, emma_horny +1
#     Warm: emma_to_sam +1
#     Safe: nothing moves
#   Second pills (day1_maid, remembered so a later day can call back to it):
#     Hot:  emma_to_sam +1, sam_horny +2, emma_horny +2
#     Warm: emma_to_sam +1
#     Safe: nothing moves
label emma_chat_day1_bath:
    $ current_contact = "emma"
    $ current_status = "online"
    $ play_chat([
        them("Honey? Are you down there?"),
        me("In the kitchen. Dinner's on. What's up?"),
        them("Nothing. I'm lying in the hottest bath of my life and thinking how lucky I am. :blush:"),
        them("Fair warning, my feet have filed a complaint. Eight stores, babe. EIGHT. <tammy_nm> doesn't know the meaning of the word \"enough\"."),
        me("Did you leave anything in the shops?"),
        them("Only my dignity, in a fitting room. :laughing:"),
        them_pic_note("PICTURE PLACEHOLDER: Emma's bathroom. Her knees and one foot with painted toes poke out of a thick layer of bubbles, steam on the mirror behind her and a glass of white wine balanced on the edge of the tub", pause=4.0),
        think("A bath, wine, bubbles. And I'm downstairs peeling potatoes."),
        choice([
            option("Lose the bubbles or I'll burn dinner on purpose. :devil:",
                label="Show me more, or dinner burns", value="hot",
                change={"emma_to_sam": 1, "sam_horny": 2, "emma_horny": 1},
                then=[
                    them("Burn it and you're sleeping on the couch AND ordering the takeout. :devil:"),
                    them("Patience, handsome. The bubbles stay on. For now."),
                ]),
            option("Best view in the house, and I'm staring at it with a potato in my hand.",
                label="Best view in the house", value="warm",
                change={"emma_to_sam": 1},
                then=[
                    them("Romantic AND domestic. Be still my heart. :kiss:"),
                ]),
            option("Enjoy it, babe. You've earned it. Dinner in about an hour.",
                label="Enjoy it, you've earned it", value="safe",
                then=[
                    them("You're the best. Don't let it burn! :wink:"),
                ]),
        ], remember="day1_bath_pic"),
        them("Look at you, though. Cooking dinner while your wife soaks in the bath. You're quite the little househusband, <sam_nk>. :kiss:"),
        choice([
            option("If I'm the househusband, I want the uniform. Little black dress, frilly apron, stockings. Then you can inspect my work. Properly. :devil:",
                label="Give me the uniform", value="hot",
                change={"emma_to_sam": 1, "sam_horny": 2, "emma_horny": 2},
                then=[
                    them("SAM. :laughing: Get out of my head."),
                    them("I'm now picturing you bending over to dust the stairs in a frilly apron and I'm in a BATH, babe. I can't even do anything about it."),
                    me("That sounds like a you problem."),
                    them("Oh, it'll be a you problem later. Keep that apron warm. :devil:"),
                ]),
            option("Househusband, fine. But I'm going to need a maid's outfit. Frilly apron, the lot.",
                label="I'll need a maid's outfit", value="warm",
                change={"emma_to_sam": 1},
                then=[
                    them("Haha, you'd look ridiculous. And I'd pay good money to see it. :wink:"),
                ]),
            option("Househusband? I'll take it. I'm not wearing the apron though.",
                label="Not wearing the apron", value="safe",
                then=[
                    them("The apron is non-negotiable, babe. :laughing:"),
                ]),
        ], remember="day1_maid"),
        them("Right, I'm getting out before I turn into a prune. Is this meal going to be edible?"),
        me("Define edible."),
        them("Save me a plate. Ten minutes, towel on my head. Love you. xx :heart:", pause=4.0),
        think("A wife in the bath, a maid's outfit joke and chicken in the oven. Not a bad Sunday."),
    ])
    jump d1_after_bath


##############################################################################
# CHAT 3 OF 4 | 21:30 | SHE TEMPTS SAM UPSTAIRS (THE WIFE OR FOOTBALL CHOICE)
##############################################################################
# Day 1, 21:30. Emma tempts Sam upstairs. The player picks: go up, or stay
# and watch the football. Remembered as day1_sex_emma ("yes" or "no"); on "no"
# there is no InstaGab post and no water message (day_one.rpy, d1_football_night).
#   yes (Wife):     emma_to_sam +1, sam_to_emma +1; both come (orgasm for sam and emma):
#                   each one's horniness drops toward their resting level and the resting
#                   level creeps up (the rules are in writer_counters.rpy, ORGASMS)
#   no (Football):  emma_to_sam -1; emma_horny +1, sam_horny +1
label emma_chat_day1:
    $ current_contact = "emma"
    $ current_status = "online"
    $ play_chat([
        them("Hey honey, don't stay down there watching TV all night."),
        me("I was just going to watch the second half of the game, babe."),
        them("Well you could do that... :wink:"),
        them("... or you could come on up stairs and play with me. :devil:"),
        them_pic("wife_1", "Come and get me. :horny:", pause=4.0),
        think("Second half's about to kick off... but look at her."),
        choice([
            option("You know...I've gone right off this game. Heading upstairs now.", label="Wife", value="yes",
                change={"emma_to_sam": 1, "sam_to_emma": 1, "orgasm": ["sam", "emma"]},
                then=[
                    them("Good boy. :kiss:", pause=4.0),
                    think("Fuck soccer..."),
                ]),
            option("Give me till the final whistle, babe. Forty minutes, tops.", label="Football", value="no",
                change={"emma_to_sam": -1, "emma_horny": 1, "sam_horny": 1},
                then=[
                    them("Forty minutes?"),
                    them("Wow. Okay. Good to know I come second to a bunch of men chasing a ball."),
                    me("Babe, come on, it's one all, it's the derby..."),
                    them("Enjoy your match, <sam_nk>. :eyeroll:", pause=4.0),
                    think("Ouch. I'm going to pay for that."),
                ]),
        ], remember="day1_sex_emma"),
    ])
    # Return to the day controller
    jump d1_all_chats_done


##############################################################################
# CHAT 4 OF 4 | about 23:05 | SHE ASKS FOR A GLASS OF WATER, THEN THE LOW BATTERY THOUGHT
##############################################################################
# Day 1, about 23:05, Wife path only. Emma, in bed, asks for a glass of water.
# Sam brings it, we see the little video (sam_horny +3), and the last message of the
# day is the low battery thought. The chat ends by jumping to day1_end.
label emma_chat_night1:
    $ current_contact = "emma"
    $ current_status = "online"
    $ play_chat([
        them("Honey, are you still up?"),
        them("Could you bring me a glass of water when you come back? I'm parched."),
        me("Sure babe. I'm just in the bathroom, give me a minute."),
        them("Thank you, you're the best. xx :heart:"),
        add_mins(5),
        think("Hmm...she feels good."),
        them_video("emma_goodnight", change={"sam_horny": 3}),
        think("Oh, Low battery. I'd better put my phone on charge."),
    ])
    jump day1_end
