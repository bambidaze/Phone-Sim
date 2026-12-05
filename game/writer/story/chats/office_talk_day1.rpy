##############################################################################
# office_talk_day1.rpy - DAY 1: THE "OFFICE TALK" GROUP CHAT
#
# THE CHATS IN THIS FILE, IN THE ORDER THEY PLAY
#   1. office_chat_day1           19:30        part 1: Sam's announcement
#   2. office_chat_day1_b         19:35        part 2: Alex replies
#   3. office_chat_day1_c         19:42        part 3: Megan replies
#
# The day file that plays them: game/writer/story/days/day_one.rpy
#
# This is a group chat, so each part ends with group=True and the lines use
# person("alex", "text") instead of them(...). Add time="19:30" to a line to set
# the clock. Each part is its own label; the day file moves the clock on between them.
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
# CHAT 1 OF 3 | 19:30 | PART 1: SAM'S ANNOUNCEMENT
##############################################################################
# Day 1, part 1: Sam's announcement.
# (The clock is already at 19:30 here. day_one.rpy moves it there from about
# 14:25 before this message arrives.)
label office_chat_day1:
    $ current_contact = "office"
    $ current_status = "online"
    $ play_chat([
        notice("<megan_full> has been added to OfficeTalk"),
        person("sam", "Good evening Everyone!"),
        person("sam", "Sorry for the evening message, I know most of you are thinking about dinner now."),
        person("sam", "Our new AI department head, <megan_full> starts on Monday."),
        person("sam", "I hope you will do your best to make her feel welcome."),
    ], group=True)
    # Return to the day controller
    jump d1_after_office_1


##############################################################################
# CHAT 2 OF 3 | 19:35 | PART 2: ALEX REPLIES
##############################################################################
# Day 1, part 2: Alex replies.
label office_chat_day1_b:
    $ current_contact = "office"
    $ current_status = "online"
    $ play_chat([
        person("alex", "Welcome to the company <megan_nm>. The coffee pot in the cafeteria is only for people with no taste buds."),
        person("alex", "I will hook you up with the best Uber Eats coffee shop when you arrive."),
    ], group=True)
    jump d1_after_office_2


##############################################################################
# CHAT 3 OF 3 | 19:42 | PART 3: MEGAN REPLIES
##############################################################################
# Day 1, part 3: Megan replies.
label office_chat_day1_c:
    $ current_contact = "office"
    $ current_status = "online"
    $ play_chat([
        person("megan", "Thank you very much for the warm welcome. I really look forward to meeting you all."),
        person("megan", "@<alex_nm> Heads up on the coffee pot most appreciated. Looking forward to sampling the good stuff."),
    ], group=True)
    jump d1_after_office
