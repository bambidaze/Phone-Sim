##############################################################################
# core_phone.rpy - THE PHONE ITSELF
#
# How the phone looks and behaves around the apps:
#   LOCK SCREEN            the big clock and date, and the unlock slider
#   HOME SCREEN            the app icons and the red badge
#   WALLPAPERS             the lock screen wallpaper and the home screen choices
#   NAVIGATION BUTTONS     the three buttons along the bottom of the phone
#   STATUS BAR             the small clock, signal, battery and percentage
#   DARK PANELS            the see-through panels behind the clock, the status
#                          bar and the navigation buttons
#   BANNERS                the new-message notification, the chat header, the
#                          Messages list rows and the title bars
#   CHAT BACKGROUND        the picture behind chats, the Messages list and the
#                          Gallery
#   SCROLL HANDLE          the thin scroll bar used everywhere on the phone
#   CLOCK JUMPS            how the clock races forward between scenes
#
# HOW POSITIONS WORK ON THE PHONE
# The phone frame picture (engine/phone/images/phone_frame.png) is 471 x 945 and sits
# against the right edge of the game screen, 50 pixels down. Two kinds of
# position are used:
#   offsets, like -48     measured from the right edge of the game screen
#                         (more negative = further left)
#   (x, y) pairs          measured from the top-left corner of the phone
#                         frame picture (bigger x = further right, bigger
#                         y = lower)
# Each setting below says which kind it is.
##############################################################################


##############################################################################
# LOCK SCREEN
# The big clock and date also show on the home screen. A dark panel sits
# behind them (see DARK PANELS).
##############################################################################

# ----- the big clock and the date -----

##############################################################################
# ENGINE FILE: THE STANDARD SETTINGS. Don't edit this file. An engine update
# replaces the whole engine folder, and anything changed here would be lost.
#
# Every line below is a setting's STANDARD value, written as
#     std("name", value)        # what it does
# TO CHANGE ONE: copy it into writer/settings/advanced.rpy and write it as
#     define name = value
# Your line wins. Delete your line and the standard value comes back.
# The settings a writer changes most (words, sounds, wallpapers, timings) are
# already in writer/settings/phone.rpy and writer/settings/tablet.rpy.
##############################################################################

init -10 python:

    std("clock_size", 80)  # how big the time is
    std("date_size", 28)  # how big the date is
    std("clock_xoffset", -140)  # the right edge of the time (offset)
    std("clock_ypos", 280)  # the top of the time, from the top of the game screen
    std("date_xoffset", -160)  # the right edge of the date (offset)
    std("date_ypos", 370)  # the top of the date, from the top of the game screen

    # Moves the time, the date and their panel together, keeping them in the same
    # places relative to each other.
    std("clock_group_xoffset", 0)  # negative = further left, positive = further right
    std("clock_group_yoffset", -60)  # negative = higher up, positive = lower down

    # ----- the "slide to unlock" slider -----
    # The track and knob pictures are engine/phone/images/lock_track.png (320 x 70) and
    # engine/phone/images/lock_knob.png. The font is font_button (core_fonts_and_sounds.rpy).
    std("slide_to_unlock_text", "slide to unlock")  # the words on the slider
    std("slider_text_size", 20)  # how big those words are
    std("slider_arrow_size", 36)  # how big the » on the knob is
    std("lock_slider_xoffset", -68)  # the slider's right edge (offset)
    std("lock_slider_ypos", 828)  # the slider's top, from the top of the game screen
    std("lock_slide_unlock_x", 200)  # how far the knob must be dragged to unlock (bigger = further)
    std("lock_slider_text_x", 195)  # the middle of "slide to unlock", from the slider's left edge
    std("lock_slider_text_color", "#ffffff99")  # "slide to unlock" (the last two letters are how solid)
    std("lock_slider_arrow_color", "#333333")  # the » on the knob
    std("lock_track_panel", False)  # True = the track looks like the dark panel behind the big clock (DARK PANELS)
    std("lock_track_layers", 1)  # how solid the track is: 1 = as the picture, 2 = more solid, 3 = more still
    std("lock_track_color", None)  # None = the picture's own white, or a colour like "#f7c6da" to tint it


    ##############################################################################
    # HOME SCREEN
    # The four app icons along the bottom (calls, messages, InstaGab, gallery), and
    # the red badge on the messages icon that counts the chats waiting.
    ##############################################################################

    std("home_icon_size", 65)  # each icon's width and height
    std("home_icons_gap", 25)  # space between the icons
    std("home_icons_xoffset", -65)  # the right edge of the row of icons (offset)
    std("home_icons_ypos", 830)  # the top of the row, from the top of the game screen
    std("home_badge_xoffset", -237)  # the red badge's right edge (offset)
    std("home_badge_ypos", 823)  # the red badge's top, from the top of the game screen
    std("home_ig_badge_xoffset", -147)  # the red circle on the InstaGab icon: its right edge (offset). It counts DMs waiting and new activity
    std("badge_size", 16)  # the number on every red badge (home screen and InstaGab)

    # THE INSTAGAB LOCK. With this on, the InstaGab icon does nothing when tapped (it still reacts to
    # the mouse) until there is something in InstaGab: a post in Sam's feed, a message or request or
    # notification waiting for him, or the story waiting for him to open it. Then it unlocks by itself.
    std("ig_lock_enabled", True)  # False: the icon always works


    ##############################################################################
    # WALLPAPERS
    # The LOCK screen wallpaper never changes while playing.
    # The HOME screen wallpaper is the player's choice. It starts as
    # home_wallpaper_start, and the player changes it from the Gallery's
    # "Wallpapers" button. The choice is saved with the game.
    #
    # A wallpaper is a picture made on wallpaper_template.png, 471 x 945, the same
    # size as the phone frame. Everything uses the short name, never a file path:
    # the paths are only written here.
    #
    #   system_wallpapers   wallpapers you provide. One line each:
    #                       ("short name", "the normal picture", "the wallpaper")
    #                       Both files go in game/writer/media/wallpapers/
    #   picture_wallpapers  wallpapers made from pictures in the story. The short
    #                       name is the picture's own short name (from
    #                       writer_pictures_and_videos.rpy), and the wallpaper file
    #                       goes in that person's wallpapers folder, like
    #                       game/writer/cast/emma/wallpapers/
    #                       A picture only becomes a choice once the player has
    #                       seen it in a chat. A picture with no line here has no
    #                       "Set as home wallpaper" button.
    ##############################################################################

    std("lock_wallpaper", "writer/media/wallpapers/bugatti_1_w.png")
    std("home_wallpaper_start", "bugatti_1")  # a short name from system_wallpapers

    ##############################################################################
    # PHONES
    # Every phone in the game has its own file in game/writer/cast/<id>/, named after
    # its owner (phone_sam.rpy, phone_emma.rpy). Its frame, lock screen, home
    # wallpaper, bubbles and colours are set there. Anything a phone file leaves out
    # uses the standard settings in this file and core_chats.rpy.
    # The player's phone (player_id in writer_game_setup.rpy) is the first phone.
    ##############################################################################

    # PICKING UP ANOTHER PHONE (phone_unlock.rpy)
    # The number pad for a phone with a lock code (lock_code in its phone file):
    std("keypad_title_text", "Enter passcode")
    std("keypad_wrong_text", "Wrong code")
    std("keypad_cancel_text", "Cancel")
    std("keypad_delete_text", "Delete")
    std("keypad_top", 300)  # its top edge, from the top of the game screen
    std("keypad_key_size", 96)  # how big each number key is
    std("keypad_key_gap", 22)  # the space between the keys
    std("keypad_key_alpha", 0.28)  # how solid the key circles are (0 to 1)
    std("keypad_text_color", "#ffffff")
    std("keypad_text_size", 40)
    std("keypad_dim_color", "#000000e6")  # the dark layer over the lock screen (the last two letters are how solid: 00 clear, ff solid)
    std("keypad_auto_speed", 0.35)  # unlock_phone(..., auto=True): seconds between each digit
    # The button that ends browse_phone, beside the phone:
    std("browse_button_xpos", 0.30)  # across the game screen (0 = left edge, 1 = right edge)
    std("browse_button_ypos", 0.86)  # down the game screen
    std("browse_button_size", 34)
    # The "Save to my phone" button on a picture in someone else's phone:
    std("save_to_my_phone_text", "Save to my phone")
    std("save_to_my_phone_done_text", "Saved")

    std("system_wallpapers", [
        ("bugatti_1", "writer/media/wallpapers/bugatti_1.png", "writer/media/wallpapers/bugatti_1_w.png"),
        ("bugatti_2", "writer/media/wallpapers/bugatti_2.png", "writer/media/wallpapers/bugatti_2_w.png"),
    ])

    std("picture_wallpapers", {
        "wife_1":  "writer/cast/emma/wallpapers/wife_1_w.png",
        "megan_1": "writer/cast/megan/wallpapers/megan_1_w.png",
        "bethany_2": "writer/cast/bethany/wallpapers/bethany_2_w.png",
        "tammy_1": "writer/cast/tammy/wallpapers/tammy_1_w.png",
        "tammy_2": "writer/cast/tammy/wallpapers/tammy_2_w.png",
    })


    ##############################################################################
    # NAVIGATION BUTTONS
    # The square, circle and back buttons along the bottom of the phone. They are
    # white pictures (nav_square, nav_circle, nav_back in engine/phone/images/) that the
    # game colours.
    ##############################################################################

    std("nav_button_color", "#ffffff")  # the buttons normally
    std("nav_button_hover_color", "#25D366")  # a button when the mouse is over it
    # The circle sits in the middle; the square and the back button sit this many
    # pixels to its left and right, grouped near the middle as on a real phone.
    # (Change it with nav_pill_rect below, so the pill still fits round them.)
    std("nav_button_gap", 92)

    # The long dark pill behind the three buttons, so they show on a light
    # wallpaper. Its colours are in DARK PANELS.
    std("nav_pill_show", True)
    std("nav_pill_fill_image", "engine/phone/images/nav_pill_fill.png")
    std("nav_pill_edge_image", "engine/phone/images/nav_pill_edge.png")
    std("nav_pill_corner", 24)  # the rounded end in the picture
    std("nav_pill_rect", (102, 868, 264, 48))  # (x, y, width, height) on the frame picture: 12 pixels past the outer buttons (was (69, 868, 330, 48) with a gap of 125)


    ##############################################################################
    # STATUS BAR
    # The strip at the top of the phone screen. On the left: the small clock, which
    # shows the game's own time. On the right: the signal bars with "5G" above
    # them, the battery, and the battery percentage. It shows on every phone
    # screen. Positions are (x, y) on the frame picture.
    #
    # THE BATTERY. In the story:   $ set_battery(3)
    # Any number from 0 to 100 works: the battery's fill and the percentage both show
    # it exactly. It goes down by itself when the clock jumps forward, and is saved
    # with the game.
    #
    # THE SIGNAL. In the story:   $ set_signal(False)   greyed-out bars with an x
    #                             $ set_signal(True)    back to the normal 5G bars
    # It stays as the story left it, and is saved with the game.
    ##############################################################################

    std("status_bar_show", True)  # False: no status bar at all

    # Moves the whole status row up or down together: the small clock, the signal,
    # the battery, the percentage and the two dark pills. Bigger = lower.
    std("status_row_yoffset", -1)

    # ----- the small clock (left) -----
    std("status_clock_show", True)
    std("status_clock_size", 14)
    std("status_clock_color", "#ffffff")
    std("status_clock_pos", (71, 41))  # the left end of the text, and its vertical middle

    # ----- the signal (one picture: the bars with "5G" above them) -----
    std("status_signal_show", True)
    std("status_signal_image", "engine/phone/images/status_signal_5g.png")
    std("status_signal_none_image", "engine/phone/images/status_signal_none.png")  # no signal: greyed bars with an x
    std("status_signal_pos", (297, 28))

    # ----- the battery -----
    # Drawn by the game, the same as the tablet's (its colours are in core_tablet.rpy).
    std("battery_start_level", 52)  # the level a new game starts at
    std("battery_per_hour", 5)  # how much it goes down for every hour the clock jumps. 0 = it never changes by itself
    std("battery_lowest", 3)  # it stops here, and the charger thought shows
    std("battery_charge_per_minute", 1)  # how fast it fills up again after that
    std("battery_low_thought", "Oh dang, need to plug in my charger.")  # "" = no thought
    std("status_battery_pos", (337, 29))

    # ----- the percentage (right of the battery) -----
    std("status_percent_show", True)
    std("status_percent_size", 12)
    std("status_percent_color", "#ffffff")
    std("status_percent_pos", (385, 41))  # the left end of the text, and its vertical middle


    ##############################################################################
    # DARK PANELS
    # On a light wallpaper, white text and icons are hard to read. These are dark,
    # see-through, rounded panels drawn BEHIND them: one behind the big clock and
    # date, two small pills behind the status bar, and the pill behind the
    # navigation buttons (see NAVIGATION BUTTONS). On a dark background only their
    # thin light edge shows, faintly.
    #
    # The clock panel and the status pills fit their text by themselves (so "3%"
    # gets a shorter pill than "100%"). If the game ever can't measure a text, it
    # uses the fallback size instead and carries on.
    #
    # Rectangles are (x, y, width, height) on the frame picture. The pictures are
    # white, and the game colours them with the settings below.
    ##############################################################################

    # ----- the colours, shared by every panel -----
    std("panel_color", "#0c1016")  # the dark body
    std("panel_alpha", 0.46)  # how solid the body is: 0 = invisible, 1 = solid
    std("panel_edge_color", "#ffffff")  # the thin edge
    std("panel_edge_alpha", 0.18)  # how strong the edge is: 0 = no edge

    # ----- behind the big clock and the date -----
    std("clock_panel_show", True)
    std("clock_panel_fill_image", "engine/phone/images/clock_panel_fill.png")
    std("clock_panel_edge_image", "engine/phone/images/clock_panel_edge.png")
    std("clock_panel_corner", 30)  # the rounded corner in the picture
    std("clock_panel_padding", (28, 10, 28, 19))  # space round the text: left, top, right, bottom
    std("clock_panel_fallback", (104, 212, 258, 160))  # used only if the text can't be measured

    # ----- the two small pills behind the status bar -----
    std("status_pills_show", True)
    std("status_pill_fill_image", "engine/phone/images/status_pill_fill.png")
    std("status_pill_edge_image", "engine/phone/images/status_pill_edge.png")
    std("status_pill_corner", 16)
    std("status_pill_height", 28)
    std("status_pill_center_y", 40)  # the pills' vertical middle (the line the icons sit on)
    std("status_pill_pad_x", 18)  # left pill: space each side of the small clock
    std("status_pill_right_padding", (11, 12))  # right pill: space left of the signal, right of the percentage
    std("status_pill_left_fallback", (45, 23, 76, 34))  # used only if the text can't be measured
    std("status_pill_right_fallback", (286, 23, 138, 34))


    ##############################################################################
    # BANNERS
    # One banner design is used for the new-message notification, the header at
    # the top of a chat, each row of the Messages list, and the title bars of the
    # Messages list, Gallery and Wallpapers screen.
    # It is built from five white pictures in engine/phone/images/ (new_banner_fill,
    # new_banner_edge, new_banner_accent, new_banner_ring, new_banner_mask) that
    # the game colours from the settings below.
    ##############################################################################

    # ----- where banners sit -----
    std("banner_top", 123)  # the top of the banner in chats and notifications, from the top of the game screen
    std("banner_x", -48)  # the banner's right edge (offset)

    # ----- size and look -----
    std("new_banner_width", 380)
    std("new_banner_height", 80)
    std("new_banner_color", "#232b33")  # the body
    std("new_banner_alpha", 0.85)  # how solid the body is: 1 = solid, 0 = invisible (the text and avatar stay solid)
    std("new_banner_edge_color", "#394450")  # the thin border (and the ring on old chats)
    std("new_banner_edge_alpha", 0.8)  # how strong the border is: 0 = no border
    std("new_banner_show_accent", False)  # True: a coloured bar on the left of new banners
    std("new_banner_accent_color", "#25D366")  # the colour of that bar
    std("new_banner_show_ring", False)  # True: a ring round the avatar
    std("new_banner_ring_color", "#25D366")  # the colour of that ring (new and online)
    std("new_banner_dot_color", "#25D366")  # the dot on the notification
    std("new_banner_name_color", "#ffffff")  # the name
    std("new_banner_name_size", 24)
    std("new_banner_status_color", "#aab4be")  # the small words under the name
    std("new_banner_status_size", 16)

    # ----- the title bars -----
    std("title_banner_height", 80)  # how tall a title bar is
    std("title_banner_gap", 10)  # space between the title bar and the list under it
    std("messages_title_size", 28)  # how big the title is ("Chats", "Gallery", "Wallpapers")

    # ----- the status words, and their colours -----
    # The story uses the codes online, offline, new and notify. These are the words
    # the player sees.
    std("status_online_text", "ONLINE")
    std("status_offline_text", "OFFLINE")
    std("status_new_text", "New Message")
    std("status_notify_text", "Message Notification")
    std("status_typing_text", "typing...")

    std("status_online_color", "#25D366")  # "online"
    std("status_new_color", "#25D366")  # "New Message"
    std("status_typing_color", "#25D366")  # "typing..."
    std("status_offline_color", "#FF3B30")  # "offline"
    std("status_other_color", "#ffffff")  # notification banners, and any other status

    # ----- the new-message notification (every day of the game) -----
    std("notify_delay", 0.5)  # seconds to wait before the banner appears
    std("notify_time", 3.0)  # seconds the banner stays


    ##############################################################################
    # CHAT BACKGROUND
    # The picture behind live chats, old chats, the Messages list, the Gallery and
    # the Wallpapers screen. (The lock and home screens have their wallpapers.)
    # It must be 471 x 945, the same size as the phone frame.
    ##############################################################################

    std("chat_background_image", "engine/phone/images/background_chat.png")  # None = plain black
    std("chat_background_alpha", 1.0)  # how strong the picture is: 1 = full, 0.5 = half, 0 = invisible
    std("chat_base_color", "#000000")  # the colour inside the phone behind the picture (and behind a see-through picture)
    std("chat_screen_black", False)  # True: the whole game screen goes black behind chats, the Messages list and the Gallery.
                                          # False: the scene stays visible behind them and only the inside of the phone is black.


    ##############################################################################
    # SCROLL HANDLE
    # The thin rounded handle on every scrolling window on the phone: chats, old
    # chats, the Messages list, the Gallery, the Wallpapers screen and InstaGab.
    # It only shows when there is more than fits, and has no track behind it.
    ##############################################################################

    std("scrollbar_handle_image", "engine/phone/images/scroll_handle.png")
    std("scrollbar_handle_width", 6)  # how wide the handle is
    std("scrollbar_handle_inset", 6)  # gap between the handle and the right edge of the window
    std("scrollbar_handle_alpha", 0.55)  # how see-through it is: 1 = solid white, 0.3 = faint
    std("scrollbar_handle_hover_color", "#dfe6ec")  # its colour when the mouse is over it
    std("scrollbar_handle_hover_alpha", 1.0)  # how solid it gets when the mouse is over it
    std("scrollbar_top_gap", 15)  # space at the top, so the handle doesn't touch the banner above


    ##############################################################################
    # CLOCK JUMPS
    # When the story moves the clock on (time_lapse, time_lapse_by,
    # time_lapse_next_day), the phone's clock races forward to the new time while
    # the speed-up sound plays.
    ##############################################################################

    std("time_lapse_seconds", 1.2)  # how long the race takes, in real seconds
    std("time_lapse_ease", True)  # True: starts slow, speeds up, then slows. False: a steady speed
    std("time_lapse_dim", True)  # True: the phone goes dark while the clock races, with the big clock and date staying bright on top. False: no dimming

    # THE DARK LAYER. One setting for every place the phone goes dark: a thought card,
    # the clock race, and the InstaGab friend request card.
    std("phone_dim_percent", 80)  # how dark: 0 = not at all, 100 = solid
    std("phone_dim_color", "#000000")  # the colour of the dark layer (black)


    ##############################################################################
    # THE TWO NAME QUESTIONS
    # False: the question is never asked.
    ##############################################################################

    std("ask_names_at_start", True)  # new game: "Would you like to change the default names?" (False: the default names)
    std("ask_name_or_nickname", True)  # a person's first message: first name or nickname? (False: the first name)

    ##############################################################################
    # HINT BOX
    # A small box on the left of the game screen, beside the phone, that tells the player
    # what the story is waiting for ("You have a message from Emma"). It appears when
    # something is waiting and goes when it has been dealt with. Nothing needs writing in
    # the story. (For the free-roam line, see the top of engine/phone/code/hints.rpy.)
    # Positions are measured from the top-left corner of the game screen.
    ##############################################################################

    std("hint_enabled", True)  # False: no hint box at all
    std("hint_pos", (60, 20))  # its top-left corner: (across, down)
    std("hint_width", 420)  # the widest it can grow (longer words wrap onto a second line)
    std("hint_padding", (16, 8))  # space between the box's edge and the words: (left and right, top and bottom)
    std("hint_box_color", "#d9d9d9")  # the box (light grey)
    std("hint_box_alpha", 0.95)  # how solid it is: 1 = solid, lower = more see-through
    std("hint_text_color", "#111111")  # the words (black)
    std("hint_size", 18)
    std("hint_font", font_inter_medium)  # a short font name from core_fonts_and_sounds.rpy
    std("hint_prefix", "Hint: ")  # the word in front of every hint

    # The words. %s is the person's name, as the player chose it.
    std("hint_message_text", "You have a message from %s.")
    std("hint_message_out_text", "Message %s.")  # start_message: the owner of the phone writes first
    std("hint_dm_text", "You have an InstaGab message from %s.")
    std("hint_request_text", "You have a pending friend request on InstaGab.")
    std("hint_instagab_text", "Respond to a post in InstaGab.")
    std("hint_comment_text", "Add a comment to this post.")
    std("hint_continue_text", "Tap to continue.")
    std("hint_answer_text", "Tap the green button to answer the call.")
    std("hint_hangup_text", "Tap the red button to end the call.")
    std("hint_dial_text", "Tap the green button to call.")
    std("hint_browse_text", "Look around the phone, then press \"%s\".")  # browse_phone: %s is the button's words
    std("hint_slide_text", "Slide to unlock %s's phone.")  # a locked phone with a code: the owner's name
    std("hint_code_text", "Type in %s's code: %s")  # the number pad is open: the owner's name, then the code
    std("hint_reply_text", "Choose a reply.")
    std("hint_queued_call_text", "Open Calls and call %s.")
    std("hint_end_text", "That's all for now. Tap the card, then slide to unlock to look around the phone.")
    std("hint_time_text", "Time is passing...")  # the clock is moving on by itself
    std("hint_default_text", "Tap to carry on.")  # nothing else is waiting: the box is never empty
