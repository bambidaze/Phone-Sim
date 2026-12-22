##############################################################################
# core_chats.rpy - THE CHATS (WhatsHup) AND THE MESSAGES LIST
#
#   CHAT WINDOW        where the chat sits on the phone, and its size
#   BUBBLES            the message bubbles
#   CHAT TEXT          the size and colour of the words in a chat
#   THOUGHT CARD       the card that shows the player's private thoughts
#   TYPING BAR         the bar at the bottom of every chat
#   REPLY BUTTONS      the buttons that replace it where the player makes a choice
#   SPEED              typing dots, reading time and the clock during a chat
#   HOW A CHAT ENDS    what happens after the last message
#   CHAT WORDING       the grey lines and labels in a chat
#   READ TICKS         the grey and blue ticks on your own messages
#   MESSAGES LIST      the list of contacts ("Chats")
#
# The banner at the top of a chat and on the Messages list rows is in
# core_phone.rpy (section BANNERS). The fonts are in core_fonts_and_sounds.rpy.
##############################################################################


##############################################################################
# CHAT WINDOW
# The window the bubbles scroll in. Live chats, old chats and the dark layer
# behind a thought card all use these, so they always line up. The Gallery,
# the Wallpapers screen and InstaGab use chat_xoffset too.
##############################################################################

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

    std("chat_xoffset", -37)  # its right edge, from the right edge of the game screen (more negative = further left)
    std("chat_window_top", 190)  # its top edge, from the top of the game screen
    std("chat_window_width", 400)  # how wide it is
    std("chat_live_height", 640)  # how tall it is in a live chat
    std("chat_old_height", 640)  # how tall it is in an old chat (the same as a live chat, so it reaches the typing bar)
    std("chat_live_message_limit", 60)  # a live chat draws only its newest messages, so long chats stay fast (0 = draw them all; the saved history is never cut)


    ##############################################################################
    # BUBBLES
    ##############################################################################

    # The bubble pictures. bubble_corner is the size of the rounded corner in the
    # picture (it stays sharp when the bubble stretches).
    std("sent_bubble_image", "engine/phone/images/sent_bubble.png")  # the player's bubbles
    std("received_bubble_image", "engine/phone/images/received_bubble.png")  # everyone else's
    std("bubble_corner", 32)

    # Sizes, in pixels
    std("chat_bubble_max", 380)  # the widest a bubble can grow (keep it under chat_window_width)
    std("bubble_padding_x", 20)  # space between the bubble's edge and the words, left and right
    std("bubble_padding_y", 14)  # the same, top and bottom
    std("bubble_offset_sent", -20)  # nudges the player's bubbles (more negative = further left)
    std("bubble_offset_recv", 2)  # nudges everyone else's bubbles (bigger = further right)
    std("message_gap", 10)  # space between one message and the next
    std("bubble_inner_gap", 4)  # space between the name, the words and the time inside a bubble
    std("thumbnail_width", 264)  # how wide pictures and video thumbnails are in a chat
    std("thumbnail_max_height", 420)  # how tall they can be: a very tall picture is shrunk to fit (it would crash the game otherwise)

    # Builds the two bubbles from the settings above. You don't need to change these.
    std("sent_bubble", Frame(sent_bubble_image, bubble_corner, bubble_corner, bubble_corner, bubble_corner))
    std("received_bubble", Frame(received_bubble_image, bubble_corner, bubble_corner, bubble_corner, bubble_corner))

    # The soft outline over each bubble, so bubbles don't sink into the background.
    # bubble_edge.png is a thin white ring the same shape as the bubbles, and the
    # game colours it.
    std("bubble_edge_show", True)  # False: no outline
    std("bubble_edge_image", "engine/phone/images/bubble_edge.png")
    std("bubble_edge_sent_color", "#5fd8b0")  # on the player's bubbles (soft light green)
    std("bubble_edge_recv_color", "#8fa2b2")  # on everyone else's (soft light slate)
    std("bubble_edge_strength", 0.30)  # 0 = invisible, 1 = full colour


    ##############################################################################
    # CHAT TEXT
    ##############################################################################

    std("chat_text_size", 20)  # the words in a bubble
    std("emoji_size", 26)  # the emoji pictures inside text (pixels, square)
    std("chat_name_size", 17)  # the name above a bubble (group chats), and the label on a thought card
    std("chat_time_size", 15)  # the time under a bubble
    std("system_line_size", 14)  # grey lines like "5 minutes later" and "End of chat"

    std("wa_text_color", "#ffffff")  # the words in a bubble
    std("wa_time_color", "#d0d7dc")  # the time under a bubble, and the name above it
    std("system_line_color", "#8696a0")  # grey lines like "5 minutes later" and "End of chat"


    ##############################################################################
    # THOUGHT CARD
    # A think(...) line, or phone_think(...), shows a private thought on a card.
    # It fades away by itself after thought_seconds, or sooner when the card is
    # clicked. The card is made from the banner pictures, so it matches them.
    # While it shows, the whole phone behind it is dimmed, banner included.
    ##############################################################################

    std("thought_size", 18)  # how big the thought is
    std("thought_text_color", "#ffffff")  # the thought itself
    std("thought_text_align", 0.0)  # 0 = left, 0.5 = centre
    std("thought_label_color", "#aab4be")  # the small label at the top, like "Sam's thoughts..."
    std("thought_bar_color", "#232b33")  # the body of the card
    std("thought_card_alpha", 0.92)  # how solid the body is: 1 = solid, 0.5 = half see-through
    std("thought_edge_color", "#394450")  # the thin border
    std("thought_edge_alpha", 0.8)  # 0 = no border
    std("thought_accent_show", True)  # True: a coloured bar on the left of the card
    std("thought_accent_color", "#8b8fe8")  # its colour (soft violet, so thoughts look different from messages)
    std("thought_bottom", 800)  # the bottom edge of the card, from the top of the game screen (bigger = lower)
    std("thought_seconds", 8)  # how long the card stays before it fades away by itself; a click on it clears it sooner (0 = it waits for a click)
    std("thought_gap", 0.6)  # a short pause after each thought is cleared, in seconds, before the story goes on (0 = no pause)
    std("thought_click_anywhere", True)  # True: a click anywhere on the phone clears the thought card (the space bar and Enter always do). False: only a click on the card itself

    # A PERSON'S OWN THOUGHT CARD. When the player sees through someone else's eyes
    # (become("emma") in the story), their thoughts can have their own colours. A person
    # who is not listed here gets the standard card above. Leave out any colour you don't
    # need, and the standard one is used for it.
    #   bar      the body of the card       edge    the thin border
    #   accent   the bar on the left        label   "Emma's thoughts..."
    #   text     the thought itself
    std("thought_person_colors", {
        "emma": {
            "bar":    "#f9d9e7",    # soft pink
            "edge":   "#e58bb0",    # her bubble edge pink
            "accent": "#d6457f",    # deep rose
            "label":  "#a8607f",    # her dusky pink
            "text":   "#5a1f3d",    # the dark plum of her chat text
        },
    })

    std("thought_dim", False)  # True: the phone goes dark behind the thought card. False: no dark layer, the phone stays bright
    # How dark that layer is, and its colour, are set in core_phone.rpy
    # (phone_dim_percent), together with the other dark layers.


    ##############################################################################
    # END CARD
    # When the written story is over, the lock screen shows a card made like the
    # thought card (it uses the thought card's colours, size and position above),
    # but it stays until the player taps it (no dimming, no timer). The slider
    # still unlocks the phone, with or without the card.
    ##############################################################################

    std("end_card_name", "Dev")  # the name on the card: "Dev's thoughts..." (use "" for no name)
    std("end_card_text", "End of content. See you next episode!")  # the words on the card


    ##############################################################################
    # TYPING BAR
    # The bar at the bottom of every chat: a text field with emoji, attach and
    # camera icons, and a round mic button. It is only a picture: nothing happens
    # when it is clicked. Positions are (x, y) on the phone frame picture.
    ##############################################################################

    std("composer_show", True)  # False: no typing bar

    std("composer_bar_image", "engine/phone/images/composer_bar.png")
    std("composer_emoji_image", "engine/phone/images/icon_emoji.png")
    std("composer_attach_image", "engine/phone/images/icon_attach.png")
    std("composer_camera_image", "engine/phone/images/icon_camera.png")
    std("composer_mic_image", "engine/phone/images/icon_mic.png")

    std("composer_bar_pos", (37, 803))
    std("composer_emoji_pos", (50, 816))
    std("composer_attach_pos", (298, 817))
    std("composer_camera_pos", (339, 817))
    std("composer_mic_pos", (401, 808))


    ##############################################################################
    # REPLY BUTTONS
    # Where a chat reaches a choice (see chat_choices.rpy), these buttons take the
    # typing bar's place. Tapping one sends it as the player's message.
    ##############################################################################

    # WHAT A BUTTON SHOWS
    #   "full"      the whole reply, exactly as it will be sent
    #   "trimmed"   only the first few words of it, then "..."
    #   "label"     the short label the writer gave it (label="Be careful"), or the
    #               trimmed words if that reply has no label
    std("reply_button_style", "label")
    std("reply_trim_words", 4)  # how many words "trimmed" keeps

    std("reply_max_options", 5)  # the most replies one choice may have (5 pills fit; more squeeze the chat)
    std("reply_number_keys", True)  # True: pressing 1, 2, 3 or 4 picks a reply too

    # THE MENU PILLS: what each reply button looks like. A solid pill with a border
    # round it, centred under the chat. With the mouse over it, the whole pill
    # changes colour. The pill picture is white, and the game colours it with the
    # settings below. reply_pill_corner is the rounded end in the picture. The font
    # is font_reply (core_fonts_and_sounds.rpy).
    std("reply_pill_image", "engine/phone/images/nav_pill_fill.png")
    std("reply_pill_corner", 24)

    std("reply_button_width", 300)  # how wide a pill is (the chat window is chat_window_width)
    std("reply_button_pad_x", 18)  # space between the pill's edge and its words, left and right
    std("reply_button_pad_y", 16)  # the same, top and bottom (bigger = fatter pills)
    std("reply_button_gap", 10)  # space between one pill and the next
    std("reply_border_width", 3)  # how thick the border is (0 = no border)

    std("reply_text_size", 18)
    std("reply_text_color", "#ffffff")
    std("reply_body_color", "#2a343f")  # the pill
    std("reply_body_alpha", 0.95)  # how solid it is: 1 = solid, lower = more see-through
    std("reply_border_color", "#8fa2b2")  # its border
    std("reply_border_alpha", 0.9)

    # With the mouse over a pill:
    std("reply_hover_text_color", "#ffffff")
    std("reply_hover_body_color", "#1b7a52")
    std("reply_hover_body_alpha", 1.0)
    std("reply_hover_border_color", "#5fd8b0")
    std("reply_hover_border_alpha", 1.0)

    # Where they sit. The bottom of the buttons is measured from the top of the
    # game screen, and the chat window shrinks to stay above them.
    std("reply_panel_bottom", 905)
    std("reply_window_gap", 10)  # space left between the last message and the buttons

    # The game measures each pill's words to know how many lines they need, and
    # leaves room for them. reply_line_height is the height of one line of words.
    # reply_chars_per_line is only used if a text can't be measured.
    std("reply_chars_per_line", 25)
    std("reply_line_height", 22)

    std("reply_send_pause", 0.7)  # typing dots shown after a tap, before the player's bubble arrives

    # The button words for a reply that is only a picture or a video.
    std("reply_picture_text", "Send a picture")
    std("reply_video_text", "Send a video")


    ##############################################################################
    # SPEED (all times are in real seconds)
    # You never write typing dots, pauses or times in a chat. The game works them
    # out from the length of each message, using these.
    ##############################################################################

    # How long the typing dots show before a message: so many seconds per letter,
    # never shorter or longer than the limits.
    std("chat_typing_per_char", 0.055)
    std("chat_typing_min", 0.8)
    std("chat_typing_max", 4.0)

    # How long a message stays before the next one starts: the same idea.
    std("chat_read_per_char", 0.022)
    std("chat_read_min", 0.4)
    std("chat_read_max", 1.6)
    # Messages already waiting when a chat is opened (sent before the owner looked)
    # show at once, with no typing dots, this many seconds apart.
    std("waiting_message_pause", 0.5)

    # A message deleted with marks=True (delete_mine, delete_theirs, delete_chat) leaves a
    # grey mark in its place.
    std("deleted_mine_text", "You deleted this message")
    std("deleted_theirs_text", "This message was deleted")
    std("deleted_icon", "\u2298")  # the small crossed circle in front of it

    # How fast the phone's clock runs during a chat: game seconds per real second.
    std("chat_clock_speed", 12)

    std("typing_default_pause", 0.8)  # typing dots for a dots-only line, {"kind": "typing"}, that sets no pause
    std("skip_delay", 2.0)  # wait before an add_mins(...) line ("5 minutes later")
    std("skip_pause", 2.0)  # wait after it
    std("system_line_pause", 2.5)  # how long a notice(...) line stays before the chat carries on


    ##############################################################################
    # HOW A CHAT ENDS
    #   1. The last message appears, then chat_end_delay passes.
    #   2. The contact goes "offline" (not in group chats), then chat_offline_delay
    #      passes.
    #   3. The grey "End of chat" line appears.
    #   4. The chat waits for a click, or closes by itself after system_line_pause
    #      if chat_end_waits_for_click is False.
    ##############################################################################

    std("chat_end_waits_for_click", True)
    std("chat_end_delay", 1.0)  # wait after the last message
    std("chat_offline_delay", 1.5)  # wait after the contact goes "offline"


    ##############################################################################
    # CHAT WORDING
    ##############################################################################

    std("end_of_chat_text", "End of chat")  # the grey line at the end of every chat (the date is added after it)
    std("video_label_text", "[Video]")  # shown in a chat when a video has no thumbnail
    std("thinking_text", "Thoughts...")  # the thought card's label, with no name
    std("thinking_named_text", "%s's thoughts...")  # the label with a name (%s is the name)

    # The grey line at the top of a chat that is opened again after time has
    # passed. %d is the number. The game picks the biggest unit that fits, and
    # rounds to the nearest whole number:
    #   under 60 minutes   minutes        under 7 days      days
    #   under 24 hours     hours          7 days or more    weeks
    std("later_minute_text", "1 minute later")
    std("later_minutes_text", "%d minutes later")
    std("later_hour_text", "1 hour later")
    std("later_hours_text", "%d hours later")
    std("later_day_text", "1 day later")
    std("later_days_text", "%d days later")
    std("later_week_text", "1 week later")
    std("later_weeks_text", "%d weeks later")


    ##############################################################################
    # READ TICKS
    # Two small ticks beside the time on every message you send (not in InstaGab
    # DMs). Grey: not read yet. Blue: read. When they turn blue, and the lines
    # seen() and mark_read(...), are explained at the top of engine/phone/code/read_ticks.rpy.
    # A phone file can change any of these with phone_look, like
    #     read_tick_read_color = "#ff5fa2",
    ##############################################################################

    std("read_ticks_show", True)  # False = no ticks anywhere
    std("read_tick_text", "\u2713\u2713")  # the two tick marks
    std("read_tick_font", "DejaVuSans.ttf")  # a font that has the tick mark (comes with Ren'Py)
    std("read_tick_size", 17)  # how big the ticks are
    std("read_tick_kerning", -7)  # pulls the two ticks together, so they overlap a little
    std("read_tick_gap", 6)  # space between the time and the ticks
    std("read_tick_yoffset", 0)  # moves the ticks down (+) or up (-) to line up with the time
    std("read_tick_read_color", "#53bdeb")  # read (blue)
    std("read_tick_unread_color", None)  # not read yet (None = the same colour as the time)
    std("read_tick_delay", 1.0)  # seen(): the wait before the ticks turn blue
    std("read_tick_pause", 1.5)  # seen(): the wait after, before the next line

    # Someone with no phone of their own in the game (only phone owners can open
    # a chat): True = your messages to them turn blue when the chat ends anyway.
    # False = they stay grey until that person replies, or a seen() line or
    # mark_read(...) says they read them.
    std("read_ticks_blue_at_end", False)

    # While the other person shows "online" in a live chat, each message you send
    # turns blue by itself, read_tick_online_delay seconds after it goes.
    # me("...", read=False) keeps one grey anyway. False = only a reply, seen() or
    # mark_read(...) turns them blue.
    std("read_ticks_while_online", True)
    std("read_tick_online_delay", 1.5)


    ##############################################################################
    # MESSAGES LIST
    # The list of contacts, opened from the messages icon on the home screen.
    # Chats waiting to be read sit at the top. The rows are banners (core_phone.rpy,
    # section BANNERS), and the list starts just under its title bar.
    ##############################################################################

    std("messages_title", "Chats")  # the title on its title bar
    std("msg_row_gap", 90)  # distance from one row to the next (a row is 80 tall)
    std("messages_list_bottom", 750)  # the bottom edge of the list, from the top of the game screen
