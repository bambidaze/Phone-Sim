##############################################################################
# day_one.rpy - DAY 1 (Sunday 4 January), IN ORDER
#
# This file is the running order: the times, the cards and whose phone it is. What
# people say is in the files beside it, and each chat jumps back here when it ends.
#
#   SAM    07:30  he wakes up
#          08:15  Emma wants coffee                     emma_day1.rpy
#          08:45  InstaGab with his coffee              instagab_day1.rpy
#          10:30  Alex                                  alex_day1.rpy
#          11:15  Tom has news, and Cindy's page        tom_day1.rpy, instagab_day1.rpy
#   EMMA   12:00  Babs                                  babs_day1.rpy
#          12:20  InstaGab                              instagab_day1.rpy
#          12:40  Tammy                                 tammy_day1.rpy
#          13:00  Tom, then Cindy                       tom_day1.rpy, cindy_day1.rpy
#   SAM    13:45  Emma tells him about Cindy            emma_day1.rpy
#          15:30  at the pub: he sends her a video      emma_day1.rpy
#   TOM    16:15  Cindy                                 cindy_day1.rpy
#
# WHAT THE GAME REMEMBERS (for later days)
#   day1_coffee   "sweet" or "cheeky"                   how Sam answered Emma
#   day1_cindy    "polite", "cheeky" or "no"            how he met Cindy on InstaGab
#   day1_video    "sweet" or "cheeky"                   how Sam flirted from the pub
#   day1_tonight  "film" or "bath"                      what Tom and Cindy do in the evening
##############################################################################

image home_office = "writer/media/backgrounds/office.jpg"

label day1_controller:
    $ set_phone_time(start_hour, start_minute, start_day, start_month)
    $ set_battery(100)
    scene home_office
    show screen phone_lock
    $ day_card(fade=False)
    $ phone_think("Sunday. No alarm, no meetings, and nobody needs me for anything.")
    hide screen phone_lock
    show screen phone_homescreen
    $ time_lapse(hour=8, minute=15, day=game_day, month=game_month)
    $ new_message("emma", "day1_emma_coffee")

# ----- 08:45  Sam and his coffee, on InstaGab -----
label day1_sam_instagab:
    $ time_lapse(hour=8, minute=45, day=game_day, month=game_month)
    $ phone_think("Coffee delivered, chocolate delivered, husband of the year. Now it's my turn to sit down.")
    call day1_sam_scrolls
    jump day1_late_morning

# ----- 10:30  Alex, then Tom -----
label day1_late_morning:
    $ time_lapse(hour=10, minute=30, day=game_day, month=game_month)
    $ new_message("alex", "day1_alex_chat")

label day1_toms_news:
    $ time_lapse(hour=11, minute=15, day=game_day, month=game_month)
    $ new_message("tom", "day1_tom_tells_sam")

label day1_meet_cindy:
    call day1_sam_meets_cindy

# ----- 12:00  Emma's phone. become() makes the thoughts hers as well. -----
label day1_emma_side:
    $ time_lapse(hour=12, minute=0, day=game_day, month=game_month)
    $ day_card(words=fill_names("Meanwhile... <emma_nm>"))
    $ borrow_phone("emma")
    $ become("emma")
    $ unlock_phone("emma", auto=True)
    $ new_message("barbara", "day1_babs_chat")

label day1_emma_instagab:
    $ time_lapse(hour=12, minute=20, day=game_day, month=game_month)
    call day1_emma_scrolls
    $ time_lapse(hour=12, minute=40, day=game_day, month=game_month)
    $ new_message("tammy", "day1_tammy_chat")

label day1_emma_toms_news:
    $ time_lapse(hour=13, minute=0, day=game_day, month=game_month)
    $ new_message("tom", "day1_tom_tells_emma")

label day1_emma_meets:
    call day1_emma_meets_cindy

# ----- 13:45  Sam's phone again -----
label day1_back_with_sam:
    $ time_lapse(hour=13, minute=45, day=game_day, month=game_month)
    $ put_phone_down()
    $ become("sam")
    $ day_card(words=fill_names("Back with <sam_nm>..."))
    $ unlock_phone("sam")
    $ new_message("emma", "day1_emma_about_cindy")

# ----- 15:30  Half time at the pub. Sam starts this chat, so there is no new message to open. -----
label day1_sam_at_the_pub:
    $ time_lapse(hour=15, minute=30, day=game_day, month=game_month)
    $ phone_think("Half time, and nobody's scored. <alex_nm>'s gone to the bar. I know what I'd rather be watching.")
    jump day1_emma_video

# ----- 16:15  Tom's phone. Same steps as Emma's phone above. -----
label day1_tom_side:
    $ time_lapse(hour=16, minute=15, day=game_day, month=game_month)
    $ day_card(words=fill_names("Over to <tom_nm>..."))
    $ borrow_phone("tom")
    $ become("tom")
    $ set_battery(9)
    $ unlock_phone("tom", auto=True)
    $ new_message("cindy", "day1_cindy_tom")

# ----- The end of what is written so far. A finished day ends like this: -----
#     $ counters_close_day()
#     $ store.current_day = 2
#     jump day_master
label day1_end:
    $ wait(1)
    jump end_of_content
