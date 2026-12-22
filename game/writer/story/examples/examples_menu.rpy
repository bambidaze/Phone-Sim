##############################################################################
# examples_menu.rpy - THE MENU OF EXAMPLES, NOT PART OF A STORY
#
# A button for each part of the game. Play one, then open its file to see how it
# was written. Each file goes with the guide of the same name.
#
#   1  WhatsHup               example_whatshup.rpy
#   2  InstaGab               example_instagab.rpy
#   3  Phone calls            example_phone_calls.rpy
#   4  Wallpapers and Gallery example_wallpapers.rpy
#   5  Someone else's phone   example_someone_elses_phone.rpy
#   6  The tablet             example_tablet.rpy
#   7  Clock and battery      example_clock_and_battery.rpy
#   8  Counters               example_counters.rpy
#   9  Names                  example_names.rpy
#
# A new game opens here because script.rpy ends with  jump examples_menu
# To play your own story instead, make that line      jump story_next_or_end
##############################################################################

# The buttons: the words, the small words, and the label it starts.
define examples_list = [
    ("WhatsHup",               "messages, replies, a picture, a video", "example_whatshup"),
    ("InstaGab",               "posts, likes, comments, private messages", "testing_controller"),
    ("Phone calls",            "one coming in, one going out",         "example_calls"),
    ("Wallpapers and Gallery", "save a picture, make it your wallpaper", "example_wallpapers"),
    ("Someone else's phone",   "a look around Emma's",                 "example_her_phone"),
    ("The tablet",             "a video on the big screen",            "example_tablet"),
    ("Clock and battery",      "time jumps, day cards, the charger",   "example_clock"),
    ("Counters",               "likes and choices that change the story", "example_counters"),
    ("Names",                  "names, nicknames and relationships",   "example_names"),
]

label examples_menu:
    scene test_office
    $ set_free_roam_hint("Pick something to try.")
    call screen examples_buttons

# Back to the menu. Everything starts fresh, so each example can be played again.
label examples_menu_again:
    scene test_office
    $ phone_fill_start()
    jump examples_menu

# Every example starts with this:  call example_begin
label example_begin:
    $ clear_free_roam_hint()
    $ set_phone_time(start_hour, start_minute, start_day, start_month)
    $ set_battery(100)
    show screen example_back_button
    return

# Every example ends with this:  jump example_end
# The player can look around the phone until they press the button.
label example_end:
    if not renpy.get_screen("phone_lock"):
        show screen phone_homescreen
    $ set_free_roam_hint("That's the end of this example. Tap BACK TO MENU.")
    $ renpy.pause(hard=True)
    jump example_end

screen examples_buttons():
    frame:
        align (0.5, 0.5)
        padding (50, 36)
        background "#10141ae6"
        vbox:
            spacing 12
            text "Pick something to try" size 44 color "#ffffff" xalign 0.5
            null height 8
            for number, (words, small, where) in enumerate(examples_list, 1):
                button:
                    xysize (980, 78)
                    padding (28, 0)
                    background "#26313d"
                    hover_background "#1d6b4f"
                    action Jump(where)
                    text "[number]" size 34 color "#7fd8b4" yalign 0.5
                    text words size 32 color "#ffffff" xpos 60 yalign 0.5
                    text small size 24 color "#c5ccd3" xalign 1.0 yalign 0.5
            null height 2
            # The sample game (writer/story/sample_game/). A fresh start, so the player's
            # names are in everything, even the old chats.
            button:
                xysize (980, 78)
                padding (28, 0)
                background "#1d4f8f"
                hover_background "#2a6bb5"
                action Function(renpy.full_restart, transition=None, label="sample_game_start")
                text "PLAY THE SAMPLE GAME" size 34 color "#ffffff" align (0.5, 0.5)
    # Out of the tests, to the title screen.
    textbutton "EXIT TESTS":
        xalign 0.02
        yalign 0.97
        text_size 30
        text_color "#ffffff"
        text_hover_color "#ffd54a"
        background "#8f1d1d"
        hover_background "#b52a2a"
        padding (28, 14)
        action MainMenu(confirm=False)

screen example_back_button():
    zorder 200
    textbutton "BACK TO MENU":
        xalign 0.02
        yalign 0.97
        text_size 30
        text_color "#ffffff"
        text_hover_color "#ffd54a"
        background "#8f1d1d"
        hover_background "#b52a2a"
        padding (28, 14)
        action Function(renpy.full_restart, transition=None, label="examples_menu_again")
