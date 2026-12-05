##############################################################################
# day_master.rpy - WHICH DAY PLAYS NEXT
#
# The game comes here at the start, and again at the end of every day. This file
# looks at the number in current_day and jumps to the right day file.
#
# HOW IT WORKS
#   1. A new game has no current_day yet, so it starts at Day 1.
#   2. The last label of each day sets the next number, then jumps back here:
#          $ store.current_day = 2
#          jump day_master
#   3. This file sends the game on to that day's controller.
#   4. When no more days are written, the player gets the lock screen with the
#      end card on it (its words are in core_chats.rpy, END CARD). The slider still
#      works, so the player can unlock the phone and use the Gallery and wallpapers.
#
# THE DAYS WRITTEN SO FAR
#   current_day 1   day1_controller   writer/story/days/day_one.rpy
#   current_day 2   day2_controller   writer/story/days/day_two.rpy
#
# TO ADD A NEW DAY (Day 3 as the example), in this order
#   1. Make the day file:  writer/story/days/day_three.rpy
#      Its first label is  day3_controller. Copy day_two.rpy and change the words.
#   2. Make its chat files in writer/story/chats/, named like  emma_day3.rpy.
#   3. In that day's last label, set the next day:
#          $ counters_close_day()
#          $ store.current_day = 4
#          jump day_master
#   4. Come back here, take the # off the Day 3 lines below, and make sure the
#      lines stay lined up exactly as they are now.
##############################################################################

label day_master:
    # Day 1: also the start of a new game, because no day has been set yet.
    if not hasattr(store, "current_day") or store.current_day == 1:
        $ store.current_day = 1
        jump day1_controller

    # Day 2
    elif store.current_day == 2:
        jump day2_controller

    # Day 3 (take the # off these two lines when day_three.rpy is written)
    # elif store.current_day == 3:
    #     jump day3_controller

    # Nothing written for this day yet: show the end card.
    jump end_of_content


# The end-of-content lock screen: the end card shows until the player taps it, and
# the player can slide to unlock and look around the phone. The game stays here.
label end_of_content:
    window hide
    $ phone_at_end = True
    $ story_over = True
    $ end_of_content_clear_screens()
    show screen phone_lock
    $ renpy.pause(hard=True)
    