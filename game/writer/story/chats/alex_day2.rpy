##############################################################################
# alex_day2.rpy - DAY 2: ALEX'S LUNCH CHAT
#
# THE CHATS IN THIS FILE, IN THE ORDER THEY PLAY
#   1. alex_chat_day2_lunch       12:30        Alex is about to chat up Megan; Sam tells a white lie about Bethany
#
# The day file that plays them: game/writer/story/days/day_two.rpy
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
# CHAT 1 OF 1 | 12:30 | ALEX IS ABOUT TO CHAT UP MEGAN; SAM TELLS A WHITE LIE ABOUT BETHANY
##############################################################################
# Day 2, 12:30. Two sets of pills, hottest first.
# The white lie about Bethany (day2_alex_lie):
#   Hot:  sam_corruption +2, bethany_to_sam +1, alex_attraction +1
#   Warm: alex_friendship +1
#   Safe: nothing moves
# "It's all lust" (day2_alex_lust):
#   Hot:  sam_corruption +1, alex_attraction +1
#   Warm: sam_corruption +1
#   Safe: alex_friendship +1, sam_jealousy -1
label alex_chat_day2_lunch:
    $ current_contact = "alex"
    $ current_status = "online"
    $ play_chat([
        them("Yo. You alive? Not a peep from you all morning."),
        me("Hey <alex_nm>, what time did you say the new hire was coming over?"),
        them("Dude, she's here already. Your father's been sitting talking her ears off for three hours."),
        me("Oh Jesus. Poor woman. I hope she survives. :shocked:"),
        them(":laughing: I think she'll be okay, dude. For a line I thought I'd be next to chat her up."),
        them("By the way, what did you say to <bethany_nk> last night? She was talking nicely about you.", pause=4.0),
        think("Careful. A little white lie never hurt anyone."),
        choice([
            option("She hit me up on InstaGab last night, saying real nice things about you. Her words: 'He's good in the sack, even if he's uglier than a dead dog.' :laughing:",
                label="Quote her, dead dog and all", value="hot",
                change={"sam_corruption": 2, "bethany_to_sam": 1, "alex_attraction": 1},
                then=[
                    them("Now the sack comment I can believe. But the dead dog is all you, bro!!"),
                    me("You caught me. :laughing:"),
                ]),
            option("She hit me up on InstaGab last night. She said real nice things about you.",
                label="Said nice things about you", value="warm",
                change={"alex_friendship": 1},
                then=[
                    them("Ha! I knew it. I'm a catch."),
                    me("You caught me. But yeah, she seems nice."),
                ]),
            option("Barely anything. She said hi, I said hi. That was it.",
                label="She just said hi", value="safe",
                then=[
                    them("Hm. She was talking about you like it was more than hi."),
                    me("You caught me. Fine. She said you were nice."),
                ]),
        ], remember="day2_alex_lie"),
        them("Right. I'm going to ask her about it tonight. Hear it from her own mouth.", pause=4.0),
        think("Shit. I've just built a trap, and I walked straight into it."),
        me("Anyway, watch you don't go falling in love, though. You've got a little wife at home."),
        them("Oh, what I'm doing with <bethany_nk> has got nothing to do with love, dude."),
        them("It's all lust. Hehe."),
        choice([
            option("Lust is a hell of a drug, <alex_nm>. I won't judge you. :smirk:",
                label="Lust is a hell of a drug", value="hot",
                change={"sam_corruption": 1, "alex_attraction": 1},
                then=[
                    them("That's the spirit! You're a good man, <sam_nm>.", pause=4.0),
                    think("I should have said something about <barbara_nm>. I didn't. That tells me something about myself."),
                ]),
            option("Whatever you say, man. Just don't get caught.",
                label="Just don't get caught", value="warm",
                change={"sam_corruption": 1},
                then=[
                    them("I never get caught. :wink:"),
                ]),
            option("Man, <barbara_nm>'s a good woman. Be careful with her.",
                label="Be careful with Barbara", value="safe",
                change={"alex_friendship": 1, "sam_jealousy": -1},
                then=[
                    them("I know, I know. I'm being careful."),
                    them("...I think."),
                ]),
        ], remember="day2_alex_lust"),
        them("Fuck, your dad's calling me in. Time to meet the redhead. Wish me luck!!"),
        me("Good luck, Romeo.", pause=4.0),
        think("That man's nuts. But maybe we need to be, in this life. I feel for his wife, though."),
    ])
    jump d2_after_alex
