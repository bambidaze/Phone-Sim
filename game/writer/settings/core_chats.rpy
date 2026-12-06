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

define chat_xoffset     = -37    # its right edge, from the right edge of the game screen (more negative = further left)
define chat_window_top  = 190    # its top edge, from the top of the game screen
define chat_window_width = 400   # how wide it is
define chat_live_height = 640    # how tall it is in a live chat
define chat_old_height  = 640    # how tall it is in an old chat (the same as a live chat, so it reaches the typing bar)
define chat_live_message_limit = 60   # a live chat draws only its newest messages, so long chats stay fast (0 = draw them all; the saved history is never cut)


##############################################################################
# BUBBLES
##############################################################################

# The bubble pictures. bubble_corner is the size of the rounded corner in the
# picture (it stays sharp when the bubble stretches).
define sent_bubble_image     = "images/phone/sent_bubble.png"        # the player's bubbles
define received_bubble_image = "images/phone/received_bubble.png"    # everyone else's
define bubble_corner         = 32

# Sizes, in pixels
define chat_bubble_max     = 380    # the widest a bubble can grow (keep it under chat_window_width)
define bubble_padding_x    = 20     # space between the bubble's edge and the words, left and right
define bubble_padding_y    = 14     # the same, top and bottom
define bubble_offset_sent  = -20    # nudges the player's bubbles (more negative = further left)
define bubble_offset_recv  = 2      # nudges everyone else's bubbles (bigger = further right)
define message_gap         = 10     # space between one message and the next
define bubble_inner_gap    = 4      # space between the name, the words and the time inside a bubble
define thumbnail_width     = 264    # how wide pictures and video thumbnails are in a chat
define thumbnail_max_height = 420    # how tall they can be: a very tall picture is shrunk to fit (it would crash the game otherwise)

# Builds the two bubbles from the settings above. You don't need to change these.
define sent_bubble     = Frame(sent_bubble_image, bubble_corner, bubble_corner, bubble_corner, bubble_corner)
define received_bubble = Frame(received_bubble_image, bubble_corner, bubble_corner, bubble_corner, bubble_corner)

# The soft outline over each bubble, so bubbles don't sink into the background.
# bubble_edge.png is a thin white ring the same shape as the bubbles, and the
# game colours it.
define bubble_edge_show       = True         # False: no outline
define bubble_edge_image      = "images/phone/bubble_edge.png"
define bubble_edge_sent_color = "#5fd8b0"    # on the player's bubbles (soft light green)
define bubble_edge_recv_color = "#8fa2b2"    # on everyone else's (soft light slate)
define bubble_edge_strength   = 0.30         # 0 = invisible, 1 = full colour


##############################################################################
# CHAT TEXT
##############################################################################

define chat_text_size    = 20           # the words in a bubble
define emoji_size        = 26           # the emoji pictures inside text (pixels, square)
define chat_name_size    = 17           # the name above a bubble (group chats), and the label on a thought card
define chat_time_size    = 15           # the time under a bubble
define system_line_size  = 14           # grey lines like "5 minutes later" and "End of chat"

define wa_text_color      = "#ffffff"   # the words in a bubble
define wa_time_color      = "#d0d7dc"   # the time under a bubble, and the name above it
define system_line_color  = "#8696a0"   # grey lines like "5 minutes later" and "End of chat"


##############################################################################
# THOUGHT CARD
# A think(...) line, or phone_think(...), shows a private thought on a card.
# It fades away by itself after thought_seconds, or sooner when the card is
# clicked. The card is made from the banner pictures, so it matches them.
# While it shows, the whole phone behind it is dimmed, banner included.
##############################################################################

define thought_size          = 18           # how big the thought is
define thought_text_color    = "#ffffff"    # the thought itself
define thought_text_align    = 0.0          # 0 = left, 0.5 = centre
define thought_label_color   = "#aab4be"    # the small label at the top, like "Sam's thoughts..."
define thought_bar_color     = "#232b33"    # the body of the card
define thought_card_alpha    = 0.92         # how solid the body is: 1 = solid, 0.5 = half see-through
define thought_edge_color    = "#394450"    # the thin border
define thought_edge_alpha    = 0.8          # 0 = no border
define thought_accent_show   = True         # True: a coloured bar on the left of the card
define thought_accent_color  = "#8b8fe8"    # its colour (soft violet, so thoughts look different from messages)
define thought_bottom        = 800          # the bottom edge of the card, from the top of the game screen (bigger = lower)
define thought_seconds       = 8            # how long the card stays before it fades away by itself; a click on it clears it sooner (0 = it waits for a click)
define thought_gap           = 0.6          # a short pause after each thought is cleared, in seconds, before the story goes on (0 = no pause)
define thought_click_anywhere = True        # True: a click anywhere on the phone clears the thought card (the space bar and Enter always do). False: only a click on the card itself

define thought_dim           = False        # True: the phone goes dark behind the thought card. False: no dark layer, the phone stays bright
# How dark that layer is, and its colour, are set in core_phone.rpy
# (phone_dim_percent), together with the other dark layers.


##############################################################################
# END CARD
# When the written story is over, the lock screen shows a card made like the
# thought card (it uses the thought card's colours, size and position above),
# but it stays until the player taps it (no dimming, no timer). The slider
# still unlocks the phone, with or without the card.
##############################################################################

define end_card_name = "Dev"                                      # the name on the card: "Dev's thoughts..." (use "" for no name)
define end_card_text = "End of content. See you next episode!"    # the words on the card


##############################################################################
# TYPING BAR
# The bar at the bottom of every chat: a text field with emoji, attach and
# camera icons, and a round mic button. It is only a picture: nothing happens
# when it is clicked. Positions are (x, y) on the phone frame picture.
##############################################################################

define composer_show = True    # False: no typing bar

define composer_bar_image    = "images/phone/composer_bar.png"
define composer_emoji_image  = "images/phone/icon_emoji.png"
define composer_attach_image = "images/phone/icon_attach.png"
define composer_camera_image = "images/phone/icon_camera.png"
define composer_mic_image    = "images/phone/icon_mic.png"

define composer_bar_pos    = (37, 803)
define composer_emoji_pos  = (50, 816)
define composer_attach_pos = (298, 817)
define composer_camera_pos = (339, 817)
define composer_mic_pos    = (401, 808)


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
define reply_button_style = "label"
define reply_trim_words   = 4        # how many words "trimmed" keeps

define reply_max_options  = 5        # the most replies one choice may have (5 pills fit; more squeeze the chat)
define reply_number_keys  = True     # True: pressing 1, 2, 3 or 4 picks a reply too

# THE MENU PILLS: what each reply button looks like. A solid pill with a border
# round it, centred under the chat. With the mouse over it, the whole pill
# changes colour. The pill picture is white, and the game colours it with the
# settings below. reply_pill_corner is the rounded end in the picture. The font
# is font_reply (core_fonts_and_sounds.rpy).
define reply_pill_image       = "images/phone/nav_pill_fill.png"
define reply_pill_corner      = 24

define reply_button_width     = 300   # how wide a pill is (the chat window is chat_window_width)
define reply_button_pad_x     = 18    # space between the pill's edge and its words, left and right
define reply_button_pad_y     = 16    # the same, top and bottom (bigger = fatter pills)
define reply_button_gap       = 10    # space between one pill and the next
define reply_border_width     = 3     # how thick the border is (0 = no border)

define reply_text_size        = 18
define reply_text_color       = "#ffffff"
define reply_body_color       = "#2a343f"   # the pill
define reply_body_alpha       = 0.95        # how solid it is: 1 = solid, lower = more see-through
define reply_border_color     = "#8fa2b2"   # its border
define reply_border_alpha     = 0.9

# With the mouse over a pill:
define reply_hover_text_color   = "#ffffff"
define reply_hover_body_color   = "#1b7a52"
define reply_hover_body_alpha   = 1.0
define reply_hover_border_color = "#5fd8b0"
define reply_hover_border_alpha = 1.0

# Where they sit. The bottom of the buttons is measured from the top of the
# game screen, and the chat window shrinks to stay above them.
define reply_panel_bottom = 905
define reply_window_gap   = 10       # space left between the last message and the buttons

# The game measures each pill's words to know how many lines they need, and
# leaves room for them. reply_line_height is the height of one line of words.
# reply_chars_per_line is only used if a text can't be measured.
define reply_chars_per_line = 25
define reply_line_height    = 22

define reply_send_pause = 0.7        # typing dots shown after a tap, before the player's bubble arrives

# The button words for a reply that is only a picture or a video.
define reply_picture_text = "Send a picture"
define reply_video_text   = "Send a video"


##############################################################################
# SPEED (all times are in real seconds)
# You never write typing dots, pauses or times in a chat. The game works them
# out from the length of each message, using these.
##############################################################################

# How long the typing dots show before a message: so many seconds per letter,
# never shorter or longer than the limits.
define chat_typing_per_char = 0.055
define chat_typing_min      = 0.8
define chat_typing_max      = 4.0

# How long a message stays before the next one starts: the same idea.
define chat_read_per_char = 0.022
define chat_read_min      = 0.4
define chat_read_max      = 1.6

# How fast the phone's clock runs during a chat: game seconds per real second.
define chat_clock_speed = 12

define typing_default_pause = 0.8    # typing dots for a dots-only line, {"kind": "typing"}, that sets no pause
define skip_delay           = 2.0    # wait before an add_mins(...) line ("5 minutes later")
define skip_pause           = 2.0    # wait after it
define system_line_pause    = 2.5    # how long a notice(...) line stays before the chat carries on


##############################################################################
# HOW A CHAT ENDS
#   1. The last message appears, then chat_end_delay passes.
#   2. The contact goes "offline" (not in group chats), then chat_offline_delay
#      passes.
#   3. The grey "End of chat" line appears.
#   4. The chat waits for a click, or closes by itself after system_line_pause
#      if chat_end_waits_for_click is False.
##############################################################################

define chat_end_waits_for_click = True
define chat_end_delay           = 1.0    # wait after the last message
define chat_offline_delay       = 1.5    # wait after the contact goes "offline"


##############################################################################
# CHAT WORDING
##############################################################################

define end_of_chat_text     = "End of chat"       # the grey line at the end of every chat (the date is added after it)
define video_label_text     = "[Video]"           # shown in a chat when a video has no thumbnail
define thinking_text        = "Thoughts..."       # the thought card's label, with no name
define thinking_named_text  = "%s's thoughts..."  # the label with a name (%s is the name)

# The grey line at the top of a chat that is opened again after time has
# passed. %d is the number. The game picks the biggest unit that fits, and
# rounds to the nearest whole number:
#   under 60 minutes   minutes        under 7 days      days
#   under 24 hours     hours          7 days or more    weeks
define later_minute_text  = "1 minute later"
define later_minutes_text = "%d minutes later"
define later_hour_text    = "1 hour later"
define later_hours_text   = "%d hours later"
define later_day_text     = "1 day later"
define later_days_text    = "%d days later"
define later_week_text    = "1 week later"
define later_weeks_text   = "%d weeks later"


##############################################################################
# READ TICKS
# Two small ticks beside the time on every message you send (not in InstaGab
# DMs). Grey: not read yet. Blue: read. When they turn blue, and the lines
# seen() and mark_read(...), are explained at the top of phone/read_ticks.rpy.
# A phone file can change any of these with phone_look, like
#     read_tick_read_color = "#ff5fa2",
##############################################################################

define read_ticks_show        = True        # False = no ticks anywhere
define read_tick_text         = "\u2713\u2713"   # the two tick marks
define read_tick_font         = "DejaVuSans.ttf"  # a font that has the tick mark (comes with Ren'Py)
define read_tick_size         = 17          # how big the ticks are
define read_tick_kerning      = -7          # pulls the two ticks together, so they overlap a little
define read_tick_gap          = 6           # space between the time and the ticks
define read_tick_yoffset      = 0           # moves the ticks down (+) or up (-) to line up with the time
define read_tick_read_color   = "#53bdeb"   # read (blue)
define read_tick_unread_color = None        # not read yet (None = the same colour as the time)
define read_tick_delay        = 1.0         # seen(): the wait before the ticks turn blue
define read_tick_pause        = 1.5         # seen(): the wait after, before the next line

# Someone with no phone of their own in the game (only phone owners can open
# a chat): True = your messages to them turn blue when the chat ends anyway.
# False = they stay grey until that person replies, or a seen() line or
# mark_read(...) says they read them.
define read_ticks_blue_at_end = False

# While the other person shows "online" in a live chat, each message you send
# turns blue by itself, read_tick_online_delay seconds after it goes.
# me("...", read=False) keeps one grey anyway. False = only a reply, seen() or
# mark_read(...) turns them blue.
define read_ticks_while_online = True
define read_tick_online_delay  = 1.5


##############################################################################
# MESSAGES LIST
# The list of contacts, opened from the messages icon on the home screen.
# Chats waiting to be read sit at the top. The rows are banners (core_phone.rpy,
# section BANNERS), and the list starts just under its title bar.
##############################################################################

define messages_title       = "Chats"   # the title on its title bar
define msg_row_gap          = 90        # distance from one row to the next (a row is 80 tall)
define messages_list_bottom = 750       # the bottom edge of the list, from the top of the game screen
