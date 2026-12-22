##############################################################################
# example_instagab.rpy - EXAMPLE 2: INSTAGAB
# The guide: InstaGab_Writers_Guide.pdf
#
# A scene that uses the InstaGab lines. Play it beside this file to see what each
# line does. A copy-and-paste list of the lines is in writer/cast/ig_template.rpy.
#
# TEST ONLY (not story lines): the END TEST and SWITCH PHONE buttons.
##############################################################################

define testing_mode = True

# The rooms behind the phone. Every test uses these two.
image test_home = "writer/media/backgrounds/living_room.jpg"
image test_office = "writer/media/backgrounds/office.jpg"

# The two name questions. True: ask the player. False: don't ask.
define ask_names_at_start = False      # "Would you like to change the default names?"
define ask_name_or_nickname = False    # first name or nickname, the first time someone messages


label testing_controller:
    $ set_phone_time(start_hour, start_minute, start_day, start_month)
    $ set_battery(100)
    scene test_home
    show screen test_end_button
    show screen phone_homescreen
    $ wait(1)

# 1. FOLLOWING ---------------------------------------------------------------

    # For this test only: Sam and Emma don't follow each other yet.
    $ insta_unfollow("sam", "emma")
    $ insta_unfollow("emma", "sam")

    $ insta_follow_request("emma")
    if not insta_follows("sam", "emma"):
        $ phone_think("On second thoughts, I'd better follow my own wife.")
        $ insta_follow("sam", "emma")
    $ wait(1)
    $ insta_follow("emma", "sam")
    $ insta_unfollow("tom", "sam")
    $ insta_followers("sam", 3)

# 2. COMMENT BUTTONS ---------------------------------------------------------
#    BEAUTIFUL          Emma answers.                      The end.
#    HAPPY MEMORIES     Emma answers, then Tammy.
#        TONIGHT?       Emma answers.                      The end.

    # BEAUTIFUL
    $ insta_button("sam", "emma_ig_red", "Beautiful", "You look beautiful.")
    $ insta_reply("emma", "Charmer. :kiss:")

    # HAPPY MEMORIES
    $ insta_button("sam", "emma_ig_red", "Happy memories", "It looked really good on the floor of our bedroom, honey. :wink:")
    $ insta_reply("emma", "Hehe, shhh! Don't tell everyone that! :blush:")
    $ insta_reply("tammy", "Get a room, you guys! :laughing:")

    # HAPPY MEMORIES > TONIGHT?
    $ insta_button("sam", "emma_ig_red", "Tonight?", "Shall we put it back there tonight? I remember struggling with the zip! :laughing:", after="Happy memories")
    $ insta_reply("emma", "But you worked it out in the end, tiger. :fire:")

    # Emma's picture is finished before Tammy's pictures begin.
    $ insta_wait()

# 3. A THOUGHT, AND A LIKE THAT BRINGS A PRIVATE MESSAGE ----------------------

    $ insta_online("tammy", True)
    $ insta_thought("sam", "tammy_2", "Better not. That's maybe a bit too hot to comment on.")
    $ insta_when_liked("sam", "tammy_1", "test_tammy_like", "Saw that like :smirk:")
    $ insta_button("sam", "tammy_1", "Leg day", "Looks like every day is leg day. :fire:", optional=True)
    $ insta_reply("tammy", "Someone's been paying attention. :smirk:")
    $ insta_wait(like="tammy_1")

# 4. THE PLAYER'S OWN POST ----------------------------------------------------

    $ phone_think("<tammy_nm> posts, <emma_nm> posts... have I ever actually put anything on here?")
    $ insta_open("sam")
    $ phone_think("Not one single post. That's just sad. What about that beach picture? I didn't get up at 6am for six months to hide it.")

    # The button shows the whole caption, so the player knows what is being posted.
    $ insta_caption("Six months of 6am alarms. The beach was the bonus. :fire:", "Six months of 6am alarms. The beach was the bonus. :fire:")
    $ insta_caption("Not bad for 36, right? :smirk:", "Not bad for 36, right? :smirk:")
    $ insta_my_post("sam", "sam_1")
    $ wait(2)
    $ insta_like("emma", "sam_1")
    $ insta_comment("emma", "sam_1", "All mine, ladies. Hands off! :fire:")
    $ wait(3)

# 5. A NEW POST, A TAG, AND A PRIVATE ANSWER ----------------------------------

    $ insta_open("feed")
    $ insta_post("emma", "emma_1", "Someone told me to stay exactly like this until he got back. It's been ten minutes, <sam_nm>. :smirk:")
    $ insta_tag("emma", "emma_1")

    # DON'T MOVE
    $ insta_button("sam", "emma_1", "Don't move", "Don't you dare move. I'm on my way up. :fire:")
    $ insta_reply("emma", "Hurry up, then. My knees are getting tired. :kiss:")

    # ASK TAMMY: her answer is private
    $ insta_button("sam", "emma_1", "Ask Tammy", "<tammy_nm>, did you talk her into buying those?")
    $ insta_reply("emma", "She picked the lingerie. The pose was all mine. :wink:")
    $ insta_reply_dm("tammy", "test_tammy_lingerie", "You're welcome. :smirk:")

    # The comment and its replies are finished before the story goes on. The player stays in InstaGab.
    $ insta_wait()
    $ wait(2)

# 6. THE STORY GOES ON --------------------------------------------------------

    # What the player did earlier changes what Sam thinks.
    if insta_picked("sam", "emma_ig_red", "Beautiful"):
        $ phone_think("I told <emma_nm> she looks beautiful. Well, she does.")
    else:
        $ phone_think("Tonight should be fun...")

    $ insta_dm("tammy", "test_tammy_bye")

    # WhatsHup is outside InstaGab: once Tammy's message is read, the hint box asks
    # the player to go back to the home screen, and then Alex's message arrives.
    $ new_message("alex", "test_alex_chat")


# THE PRIVATE MESSAGES --------------------------------------------------------

label test_tammy_like:
    $ insta_chat("tammy", [
        them("Well, well. Someone's been looking at my legs. :smirk:"),
        choice([
            option("Guilty as charged.", label="Guilty", then=[
                them("At least you're honest. :laughing:"),
            ]),
            option("My thumb slipped.", label="Slipped", then=[
                them("Of course it did, <sam_nk>. :eyeroll:"),
            ]),
        ]),
    ])

label test_tammy_lingerie:
    $ insta_chat("tammy", [
        them("You can thank me sometime, by the way. I was the one who talked her into buying that. :smirk:"),
        me("I am forever in your debt."),
        them("Oh, don't worry, I'm pretty cheap. A Black Russian and a packet of crisps will do it. :wink:"),
        choice([
            option("Well, you have excellent taste.", label="Safe: thank her", then=[
                them("I know. Now go and get your wife before she goes off the boil. :fire:"),
            ]),
            option("That's a hell of a view, isn't it?", label="Daring: flirt a bit", then=[
                them("You are a lucky boy, <sam_nm>. I bought the same outfit for myself. In black. :smirk:"),
                me("I won't ask to see it. I won't ask to see it!!! ...I might..."),
                them(":laughing: Wife. Now. That's a request for another day. :kiss:"),
            ]),
        ]),
    ])

label test_tammy_bye:
    $ insta_chat("tammy", [
        them("Right, I'm off to the gym. Behave, you two. :kiss:"),
        me("No promises."),
    ])


# THE WHATSHUP MESSAGE --------------------------------------------------------

label test_alex_chat:
    $ current_contact = "alex"
    $ current_status = "online"
    $ play_chat([
        them("Morning, <sam_nk>. Fancy a pint later?"),
        me("Go on then. You're buying."),
    ])
    jump test_look_around


# TEST ONLY ------------------------------------------------------------------

# Changes to the other phone (Sam's or Emma's). A story uses borrow_phone / put_phone_down.
label test_switch_phone:
    $ ig_leave_now()
    if phone_owner_now != "emma":
        $ borrow_phone("emma")
        $ become("emma")
        $ unlock_phone("emma")          # her lock screen first: slide, then type in the code
    else:
        $ put_phone_down()
        $ become(phone_first)
        $ unlock_phone(phone_first, auto=True)
    return

# After the tests: look around either phone until END TEST.
label test_look_around:
    show screen test_end_button
    show screen test_switch_button
    if phone_owner_now == "emma":
        $ set_free_roam_hint("Look around, then tap the END TEST button.")
    else:
        $ set_free_roam_hint("Tap the SWITCH PHONE button.")
    if not renpy.get_screen("phone_lock"):
        show screen phone_homescreen
    $ renpy.pause(hard=True)
    jump test_look_around

label test_switch:
    call test_switch_phone
    jump test_look_around

label test_end:
    hide screen test_switch_button
    hide screen test_end_button
    $ ig_leave_now()
    hide screen phone_homescreen
    # Back to the menu of examples, with everything fresh.
    $ renpy.full_restart(transition=None, label="examples_menu_again")

screen test_end_button():
    zorder 200
    textbutton "END TEST":
        xalign 0.02
        yalign 0.97
        text_size 30
        text_color "#ffffff"
        text_hover_color "#ffd54a"
        background "#8f1d1d"
        hover_background "#b52a2a"
        padding (28, 14)
        action Jump("test_end")

screen test_switch_button():
    zorder 200
    textbutton "SWITCH PHONE":
        xalign 0.02
        yalign 0.88
        text_size 30
        text_color "#ffffff"
        text_hover_color "#ffd54a"
        background "#1d4f8f"
        hover_background "#2a6bb5"
        padding (28, 14)
        action Jump("test_switch")
        # Not during a call, or while a friend request waits for an answer.
        sensitive (not call_state and not renpy.get_screen("ig_request_banner") and not renpy.get_screen("ig_wait_answer"))
        insensitive_background "#555555"
