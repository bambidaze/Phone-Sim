##############################################################################
# bethany_day1.rpy - DAY 1: BETHANY'S CHATS
#
# THE CHATS IN THIS FILE, IN THE ORDER THEY PLAY
#   1. bethany_dm_night1          20:17        her InstaGab DM, after Sam accepts her friend request
#   2. bethany_wa_night1          about 20:40  her first WhatsHup message, only if Sam kept the door open
#
# The day file that plays them: game/writer/story/days/day_one.rpy
#
# Bethany's first chat is an InstaGab DM, so it ends with  app="instagab".
# The banner that brings it in is written in the day file:
#   $ ig_notify("dm", "bethany", chat="bethany_dm_night1", text="Thanks for accepting")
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
# CHAT 1 OF 2 | 20:17 | HER INSTAGAB DM, AFTER SAM ACCEPTS HER FRIEND REQUEST
##############################################################################
# Day 1, 20:17. Sam accepted her friend request (day_one.rpy, d1_bethany_request)
# while watching the football downstairs. Her interest in Sam (bethany_to_sam) goes:
# 1 (he said she's gorgeous to Alex), 4 (he accepted, +3 in day_one.rpy), then
#   the nice reply (nice): bethany_to_sam +1 = 5, so she flirts about his profile picture
#   the busy reply (busy): bethany_to_sam -1 = 3, so she just says enjoy the match
# When her picture arrives (only at 4 or more), sam_horny +2.
# Then Sam has a filthy thought and two pills, hottest first (day1_bethany_mouth):
#   Holy fuck: sam_loyalty -1, sam_corruption +1, bethany_to_sam +2
#   Wow:       bethany_to_sam +1, sam_horny +1
# Then her offer of a drink (day1_bethany_offer), and her WhatsApp number (day1_bethany_number):
#   Maybe:           sam_loyalty -1, sam_corruption +1, sam_horny +2 (she gives her number)
#   I don't think so: nothing moves, then she offers her WhatsApp:
#       Yes:         sam_loyalty -1, sam_horny +2
#       No:          nothing moves
# "Maybe" or "Yes" brings her WhatsApp chat (bethany_wa_night1) straight after.
# A short first draft: rewrite it as you like.
label bethany_dm_night1:
    $ current_contact = "bethany"
    $ current_status = "online"
    $ play_chat([
        them("Thanks for accepting my friend request, <sam_nk>. I wasn't sure you would."),
        me("Evening, Bethany. <alex_nm> mentioned you were his friend. What can I do for you?"),
        them("<alex_nm> won't stop talking about what a nice guy you are, so I got curious. Is that weird?"),
        choice([
            option("Not weird at all. Happy to chat, <bethany_nk>.", label="Happy to chat", value="nice",
                change={"bethany_to_sam": 1},
                then=[
                    them("Mm, good. I'm an impulsive girl, <sam_nk>. If I'm curious about someone I just hit the button. :wink:"),
                ]),
            option("The match is on, <bethany_nk>. Can we do this another time?", label="Match is on", value="busy",
                change={"bethany_to_sam": -1},
                then=[
                    them("Wow. Okay. Don't let me keep you from your game."),
                ]),
        ]),
        if_counter("bethany_to_sam", at_least=4,
            then=[
                them("By the way, just to say. I looked at your profile picture. :smirk:"),
                them("Your wife is one lucky girl. I'd happily spend an evening kissing those abs. Slowly. :devil: :drool:"),
                me("Jesus, <bethany_nk>. I came on here to say hello, not to have a heart attack."),
                them("Is that all it takes? You're easy, <sam_nk>. :wink:"),
                me("I'm a married man with a match on, and you're making it impossible to follow either."),
                them("Good. I like knowing I'm in your head. Imagine the trouble I could get you into. :devil:"),
                me("You're going to get me in trouble."),
                them("Trouble's the fun part. And you've been so well behaved all day, haven't you? Tell me you're a little tempted. :smirk:"),
                them_pic("bethany_3", "Something to think about during the match. :sexy:", change={"sam_horny": 2}, pause=4.0),
                think("That mouth. Wide open, tongue out, looking straight down the lens. She knows exactly what she's doing, and all I can picture is her on her knees with those lips wrapped around my cock."),
                choice([
                    option("You know what I'm thinking about right now, don't you? And it ain't fucking soccer. :devil:",
                        label="Holy fuck", value="holyfuck",
                        change={"sam_loyalty": -1, "sam_corruption": 1, "bethany_to_sam": 2},
                        then=[
                            them("Mm. There it is. :drool: I knew that picture would put exactly that in your head."),
                            them("I'd be very good at it, <sam_nk>. Slow, messy, looking up at you the whole time. :devil:"),
                        ]),
                    option("Well, that's me lost interest in soccer. I can't even remember what team I support.",
                        label="Wow", value="wow",
                        change={"bethany_to_sam": 1, "sam_horny": 1},
                        then=[
                            them("Good. That was the plan. :smirk:"),
                            them("Tongue out, mouth open, and a married man trying to watch soccer. I'd pay to see your face right now. :laughing:"),
                            them("Don't worry. I'll be gentle. Eventually. :wink:"),
                        ]),
                ], remember="day1_bethany_mouth"),
                think("Jesus fucking Christ in heaven, who is this woman..."),
                them("I'd start with those abs, <sam_nk>. What happens next is up to your imagination. :drool:"),
                me("...Okay. That's the hottest thing anyone's said to me all week."),
                them("All week? Then we need to fix that, <sam_nk>. :horny:"),
                me("Slow down, you'll melt my phone."),
                them("Good. Let it get hot. Go and watch your match, babe, but don't be surprised if you can't concentrate. :kiss:"),
                me("Too late. I've already forgotten the score."),
                them("Mission accomplished. :wink: <alex_nk> was right, you are a lot of fun."),
                them("Maybe one night we could go out for a drink. I'll make you a deal: I won't tell <alex_nk>, and you don't tell your wife. What do you think?"),
                choice([
                    option("Christ, <bethany_nk>, that's not an offer I get every day. I'm going to need to think about that one.",
                        label="Maybe", value="maybe",
                        change={"sam_loyalty": -1, "sam_corruption": 1, "sam_horny": 2},
                        then=[
                            them("No problem, <sam_nk>. :sexy: Don't rush it, but don't take too long either."),
                            them("You've got my DM, and now you've got my number too. 305-555-0147. Use it. :kiss:"),
                            me("Good night, girl. Now... I need a cold shower."),
                            them("Hahaha. Don't waste all that energy, <sam_nk>. Go and be nice to your wife. :wink:", pause=4.0),
                            think("Oh, this one is a handful. Good looking, though."),
                        ]),
                    option("<bethany_nk>, listen. That offer is very tempting, but I'm going to have to pass. Too much to lose.",
                        label="I don't think so", value="pass",
                        then=[
                            them("Your choice, handsome. :wink: But hey, you can always reach me here by DM."),
                            them("Do you want my WhatsApp too?"),
                            choice([
                                option("Yes, go on then.", label="Yes", value="yes",
                                    change={"sam_loyalty": -1, "sam_horny": 2},
                                    then=[
                                        them("I like that answer. 305-555-0147. Tell me what you're going to do with it. :smirk:"),
                                        me("Good night, girl. Now... I need a cold shower."),
                                        them("Hahaha. Don't waste all that energy, <sam_nk>. Go and be nice to your wife. :wink:", pause=4.0),
                                        think("Oh, this one is a handful. Good looking, though."),
                                    ]),
                                option("No, I'm good.", label="No", value="no",
                                    then=[
                                        them("No worries, <sam_nk>. Enjoy the second half. :wink:"),
                                    ]),
                            ], remember="day1_bethany_number"),
                        ]),
                ], remember="day1_bethany_offer"),
            ],
            otherwise=[
                them("Enjoy the match, <sam_nk>.", pause=1.5),
            ]),
    ], app="instagab")
    # If Sam kept the door open, Bethany pops up in his Messages (bethany_wa_night1 below).
    if remembered_choice("day1_bethany_offer") == "maybe" or remembered_choice("day1_bethany_number") == "yes":
        $ new_message("bethany", "bethany_wa_night1")
    jump d1_bethany_end


##############################################################################
# CHAT 2 OF 2 | about 20:40 | HER FIRST WHATSHUP MESSAGE, ONLY IF SAM KEPT THE DOOR OPEN
##############################################################################
# Day 1, straight after the DM. Bethany has Sam's number and messages him on
# WhatsApp for the first time. This is how she first appears in his Messages
# (she is listed in message_contacts in writer_game_setup.rpy).
label bethany_wa_night1:
    $ current_contact = "bethany"
    $ current_status = "online"
    $ play_chat([
        them("Hey sexy, it's <bethany_nk>. :sexy:"),
        them("This is my number. Save it. And don't you dare put my name on it. :wink:"),
        me("Saved. Under 'Plumber'. Nobody ever checks a plumber."),
        them("Smart boy. I'll be needing my pipes seen to soon. :devil:"),
        me("I'll bring my tools. :smirk:"),
        me_pic("sam_1", "Consider that a down payment."),
        them("Oh my god. :heart_eyes:"),
        them("I tried to be good tonight, I really did. :wink:"),
        them("Then you send me that. You are a very bad man with a very good set of abs. :horny:"),
        me(":horny: :horny: :horny:"),
        me("You're trouble, Beth."),
        them("The best kind, <sam_nk>. :sexy: Keep that picture of mine somewhere safe. And don't let your wife see it."),
        me("Noted. Nobody checks a plumber's phone."),
        them("Good night, trouble. :kiss:"),
        me("Night, Beth. Try not to dream about me too hard. :sexy:"),
    ])
    # From now on the phone shows her as the name Sam saved her under.
    $ set_contact_alias("bethany", "Plumber")
    jump d1_bethany_end
