##############################################################################
# day_one.rpy - DAY 1 (SUNDAY 4 JANUARY): WHAT HAPPENS, IN ORDER
#
# A day file runs the day. It moves the clock, sends each chat, and jumps on when
# the chat is over. The chats themselves are in writer/story/chats/, and each one
# ends by jumping back to a label here. Read this file from the top: the labels
# run in the order they are written.
#
# THE DAY AT A GLANCE
#   07:30        the Morning card, then Sam's weekend alarm
#   12:00        the Lunch card, Sam eats lunch at home
#   12:10        Emma left her phone behind: Sam texts Tammy, then snoops
#                or not                           emma_phone_day1.rpy
#   14:00        the Afternoon card, then Emma, the outfit pictures    emma_day1.rpy
#   14:20        Tammy, the sunglasses            tammy_day1.rpy
#   15:40        Sam alone at home: the relief check (relief.rpy). Plays the scene when his
#                horniness is urgent, or always while relief_force_test is True
#   18:30        Sam cooks dinner; Emma is in the bath
#   18:40        Emma messages from her bath      emma_day1.rpy
#   19:00        the Dinner card, Sam serves the meal
#   19:30-19:42  Office Talk, three parts         office_talk_day1.rpy
#   19:50        the Evening card, then Alex shows Sam the new hire    alex_day1.rpy
#   20:17        Bethany's friend request and DM  bethany_day1.rpy (only if she is interested)
#   21:30        Emma tempts Sam upstairs         emma_day1.rpy   (the big choice: Wife or Football)
#   23:00        the Night card, then Sam heads to the toilet, battery at 3
#                Wife path:     Emma's InstaGab post, Tammy's comment, maybe Tammy's DM,
#                               then Emma's water chat
#                Football path: a quiet night and the low battery thought
#   then         day1_close sets day 2 and returns to day_master.rpy
#
# THE BRANCHES
#   1. Bethany's friend request only comes if her interest in Sam is 1 or more.
#   2. Emma's phone (12:10): Sam unlocks it or puts it back. If he unlocks it he
#      can read Clyde's InstaGab DM and answer as Emma. Every choice there is
#      remembered (the list is at the top of emma_phone_day1.rpy).
#   3. Wife or Football (remembered as day1_sex_emma) decides the whole night.
#   4. The Racy comment on Tammy's picture (tammy_pic_comment) brings her late chats,
#      which play in Day 2 (they happen after midnight).
#
# THE STORY LINES A DAY FILE USES
#   $ new_message("emma", "emma_chat_day1")              a message arrives (home screen)
#   $ new_message("emma", "emma_chat_night1", lock=True) a message arrives (lock screen)
#   $ new_message("emma", "...", thought="Speak of the devil...")   with a thought card while the banner shows
#   $ start_message("office", "office_chat_day1")          the phone's owner writes FIRST: no banner, no sound; the hint box says "Message ..."
#   $ time_lapse(hour=19, minute=50, day=game_day, month=game_month)   clock to a time today
#   $ time_lapse_by(5)                                   clock forward 5 minutes
#   $ time_lapse_next_day(hour=2, minute=0)              clock to a time tomorrow
#   $ set_battery(3)                                     the battery level
#   $ set_phone_time(start_hour, start_minute, start_day, start_month)   the clock to the start time (day 1 only)
#   $ phone_think("<emma_nm> is typing...")              a thought on the lock or home screen
#   $ change_counter("wife_sharing", 1)                   move a counter (see counters.rpy)
#   if remembered_choice_is("day1_sex_emma", "yes"):     follow what the player chose earlier
#   $ counters_close_day()                               last thing on the last label of a day
#   $ set_signal(False)                                  no signal (True brings it back)
#   $ ig_notify("follow_request", "bethany", force=True)   an InstaGab friend request; gives back "accept" or "decline"
#   $ ig_notify("dm", "bethany", chat="bethany_dm_night1", text="...")   an InstaGab DM banner (lock=True: on the lock screen)
#   $ ig_notify("dm", "tammy", chat="tammy_dm_night1", text="...")   Tammy's DM (see d1_emma_post)
#   $ ig_notify("like", "bethany", image="sam_1")        a pop-up banner that goes by itself: like, accepted, comment, post, mention
#   $ ig_notify("comment", "bethany", text="Nice abs, Sam!")   the same, with your own words under the name
#   $ ig_add_post("emma", {"name": "emma_sunday", "image": "emma_2", "caption": "Sunday", "likes": 3, "time": "just now"})   a new post on her page ("name" is its short name)
#        (everyone who follows her gets "posted a new picture"; add quiet=True after the } for no notice)
#   $ ig_open_comments("emma_tagged")                    open a post's comments, by its short name
#   $ ig_add_followers("sam", 3)                         three new people follow Sam (ig_add_following, ig_set_followers, ig_set_following)
#   $ ig_set_online("bethany", True)                     the green circle on her avatar (False = red)
#   $ ig_set_unread(2)                                   the red number on the paper plane
#   $ ig_set_activity(3)                                 the red number on the heart in InstaGab's bar
#   show screen phone_homescreen                         show the home screen
#   "[sam_nm] heads to the bathroom."                      a line of story text
#
# THE PATTERN
#   label d1_alex_notify:            a message arrives; the game waits until the
#       $ new_message(...)           player opens it and the chat plays
#   label d1_after_alex:             the chat's last line jumps here; move the
#       ...                          clock on, then jump to the next part
#
# The last label of the day sets the next day and goes back to day_master.rpy.
#
# DAY CARD (the paths, in one place; see writer_paths.rpy)
#   Spine:    the same scenes for every player; the two branches are the Wife / Football
#             choice and Tammy's Racy comment.
#   Nudges:   sam_loyalty (cheating moves it down, pull-backs up), sam_corruption (distance),
#             and the agent scores bethany_to_sam, tammy_to_sam, alex_attraction, emma_to_sam.
#   Routes:   none can open or lock on Day 1. No consent prompt is needed: nothing here
#             opens same-sex, wife-with-others or feminization content. Emma's phone
#             scene nudges sam_same_sex_interest and remembers sam_clyde_felt, but
#             opens nothing by itself.
##############################################################################

# 07:30, Sunday morning. The game opens on the lock screen at the start time (07:30, set
# in writer_game_setup.rpy), with the battery full. The day card shows DAY 1 and the
# time of day, Sam's weekend alarm goes off, and the clock moves on to 12:00 (battery 87).
# The lunch card shows and Sam eats lunch at home. At 12:10 Emma's phone buzzes on the
# kitchen counter: her forgotten phone scene plays (emma_phone_day1.rpy), and it comes
# back to d1_after_emma_phone.
# Next: d1_emma_phone_start.
label day1_controller:
    $ set_phone_time(start_hour, start_minute, start_day, start_month)
    $ set_battery(100)
    show screen phone_lock
    $ day_card(fade=False)
    $ phone_think("Oh, shut up, you damned thing!!!")
    $ phone_think("Right, get out of bed, lazy man. Shower, shave, coffee, then start the day.")
    $ time_lapse(hour=12, minute=0, day=game_day, month=game_month)
    $ set_battery(87)
    $ day_card("lu")
    $ phone_think("Half a block of cheddar, two slices of ham, and bread...")
    $ phone_think("Grilled ham and cheese!")
    $ phone_think("The house is quiet. My wife went out over to <tammy_nm>'s house to pick her up and go shopping.")
    jump d1_emma_phone_start


# About 12:40. Emma has her phone back (emma_phone_day1.rpy ends by jumping here).
# The clock moves to 14:00 with the battery at 82, the Afternoon card shows, Sam
# thinks about Emma's shopping trip, and her outfit message arrives.
# Next: d1_emma_outfit_notify.
label d1_after_emma_phone:
    $ time_lapse(hour=14, minute=0, day=game_day, month=game_month)
    $ set_battery(82)
    $ day_card()
    $ phone_think("<emma_nm>'s been away for a while and that means a happy wife and many shopping bags!")
    jump d1_emma_outfit_notify


# 14:00. Emma sends her three outfit pictures (emma_day1.rpy, emma_chat_day1_outfit).
# The chat ends by jumping to d1_after_outfit.
label d1_emma_outfit_notify:
    $ new_message("emma", "emma_chat_day1_outfit", lock=True, thought="Speak of the devil...")


# 14:00 to 14:20. The outfit chat is over; the clock moves to 14:20.
# Next: d1_tammy_notify.
label d1_after_outfit:
    show screen phone_homescreen
    $ renpy.pause(1.0)
    $ time_lapse(hour=14, minute=20, day=game_day, month=game_month)
    $ renpy.pause(1.0)
    jump d1_tammy_notify


# 14:20. Tammy asks if she left her sunglasses at Sam's (tammy_day1.rpy,
# tammy_chat_day1).
# The chat ends by jumping to d1_after_tammy.
label d1_tammy_notify:
    $ new_message("tammy", "tammy_chat_day1")


# About 14:25. Sam found the sunglasses; the afternoon passes to 18:30. Emma is home
# from shopping and upstairs in the bath, and Sam cooks dinner.
# Next: d1_emma_bath_notify.
label d1_after_tammy:
    show screen phone_homescreen
    $ renpy.pause(1.0)
    $ time_lapse(hour=15, minute=40, day=game_day, month=game_month)
    call relief_check_sam
    show screen phone_homescreen
    $ renpy.pause(1.0)
    $ time_lapse(hour=18, minute=30, day=game_day, month=game_month)
    $ set_battery(72)
    $ phone_think("<emma_nm>'s been home an hour. Shopping bags in the hall, one wet footprint leading upstairs.")
    $ phone_think("Dinner's down to me tonight. Chicken in the oven, potatoes peeled, a pan waiting on the stove.")
    $ phone_think("Upstairs the taps are running. A woman with eight stores behind her gets to take her time.")
    jump d1_emma_bath_notify


# About 18:40. Emma messages from her hot bath (emma_day1.rpy, emma_chat_day1_bath).
# The chat ends by jumping to d1_after_bath.
label d1_emma_bath_notify:
    $ new_message("emma", "emma_chat_day1_bath")


# The bath chat is over. The clock moves to 19:00, the Dinner card shows and Sam
# serves the meal. Then the clock moves to 19:30.
# Next: d1_office_notify.
label d1_after_bath:
    show screen phone_homescreen
    $ renpy.pause(1.0)
    $ time_lapse(hour=19, minute=0, day=game_day, month=game_month)
    $ set_battery(68)
    $ day_card("dn")
    $ phone_think("Dinner's done. Chicken crisp, potatoes golden, and for once nothing is burned.")
    $ phone_think("<emma_nm> comes down in her robe, hair in a towel, smelling of vanilla and bubbles. She kisses the cook and steals a potato.")
    $ phone_think("We eat on the couch with the pregame show on mute. Then she goes up to get comfy and I do the dishes.")
    $ time_lapse(hour=19, minute=30, day=game_day, month=game_month)
    $ renpy.pause(1.0)
    jump d1_office_notify


# 19:30. Office Talk, part 1: Sam's announcement (office_talk_day1.rpy).
# The chat ends by jumping to d1_after_office_1.
label d1_office_notify:
    # Sam writes to the group first, so nothing "arrives": the hint box says "Message Office Talk." and
    # he opens Messages and taps it. (start_message: the phone's owner writes first.)
    $ start_message("office", "office_chat_day1")


# Sam puts the phone down. 5 minutes pass.
# Next: d1_office_notify_2.
label d1_after_office_1:
    show screen phone_homescreen
    $ renpy.pause(1.0)
    $ time_lapse_by(5)
    $ renpy.pause(1.0)
    jump d1_office_notify_2


# Office Talk, part 2: Alex replies. The chat ends by jumping to d1_after_office_2.
label d1_office_notify_2:
    $ new_message("office", "office_chat_day1_b")


# Back to the home screen. 7 minutes pass.
# Next: d1_office_notify_3.
label d1_after_office_2:
    show screen phone_homescreen
    $ renpy.pause(1.0)
    $ time_lapse_by(7)
    $ renpy.pause(1.0)
    jump d1_office_notify_3


# Office Talk, part 3: Megan replies. The chat ends by jumping to d1_after_office.
label d1_office_notify_3:
    $ new_message("office", "office_chat_day1_c")


# The office chat is over; the clock moves to 19:50 and the Evening card shows.
# Next: d1_alex_notify.
label d1_after_office:
    show screen phone_homescreen
    $ renpy.pause(1.0)
    $ time_lapse(hour=19, minute=50, day=game_day, month=game_month)
    $ renpy.pause(1.0)
    $ day_card()
    jump d1_alex_notify


# 19:50. Alex messages Sam (alex_day1.rpy, alex_chat_day1). If Sam says Bethany is
# gorgeous, her interest in Sam goes up. The chat ends by jumping to d1_after_alex.
label d1_alex_notify:
    $ new_message("alex", "alex_chat_day1")


# Alex's chat is over; the clock moves to 20:17.
# Next: Bethany's friend request if her interest in Sam is 1 or more,
# otherwise straight to d1_after_bethany.
label d1_after_alex:
    show screen phone_homescreen
    $ renpy.pause(1.0)
    $ time_lapse(hour=20, minute=17, day=game_day, month=game_month)
    $ renpy.pause(1.0)
    if get_counter("bethany_to_sam") >= 1:
        jump d1_bethany_request
    jump d1_after_bethany


# 20:17. Sam is still downstairs watching football. Bethany's friend request
# arrives. The banner takes Sam to her page (force=True), where he accepts or
# declines. Accept: the DM in bethany_day1.rpy, which ends by jumping to d1_bethany_end.
# Decline: straight on to d1_after_bethany.
label d1_bethany_request:
    show screen phone_lock
    $ ig_set_online("bethany", True)
    $ bethany_request = ig_notify("follow_request", "bethany", force=True)
    if bethany_request == "accept":
        $ change_counter("bethany_to_sam", 3, "accepted her friend request")
        $ ig_add_followers("sam", 1)
        $ ig_notify("dm", "bethany", chat="bethany_dm_night1", text="Thanks for accepting, Sam.")
    jump d1_after_bethany


# The DM with Bethany is over (bethany_dm_night1 jumps here).
# Next: d1_after_bethany.
label d1_bethany_end:
    jump d1_after_bethany


# Bethany is done (or Sam was not interested in her); the clock moves to 21:30.
# Next: d1_emma_notify.
label d1_after_bethany:
    show screen phone_homescreen
    $ renpy.pause(1.0)
    $ time_lapse(hour=21, minute=30, day=game_day, month=game_month)
    $ renpy.pause(1.0)
    jump d1_emma_notify


# 21:30. Emma asks Sam upstairs for sex (emma_day1.rpy, emma_chat_day1). The player
# picks Wife or Football, remembered as day1_sex_emma. The chat ends by jumping
# to d1_all_chats_done.
label d1_emma_notify:
    $ new_message("emma", "emma_chat_day1")


# Emma's chat is over; the clock moves to 23:00, the Night card shows, the battery is
# at 3% and Sam heads to the toilet.
# Next: d1_emma_post if he went upstairs (Wife), otherwise d1_football_night.
label d1_all_chats_done:
    show screen phone_homescreen
    $ renpy.pause(2.5, hard=True)
    $ time_lapse(hour=23, minute=0, day=game_day, month=game_month)
    $ renpy.pause(1.0, hard=True)
    $ day_card()
    hide screen phone_homescreen
    $ set_battery(3)
    "[sam_nm] heads to the bathroom."
    window hide
    if remembered_choice_is("day1_sex_emma", "yes"):
        jump d1_emma_post
    jump d1_football_night


# 23:00, Wife path only. In the toilet, Sam gets an InstaGab banner: Emma has posted
# the sexy picture and tagged him. The red circle stays on the InstaGab icon, and the
# story waits until Sam taps it. Then he is taken to Emma's comments and picks his
# comment (the pill menus below).
#   Sweet, Funny or Behave: the scene ends and he is back on the home screen.
#   Flirty, then Playful or Tease: Tammy replies, Sam goes to the home screen, her banner
#   "posted a picture" arrives and the red circle waits for him. He opens InstaGab and is
#   taken to her new post. There he picks Nice, Funny or Racy. Racy: her "Check your DMs"
#   reply, the home screen, 4 minutes, and her DM banner (tammy_day1.rpy, which ends at d1_tammy_end).
# Next: d1_emma_water.
label d1_emma_post:
    $ sam_tag = "@" + ig_handle_of("sam")
    $ ig_add_post("emma", {
        "name": "emma_tagged",
        "image": "wife_1",
        "caption": "He came, he saw, he got lucky! " + sam_tag + " #goingdown2",
        "likes": 247,
        "time": "just now",
        "ratio": 1.25,
        "comment_list": [
            ("tammy", "EM!!! Did you mean to post this?? He's tagged!"),
            ("emma", "@<tammy_nm> Whoops! Well now it's public!"),
        ],
        "comment_menu": [
            comment_option("Remind me to thank you properly. Again.", label="Flirty",
                           remember="emma_post_comment", value="flirty",
                           change={"tammy_to_sam": 1},
                           replies=[("tammy", "SAM! Some of us are trying to sleep.")],
                           then=[
                               comment_option("Jealous, Tammy?", label="Playful",
                                              remember="tammy_banter", value="cheeky",
                                              change={"tammy_to_sam": 1}, ends_browsing=True,
                                              replies=[("tammy", "Maybe a little. Go and look at my picture before you answer that."),
                                                       ("emma", "Get a room, you two!")]),
                               comment_option("Then come round and I'll make you a coffee.", label="Tease",
                                              remember="tammy_banter", value="tease",
                                              change={"tammy_to_sam": 1}, ends_browsing=True,
                                              replies=[("tammy", "Coffee? Boring. Go and tell me what you think of my picture first."),
                                                       ("emma", "Get a room, you two!")]),
                               comment_option("Behave, Tammy. Night x", label="Behave",
                                              remember="tammy_banter", value="behave",
                                              replies=[("tammy", "Spoilsport.")]),
                           ]),
            comment_option("Babe, you tagged me. My mom follows me.", label="Funny",
                           remember="emma_post_comment", value="funny",
                           change={"tammy_to_sam": 1},
                           replies=[("tammy", "Mums see everything, Sam.")]),
            comment_option("Worth every minute. Love you x", label="Sweet",
                           remember="emma_post_comment", value="sweet",
                           replies=[("emma", "Love you too x")]),
        ],
    }, quiet=True)      # quiet: the "tagged you" banner below is this scene's notice
    $ renpy.write_log("D1 emma_post: Emma's post added")
    show screen phone_homescreen
    $ ig_notify("mention", "emma", text="tagged you in a post", image="wife_1")
    # The red circle stays on the InstaGab icon. The story waits here until Sam taps it,
    # then takes him straight to Emma's comments.
    $ ig_wait_for_open()
    $ ig_open_comments("emma_tagged")
    $ ig_run_scene()
    # Sam flirted back (Playful or Tease): Tammy posts her picture. Sam goes to the home
    # screen, her banner arrives, and when he opens InstaGab he is taken to her new post.
    if remembered_choice_is("tammy_banter", "cheeky") or remembered_choice_is("tammy_banter", "tease"):
        $ ig_add_post("tammy", {
            "name": "tammy_club",
            "image": "tammy_1",
            "caption": "girls' night out",
            "likes": 187,
            "time": "Tonight",
            "ratio": 1.25,
            "comment_menu": [
                comment_option("That dress should come with a warning. I'm in trouble", label="Racy",
                               remember="tammy_pic_comment", value="racy",
                               change={"sam_loyalty": -1, "tammy_to_sam": 2, "emma_suspicion": 1},
                               replies=[("tammy", "Good. Check your DMs")],
                               dm=("tammy", "tammy_dm_night1", "Well. That was a bold comment, Sam."),
                               ends_browsing=True),
                comment_option("Is that a dress or a very short rumor?", label="Funny",
                               remember="tammy_pic_comment", value="funny",
                               change={"tammy_to_sam": 1},
                               replies=[("tammy", "The rumor is true. Keep looking")]),
                comment_option("You look amazing. Good night out?", label="Nice",
                               remember="tammy_pic_comment", value="nice",
                               replies=[("tammy", "Thank you handsome")]),
            ],
        }, quiet=True)      # quiet: the "posted" banner below is this scene's notice
        # Sam goes back to the home screen; then her "posted a picture" banner arrives and the
        # red circle waits on the InstaGab icon. The hint box tells him to open InstaGab, and he
        # is taken to her post.
        $ ig_leave_now()
        $ renpy.pause(1.0, hard=True)
        $ ig_notify("post", "tammy", image="tammy_1")
        $ ig_wait_for_open("Tammy posted a picture. Open InstaGab.")
        $ ig_open_comments("tammy_club")
        $ ig_run_scene()
    # Out of InstaGab, back to the home screen.
    $ ig_leave_now()
    $ renpy.write_log("D1 after the InstaGab scene: racy=%s dm_already_queued=%s", remembered_choice_is("tammy_pic_comment", "racy"), "tammy_dm_night1" in ig_dms_queued)
    if remembered_choice_is("tammy_pic_comment", "racy") and "tammy_dm_night1" not in ig_dms_queued:
        $ time_lapse_by(4)
        $ ig_set_online("tammy", True)
        $ ig_notify("dm", "tammy", chat="tammy_dm_night1", text="Well. That was a bold comment, Sam.")
    jump d1_emma_water


# The DM with Tammy is over (tammy_dm_night1 jumps here).
# Next: d1_emma_water, or back to the end screen if Sam opened it after the
# story had run out.
label d1_tammy_end:
    $ renpy.write_log("D1 tammy_end: Tammy's DM is over")
    $ change_counter("tammy_to_sam", 3, "flirty DM at night")
    $ change_counter("sam_loyalty", -1, "flirty DM at night")
    if story_over:
        jump end_of_content
    jump d1_emma_water


# About 23:05, Wife path. Emma asks for a glass of water; Sam brings it, we see
# the little video, and the last message is the low battery thought
# (emma_day1.rpy, emma_chat_night1). The chat ends by jumping to day1_end.
label d1_emma_water:
    $ renpy.write_log("D1 emma_water: Emma's water chat starts")
    $ new_message("emma", "emma_chat_night1", lock=True)


# 23:00, Football path only. Emma is in a huff, so she does not post or message.
# Sam sees nothing from her, and the low battery thought ends the day.
# Next: day1_end.
label d1_football_night:
    $ renpy.write_log("D1 football_night: Football path")
    show screen phone_lock
    $ phone_think("Nothing from <emma_nm>. Still in a huff, I bet... and fast asleep.")
    $ relief_where = "home_night"
    call relief_check_sam
    $ relief_where = "home"
    show screen phone_lock
    $ phone_think("Low battery. I'd better put my phone on charge.")
    jump day1_end


# The end of Sam's evening. (On the Racy route, Tammy's late-night chats come next, at
# the start of Day 2.)
label day1_end:
    jump day1_close


# The end of day 1: closes the counters, sets day 2 and goes back to day_master.rpy.
label day1_close:
    call dream_check_sam
    $ path_day_check()
    $ counters_close_day()
    $ store.current_day = 2
    jump day_master
