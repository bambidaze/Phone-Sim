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
#      end card on it (its words are in writer/settings/phone.rpy, end_card_text). The slider still
#      works, so the player can unlock the phone and use the Gallery and wallpapers.
#
# THE DAYS WRITTEN SO FAR
#   Day 1 of the sample game (writer/story/sample_game/day_01/day_one.rpy).
#
# TO ADD A NEW DAY (Day 2 as the example), in this order
#   1. Make a folder writer/story/sample_game/day_02/ and the day file in it:  day_two.rpy
#      Its first label is  day2_controller. Start it with  $ time_lapse_day(2, 7, 30)
#   2. Put that day's chat files in the same folder, named like  emma_day2.rpy.
#   3. In the last label of the day BEFORE it, set the next day:
#          $ counters_close_day()
#          $ store.current_day = 2
#          jump day_master
#   4. Come back here and add the day's two lines below (copy the Day 1 lines).
##############################################################################

label day_master:
    # Day 1
    if current_day == 1:
        jump day1_controller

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
    