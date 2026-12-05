##############################################################################
# day_two.rpy - DAY 2 (MONDAY 5 JANUARY): WHAT HAPPENS, IN ORDER
#
# Sam's working Monday. This file runs when Day 1 ends (day_master.rpy sends the
# game here). The labels below run in the order they are written. Each chat is in a
# chat file (writer/story/chats/) and jumps back to a label here. day_one.rpy has the
# full list of lines a day file can use.
#
# THE DAY AT A GLANCE
#   03:48  Tammy, drunk (Racy route only)      tammy_day2.rpy
#   05:30  alarm, Sam's thoughts on the lock screen
#   06:42  coffee and a bagel
#   08:20  Tammy, sober and mortified (Racy route only)   tammy_day2.rpy
#   09:45  Emma sends a present             emma_day2.rpy
#   12:30  lunch, Alex                      alex_day2.rpy
#   13:40  Bethany phones Sam at work       bethany_day2.rpy
#   15:00  Megan: thoughts, her chat, then her InstaGab request   megan_day2.rpy
#   16:40  Megan: a short message after the chat                  megan_day2.rpy
#   17:30  Emma, the takeaway               emma_day2.rpy
#   20:20  Megan again, after dinner        megan_day2.rpy
#   01:00  the sofa, Bethany                bethany_day2.rpy
#   then   d2_end sets day 3 and returns to day_master.rpy
#
# THE BRANCHES
#   1. Megan's friend request is accepted or declined (remembered as day2_megan_ig).
#      If accepted, she has liked Sam's picture before her evening chat.
#   2. The white lie Sam tells Alex (day2_alex_lie) changes what Bethany says at 01:00.
#   3. Bethany's chat changes again if Sam has her number from Day 1.
#   4. The Racy route (tammy_pic_comment, Day 1) adds Tammy's 03:48 and 08:20 chats.
#   5. Bethany's 13:40 call: Sam answers (green) or does not (red, or it rings out). If he
#      answers, how far it goes depends on her interest in him (bethany_to_sam).
#
# THE BATTERY starts at 100 (it charged overnight) and runs down all day.
#
# DAY CARD (the paths, in one place; see writer_paths.rpy)
#   Spine:    the same scenes for every player; the branches are listed above.
#   Nudges:   sam_loyalty (the Bethany call and 01:00 chat move it down, "slow down" up),
#             sam_corruption (it gates how explicit Bethany's 01:00 chat may get, see
#             beth_panties_at and beth_sex_at), alex_attraction (Sam and Alex beats only),
#             bethany_to_sam, tammy_to_sam, megan_to_sam, sam_attraction_megan.
#   Routes:   none can lock on Day 2. The check at the end of the day only writes a line
#             to log.txt (path_day_check). No consent prompt is needed yet.
##############################################################################

# Where Day 2 starts. On the Racy route (Sam left a racy comment on Tammy's picture in
# Day 1) Tammy is drunk and messages him at 03:48. Otherwise the day starts at 05:30.
# Next: d2_tammy_late (Racy route) or d2_wake_up.
label day2_controller:
    if remembered_choice_is("tammy_pic_comment", "racy"):
        jump d2_tammy_late
    jump d2_wake_up


# 03:48, Racy route only. Tammy is wasted and messages Sam (tammy_day2.rpy,
# tammy_dm_late1). The chat ends by jumping to d2_tammy_late_end.
label d2_tammy_late:
    $ time_lapse_next_day(3, 48)
    $ set_battery(31)
    $ new_message("tammy", "tammy_dm_late1", lock=True)


# Tammy's late chat is over. Next: d2_wake_up.
label d2_tammy_late_end:
    $ change_counter("sam_horny", 2, "Tammy's drunk messages")
    show screen phone_homescreen
    $ renpy.pause(1.0)
    jump d2_wake_up


# 05:30. The alarm goes off on the lock screen. Sam gets up, drives to work and has his
# coffee and bagel.
# Next: d2_tammy_morning (Racy route) or d2_emma_morning_time.
label d2_wake_up:
    $ set_phone_time(5, 30, start_day + 1, start_month)
    $ set_battery(100)
    show screen phone_lock
    $ renpy.pause(1.0, hard=True)
    $ phone_think("Beep. Beep. Beep. Alarm. Why does it always sound so cheerful?")
    $ phone_think("Off. Damn. Five more minutes...")
    $ time_lapse(hour=5, minute=40, day=game_day, month=game_month)
    $ phone_think("The alarm again. Fuck. Got to get up.")
    $ relief_where = "home_morning"
    call relief_check_sam
    $ relief_where = "home"
    show screen phone_lock
    $ time_lapse(hour=6, minute=0, day=game_day, month=game_month)
    $ set_battery(97)
    $ phone_think("Six o'clock. Time to drive to work.")
    $ time_lapse(hour=6, minute=42, day=game_day, month=game_month)
    $ set_battery(94)
    $ phone_think("Ahhh, finally. A double espresso and a bagel.")
    show screen phone_homescreen
    $ renpy.pause(1.0)
    if remembered_choice_is("tammy_pic_comment", "racy"):
        jump d2_tammy_morning
    jump d2_emma_morning_time


# 08:20, Racy route only. Tammy is sober and mortified (tammy_day2.rpy):
# tammy_chat_morning_send if Sam sent his abs picture at 03:48, otherwise
# tammy_chat_morning_sleep. Both end by jumping to d2_tammy_morning_end.
label d2_tammy_morning:
    $ time_lapse(hour=8, minute=20, day=game_day, month=game_month)
    $ set_battery(88)
    if remembered_choice_is("day1_tammy_late", "send"):
        $ new_message("tammy", "tammy_chat_morning_send")
    else:
        $ new_message("tammy", "tammy_chat_morning_sleep")


# Tammy's morning chat is over. Next: d2_emma_morning_time.
label d2_tammy_morning_end:
    show screen phone_homescreen
    $ renpy.pause(1.0)
    jump d2_emma_morning_time


# 09:45. Sam has caught up with his emails.
# Next: d2_emma_morning_notify.
label d2_emma_morning_time:
    $ time_lapse(hour=9, minute=45, day=game_day, month=game_month)
    $ set_battery(81)
    $ phone_think("Okay, that's me caught up with my emails.")
    jump d2_emma_morning_notify


# 09:45. Emma's morning chat (emma_day2.rpy, emma_chat_day2_morning).
# The chat ends by jumping to d2_after_emma_morning.
label d2_emma_morning_notify:
    $ new_message("emma", "emma_chat_day2_morning")


# The chat is over; the clock moves to 12:30.
label d2_after_emma_morning:
    show screen phone_homescreen
    $ renpy.pause(1.0)
    $ time_lapse(hour=12, minute=30, day=game_day, month=game_month)
    $ set_battery(66)
    $ phone_think("Lunch time. At last.")
    jump d2_alex_notify


# 12:30. Alex's lunch chat (alex_day2.rpy). The chat ends by jumping to d2_after_alex.
label d2_alex_notify:
    $ new_message("alex", "alex_chat_day2_lunch")


# Alex is done; the clock moves to 13:40 and Bethany phones.
# Next: d2_bethany_call.
label d2_after_alex:
    show screen phone_homescreen
    $ renpy.pause(1.0)
    $ time_lapse(hour=13, minute=40, day=game_day, month=game_month)
    $ set_battery(60)
    $ phone_think("Back at my desk after lunch. And my phone is ringing. Properly ringing, not a message. <bethany_nk>?")
    jump d2_bethany_call


# 13:40. The call comes in (the calling screen, game/phone/call_screen.rpy). Green answers:
# the call plays (bethany_call_day2 in bethany_day2.rpy). Red, or letting it ring out, sends
# her message instead (bethany_chat_day2_missed). Both jump to d2_after_bethany_call.
label d2_bethany_call:
    $ beth_result = incoming_call("bethany")
    if beth_result == "answer":
        jump bethany_call_day2
    $ remember_choice("day2_beth_call", "missed")
    $ new_message("bethany", "bethany_chat_day2_missed")


# The call (or her message) is over; the clock moves to 15:00 and Sam thinks about Megan.
label d2_after_bethany_call:
    show screen phone_homescreen
    $ renpy.pause(1.0)
    $ time_lapse(hour=15, minute=0, day=game_day, month=game_month)
    $ set_battery(52)
    $ phone_think("So Megan is not only beautiful. By God, she is smart. 'Horrifyingly smart' is an understatement.")
    $ phone_think("And she smelled lovely. Nice perfume, too.")
    $ time_lapse_by(10)
    jump d2_megan_notify


# 15:10. Megan's chat (megan_day2.rpy, megan_chat_day2). It ends by jumping to d2_megan_request.
label d2_megan_notify:
    $ new_message("megan", "megan_chat_day2")


# 15:20. Megan's InstaGab friend request. The banner takes Sam to her page
# (force=True), where he accepts or declines.
label d2_megan_request:
    show screen phone_homescreen
    $ renpy.pause(1.0)
    $ ig_set_online("megan", True)
    $ megan_request = ig_notify("follow_request", "megan", force=True)
    $ remember_choice("day2_megan_ig", megan_request)
    if megan_request == "accept":
        $ change_counter("megan_to_sam", 1, "accepted her friend request")
        $ change_counter("sam_attraction_megan", 1, "accepted her friend request")
        $ ig_add_followers("sam", 1)
    jump d2_after_megan


# The clock moves to 16:40, and Megan sends her short message.
label d2_after_megan:
    show screen phone_homescreen
    $ renpy.pause(1.0)
    $ time_lapse(hour=16, minute=40, day=game_day, month=game_month)
    jump d2_megan_late_notify


# 16:40. Megan's short message (megan_day2.rpy, megan_chat_day2_late). The chat ends by
# jumping to d2_after_megan_late.
label d2_megan_late_notify:
    $ new_message("megan", "megan_chat_day2_late")


# Her message is done. The clock moves to 17:30.
label d2_after_megan_late:
    show screen phone_homescreen
    $ renpy.pause(1.0)
    $ time_lapse(hour=17, minute=30, day=game_day, month=game_month)
    $ set_battery(37)
    jump d2_emma_evening_notify


# 17:30. Emma's takeaway chat (emma_day2.rpy, emma_chat_day2_evening).
# The chat ends by jumping to d2_after_emma_evening.
label d2_emma_evening_notify:
    $ new_message("emma", "emma_chat_day2_evening")


# The chat is over. Sam goes home and eats; the clock moves to 20:20.
label d2_after_emma_evening:
    show screen phone_homescreen
    $ renpy.pause(1.0)
    $ time_lapse(hour=19, minute=0, day=game_day, month=game_month)
    $ set_battery(28)
    $ time_lapse(hour=20, minute=20, day=game_day, month=game_month)
    $ set_battery(24)
    $ phone_think("Takeout eaten. The crab rangoon was a triumph. <emma_nm> is delighted with me.")
    jump d2_megan_evening_notify


# 20:20. Megan writes again (megan_day2.rpy, megan_chat_day2_evening). If Sam accepted
# her friend request, she has liked his picture first. The chat ends by jumping to
# d2_after_megan_evening.
label d2_megan_evening_notify:
    if remembered_choice("day2_megan_ig") == "accept":
        $ ig_notify("like", "megan", image="sam_1")
        $ renpy.pause(1.5)
    $ new_message("megan", "megan_chat_day2_evening")


# Megan is done. The clock moves to 01:00 on Tuesday.
label d2_after_megan_evening:
    show screen phone_homescreen
    $ renpy.pause(1.0)
    $ time_lapse_next_day(1, 0)
    $ set_battery(14)
    # Sex with Emma takes the edge off, but not all of it: he is still wound up about Bethany,
    # a little about Tammy and a little about Megan. So this orgasm only takes him 60% of the
    # way down to his resting level, whatever his corruption level says.
    $ orgasm("sam", "sex with Emma", percent=60)
    $ phone_think("One in the morning, in front of the TV. My wife keeps her promises.")
    $ phone_think("Full belly. Freshly fucked wife. Life is pretty fucking good.")
    jump d2_bethany_notify


# 01:00. Bethany's chat (bethany_day2.rpy, bethany_wa_day2). The chat ends by jumping to d2_end.
label d2_bethany_notify:
    $ new_message("bethany", "bethany_wa_day2", lock=True)


# The end of day 2: closes the counters, sets day 3 and goes back to day_master.rpy.
label d2_end:
    show screen phone_homescreen
    $ renpy.pause(1.0)
    call dream_check_sam
    $ path_day_check()
    $ counters_close_day()
    $ store.current_day = 3
    jump day_master
