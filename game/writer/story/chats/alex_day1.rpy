##############################################################################
# alex_day1.rpy - DAY 1: ALEX'S CHAT
#
# THE CHATS IN THIS FILE, IN THE ORDER THEY PLAY
#   1. alex_chat_day1             19:50        Alex shows Sam the new hire, then confesses his side piece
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
# CHAT 1 OF 1 | 19:50 | ALEX SHOWS SAM THE NEW HIRE, THEN CONFESSES HIS SIDE PIECE
##############################################################################
# Day 1, evening. Alex shows Sam the new hire, then confesses his side piece.
# The player picks how Sam reacts. Every path joins up at "Goodnight Romeo".
#   disapprove: nothing moves
#   neutral:    nothing moves
#   approve:    sam_corruption +1, bethany_to_sam +1, alex_attraction +1 (the
#               bethany_to_sam point is what brings her friend request at 20:17,
#               day_one.rpy)
label alex_chat_day1:
    $ current_contact = "alex"
    $ current_status = "online"
    $ play_chat([
        them("Hey <sam_nm>, did you sit in on the interview with the new hire?"),
        me("No man, I was on vacation. My father handled the interview."),
        them("Ah, that's right. Well, you need to see this."),
        them_pic("megan_1", "Check her out."),
        them("She's a total babe. Look at that lovely red hair!"),
        them("I think I'm falling in love."),
        me("You always do, brother. You always do."),
        me("Say hi to <barbara_nm> for me."),
        them("<barbara_nm> who? All I can see is red hair and green eyes!", pause=4.0),
        think("She's a pretty girl. I just hope <alex_nm> behaves himself."),
        them("Okay, okay. Between you and me, <barbara_nm> isn't the only woman in my life right now."),
        me("What do you mean?"),
        them("Bethany. I met her a few weeks ago. Well... see for yourself."),
        them_pic("bethany_1", "Don't tell a soul."),
        them("<barbara_nm> thinks I'm at the gym on Thursdays. Don't judge me."),
        choice([
            option("She's gorgeous.", value="approve",
                change={"sam_corruption": 1, "bethany_to_sam": 1, "alex_attraction": 1},
                then=[
                    me("Your secret's safe with me."),
                    them("I knew you'd get it. You're a legend."),
                    me("Just don't get caught, Romeo."),
                ]),
            option("Not my business, man.", value="neutral",
                then=[
                    them("Good man. I knew I could trust you."),
                    me("Your secret's safe. I just don't want to know the details."),
                ]),
            option("Man, that's a really bad idea.", label="That's a really bad idea", value="disapprove",
                then=[
                    them("Relax, nobody's getting hurt."),
                    me("Somebody always gets hurt, <alex_nm>."),
                    them("Yeah, yeah. Message received."),
                ]),
        ]), 
        me("Goodnight Romeo. See you in the office on Monday. Try not to drool on her, please."),
        them("Night buddy.", pause=1.5),
    ])
    # Return to the day controller
    jump d1_after_alex
