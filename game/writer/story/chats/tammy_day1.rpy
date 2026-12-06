##############################################################################
# tammy_day1.rpy - DAY 1: TAMMY'S CHATS
#
# THE CHATS IN THIS FILE, IN THE ORDER THEY PLAY
#   1. tammy_chat_day1            14:20        the sunglasses
#   2. tammy_dm_night1            about 23:04  InstaGab DM, only if Sam's comment was Racy
#
# The day file that plays them: game/writer/story/days/day_one.rpy
#
# Tammy's DMs end with  app="instagab".
# Her late-night and morning-after chats are in tammy_day2.rpy, because they
# happen after midnight, on Monday.
#
# THE LINES YOU USE (the full list is at the top of chat_helpers.rpy)
#   them("text"),                the other person sends a message
#   me("text"),                  the player sends a message
#   think("text"),               the player's private thought
#   them_pic("name", "words"),   a picture (the words are optional)
#   choice([option("..."), ...]) reply buttons; change={...} moves counters
#                                (the guide is at the top of chat_choices.rpy)
#   <sam_nm> <emma_nm> <tammy_nk> ...   the names the player chose
#   Tammy calls Sam <sam_nm>, and <sam_nk> only when she flirts or is drunk.
#   Sam calls Emma <emma_nm> to Tammy (<emma_nk> is his pet name for her).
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
# CHAT 1 OF 2 | 14:20 | THE SUNGLASSES
##############################################################################
# Day 1, 14:20. Tammy asks about her sunglasses. (Sam already texted her at 12:10,
# about Emma's phone: that is where the game asked which name to show for her.)
# Sam looks for 5 minutes, then answers. The day file picks it up at d1_after_tammy.
label tammy_chat_day1:
    $ current_contact = "tammy"
    $ current_status = "online"
    $ play_chat([
        them("Hey <sam_nm>! Quick question."),
        them("I think I left my sunglasses at yours. Big black ones, you can't miss them."),
        them("Could you have a look for me? They're my favorites."),
        me("Sure, give me a few minutes."),
        add_mins(5),
        me("Yes! Found them. They were wedged between the couch cushions."),
        them("You're an angel, <sam_nm>! I'll pick them up soon. Thank you xx"),
    ])
    jump d1_after_tammy


##############################################################################
# CHAT 2 OF 2 | about 23:04 | INSTAGAB DM, ONLY IF SAM'S COMMENT WAS RACY
##############################################################################
# Day 1, about 23:04. Sam left a racy comment on Tammy's picture (the "Racy" pill
# in day_one.rpy, d1_emma_post), so she writes to him. The banner is in day_one.rpy
# (d1_emma_post); the chat ends by jumping to d1_tammy_end.
# A first draft: rewrite it as you like.
label tammy_dm_night1:
    $ current_contact = "tammy"
    $ current_status = "online"
    $ play_chat([
        them("Well. That was a bold comment, <sam_nk>. :smirk:"),
        me("Can you blame me? That dress does amazing things for your tits, Tammy."),
        them("Careful. I've had a few drinks tonight. :wink:"),
        me("So that means I shouldn't ask you to look at my abs picture?"),
        them("I already have, <sam_nk>. Way too many times. :drool:"),
        them("Now I'd better get to bed before I say something I might not regret. :devil:"),
        me("Promises, promises. :wink:"),
        me("Just so you know, you looked fucking fantastic in that picture."),
        them_pic("tammy_2", pause=4.0),
        think("Look at that fucking ass... oh my God."),
    ], app="instagab")
    jump d1_tammy_end
