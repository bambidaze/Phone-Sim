##############################################################################
# core_instagab.rpy - INSTAGAB, THE PICTURE-SHARING APP
#
# Every look-and-feel setting for InstaGab: the background, where things sit,
# fonts, colours and sizes, and the wording on its pages.
#
# The PEOPLE on InstaGab (their bios, followers and the pictures they had
# posted before the game starts) are not here. They are in
#     game/writer/cast/<id>/   (one file per person: ig_emma.rpy, ig_tammy.rpy...)
# The guide to the story lines (insta_...) is writer/cast/ig_template.rpy.
# Nothing in this file needs changing to write story.
#
# The background is two white pictures that the game colours:
#   instagab_bg_shape.png   the shape of the phone's screen (the background colour)
#   instagab_pattern.png    the little drawings (the pattern colour)
# The icons (ig_home.png, ig_heart.png ...) are white pictures that the game
# colours too. All of them are in game/engine/phone/images/.
#
# Positions on InstaGab pages are measured from the top of the game screen.
# The pages are as wide as the chats (ig_page_w), and sit in the same place
# (chat_xoffset, in core_chats.rpy).
##############################################################################

# ----- the background -----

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

    std("ig_bg_shape", "engine/phone/images/instagab_bg_shape.png")
    std("ig_pattern", "engine/phone/images/instagab_pattern.png")
    std("ig_bg_color", "#fbf3e4")  # the background (cream)
    std("ig_pattern_color", "#c9a24a")  # the little drawings (gold)
    std("ig_pattern_alpha", 0.18)  # how strong the drawings are: 0 = gone, 1 = full colour

    # The flat bands (the top strip, the posts, the bottom bar) sit on this colour.
    std("ig_panel_color", "#fdf7f0")  # the colour of the bands
    std("ig_panel_alpha", 0.93)  # 1 = solid, lower lets the drawings show through a little
    std("ig_line_color", "#e2d4bc")  # the thin lines between the bands

    # ----- where things sit (pixels from the top of the game screen) -----
    std("ig_page_w", 400)  # the width of the page (the same window as the chats)
    std("ig_top", 118)  # the top edge of the top strip (bigger = lower, away from the status pills)
    std("ig_strip_h", 52)  # how tall the top strip is
    std("ig_bar_top", 846)  # the top edge of the bottom bar
    std("ig_bar_height", 60)  # how tall the bottom bar is

    # ----- fonts, colours and sizes -----
    std("ig_font", font_inter_medium)  # the small words and the captions
    std("ig_font_bold", font_inter_bold)  # names and numbers
    std("ig_font_semi", font_inter_semibold)  # the buttons and the page titles

    std("ig_text_color", "#221a1f")  # names, numbers and captions
    std("ig_muted_color", "#7d7278")  # "View all comments", "Add a comment...", the time
    std("ig_label_color", "#6b5d4a")  # the small words under the numbers on a profile
    std("ig_icon_color", "#221a1f")  # the icons
    std("ig_icon_hover_color", "#c13584")  # an icon when the mouse is over it
    std("ig_like_color", "#ff3b30")  # the heart once something is liked
    std("ig_heart_size", 28)  # the heart under a post (the feed and the comments page)
    std("ig_comments_side_w", 120)  # the width reserved for the heart and the likes beside the picture
    std("ig_comments_side_gap", 20)  # the gap between the picture and the heart
    std("ig_heart_disc_pad", 6)  # how far the circle behind the heart reaches beyond it (smaller than ig_hover_glow_pad, which the other icons use)
    std("ig_scroll_handle_color", "#c9a24a")  # the scroll handle on InstaGab pages (gold)
    std("ig_scroll_handle_hover_color", "#a9812c")  # the scroll handle with the mouse over it
    std("ig_scroll_handle_alpha", 0.9)  # how solid the InstaGab handle is: 1 = solid
    std("ig_heart_color", "#ffffff")  # the heart before it is liked (white, turns ig_like_color when liked)

    std("ig_ring_color", "#c13584")  # the coloured ring round an avatar
    std("ig_ring_none_color", "#ffffff")  # the plain ring on Sam's feed header while he has no messages
    std("ig_ring_edge_color", "#cdc0a8")  # the hairline round that plain ring, so it shows on the cream
    std("ig_avatar_mask", "engine/phone/images/instagab_avatar_mask.png")  # the white circle used to round avatars
    std("ig_avatar_fallback_color", "#e8dcc3")  # the circle shown when a person has no avatar picture

    std("ig_wordmark", "InstaGab")  # the word in the middle of the feed's top strip
    std("ig_wordmark_size", 26)
    std("ig_feed_logo_w", 210)  # the InstaGab logo on the feed's top strip: its box (shrunk to fit, keeping its shape)
    std("ig_feed_logo_h", 44)
    std("ig_strip_icon", 26)  # the icons on the top strip
    std("ig_strip_title_size", 20)  # the title on the other pages ("Comments", "Messages")
    std("ig_strip_handle_size", 22)  # the user name on the left of Sam's profile strip
    std("ig_comments_title", "Post")  # the title at the top of the comments page
    std("ig_caption_bg_color", "#f3e6d4")  # the block behind the poster's caption
    std("ig_comment_font", font_inter_semibold)  # the words and names on the comments page (heavier than before)
    std("ig_comment_text_color", "#120d10")  # almost black, easier to read
    std("ig_messages_title", "Messages")

    # ----- the feed's header: Sam's avatar and "Sam's Feed" -----
    # <sam_nm> is Sam's first name as the player typed it. A white ring means no new
    # messages; the ring turns coloured while Sam has unread ones.
    std("ig_feed_title", "<sam_nm>'s Feed")
    std("ig_feed_title_size", 36)
    std("ig_feed_band_h", 76)  # how tall the header band is
    std("ig_feed_avatar", 54)  # Sam's avatar
    std("ig_feed_ring", 4)  # the ring round it
    std("ig_feed_title_shift", 10)  # moves the title left (bigger = further left)

    # ----- the bottom bar -----
    std("ig_bar_icon_size", 28)  # the icons
    std("ig_bar_avatar_size", 28)  # Sam's own avatar, on the right of the bar
    std("ig_bar_avatar_ring", 2)

    # ----- one post -----
    std("ig_post_ratio", 1.0)  # the picture box's height divided by its width: 1.0 = square, 1.25 = tall (4 by 5), 0.8 = wide
    std("ig_post_fit", "cover")  # "cover": the picture fills the box and the edges are cut off
                                           # "contain": the whole picture shows, with plain bars at the sides or top
    # A single post can have its own shape: add "ratio": 1.25 to that post.
    std("ig_post_header_h", 44)  # the row with the small avatar and the name
    std("ig_post_avatar", 30)  # the small avatar
    std("ig_post_avatar_ring", 2)
    std("ig_post_name_size", 16)
    std("ig_post_icons_h", 44)  # the row with the heart, comment, plane and ribbon
    std("ig_post_icon_size", 26)
    std("ig_post_icon_gap", 22)
    std("ig_post_row_pad", 2)  # a little space above and below each line of words
    std("ig_post_comment_h", 26)  # the "Add a comment..." row
    std("ig_post_text_size", 15)  # the likes line and the caption
    std("ig_post_small_size", 16)  # "View all comments", "Add a comment..."
    std("ig_post_time_size", 12)
    std("ig_post_pad", 14)  # space from the left edge to the text
    std("ig_tile_colors", ["#e9dcc0", "#e2d3b3", "#efe3cb"])  # placeholder pictures, until real ones exist

    std("ig_likes_word", "likes")
    std("ig_like_word", "like")  # used when there is exactly one

    # WHO LIKED A POST (tap the likes count under a post)
    std("ig_likes_title", "Likes")  # the title on its page
    std("ig_likes_empty_text", "No likes yet")
    std("ig_likes_others_text", "and %s others")  # when the number is bigger than the names known

    # ----- the Followers and Following lists (tap those numbers on a page) -----
    std("ig_follows_followers_title", "Followers")  # the title on the followers list
    std("ig_follows_following_title", "Following")  # the title on the following list
    std("ig_follows_empty_text", "Nobody yet")  # shown when the list is empty

    # ----- an empty DM chat (the Message button on someone this phone never messaged) -----
    std("ig_dm_history_empty_text", "You and %s haven't messaged yet.")  # %s is their user name
    std("ig_dm_history_empty_size", 17)  # text size
    std("ig_dm_history_empty_gap", 40)  # gap below the name band (bigger = lower)
    std("ig_follows_others_text", "and %s others")  # when the number is bigger than the people named
    std("ig_reply_extra_seconds", 2.0)  # extra seconds before each reply to a comment lands (on top of the chat typing and reading time)
    std("ig_like_dm_delay", 6.0)  # seconds before a DM set off by a like arrives (like_reaction)
    std("ig_comments_word", "View all %d comments")
    std("ig_comment_word", "View 1 comment")
    std("ig_add_comment_word", "Add a comment...")

    # ----- the comments page (it fills the phone, like a chat) -----
    std("ig_end_waits_for_click", True)  # True: after Sam's last comment and its replies, the page waits for a tap before the story goes on (like a chat does). False: the story goes on at once
    std("ig_sheet_bottom_gap", 4)  # space between the "Add a comment..." box and the bottom edge of the phone's screen
    std("ig_sheet_input_h", 66)  # the "Add a comment..." box at the bottom of the page
    std("ig_comments_caption_pad", 4)  # space above and below the poster's name and caption at the top
    std("ig_comments_caption_lines", 2)  # every post gets room for this many caption lines (longer ones end in "...")
    std("ig_comments_image_h", 230)  # how tall the picture area is (the whole picture is shown, centred)
    std("ig_comments_image_gap", 12)  # blank space between the picture and the gold line under it
    std("ig_comments_image_edge_w", 2)  # thickness of the gold edge round the picture (0 = none)
    std("ig_comments_image_pad", 8)  # blank space above and below the picture, inside its coloured box
    std("ig_comments_image_bg", "#ede2cc")  # the colour behind the picture (shows at the sides of a narrow picture)
    std("ig_comments_newest_color", "#f5e8c9")  # the band behind the newest comment
    std("ig_comments_newest_line_color", "#c9a24a")  # the two lines above and below it (gold)
    std("ig_comments_newest_line_w", 2)  # how thick those lines are
    std("ig_comments_latest_word", "Latest comment:")  # the small title inside the band, above the newest comment
    std("ig_comments_empty_word", "Comments:")  # the same small title, when a post has no comments yet
    std("ig_comments_latest_size", 13)  # its size
    std("ig_comments_latest_color", "#8a6a1e")  # its colour (deep gold-brown)
    std("ig_comment_avatar", 36)  # the avatar beside each comment
    std("ig_comment_text_size", 17)
    std("ig_comment_gap", 14)  # space between one comment and the next
    std("ig_comment_pill_width", 300)  # how wide the comment menu pills are (the chat pills are 300 too)
    std("ig_comment_pill_pad_y", 12)  # how fat they are (top and bottom space inside a pill)
    std("ig_comment_pill_gap", 8)  # space between one pill and the next

    # ----- when the mouse is over something you can press -----
    std("ig_hover_glow_color", "#c9a24a")  # the soft circle that appears behind an icon (gold)
    std("ig_hover_glow_alpha", 0.42)  # how strong that circle is: 0 = none, 1 = solid
    std("ig_hover_glow_pad", 10)  # how far the circle reaches beyond the icon
    std("ig_hover_dim_color", "#000000")  # a picture you can press is covered with this colour...
    std("ig_hover_dim", 0.20)  # ...this strongly (0 = no change, 1 = solid)

    # THE CAPTION PILL laid over the bottom of a feed picture (no caption, no pill)
    std("ig_post_pill_color", "#000000")  # the pill
    std("ig_post_pill_alpha", 0.55)  # how solid it is (0 = invisible, 1 = solid)
    std("ig_post_pill_text_color", "#ffffff")
    std("ig_post_pill_text_size", 15)
    std("ig_post_pill_lines", 2)  # longer captions are cut with "..."
    std("ig_post_pill_pad", 14)  # space from the pill's left and right edge to the words
    std("ig_post_pill_vpad", 11)  # space above and below the words
    std("ig_post_pill_margin", 10)  # space between the pill and the bottom of the picture
    std("ig_hover_text_color", "#c13584")  # words you can press change to this colour (and get underlined)

    # ----- a profile page -----
    std("ig_avatar_size", 92)  # the avatar's width and height
    std("ig_ring_width", 3)  # the coloured ring round the avatar
    std("ig_pad", 16)  # space from the left edge of the page to the avatar and the bio
    std("ig_name_size", 32)  # the person's name (to the right of the avatar)
    std("ig_name_shift", 14)  # moves the name and numbers left (bigger = further left)
    std("ig_number_size", 16)  # the numbers: posts, followers, following
    std("ig_label_size", 12)  # the words under the numbers
    std("ig_number_gap", 14)  # space between the three number groups
    std("ig_bio_size", 15)
    std("ig_posts_label", "posts")
    std("ig_followers_label", "followers")
    std("ig_following_label", "following")

    # The two buttons under the bio. On someone else's page the first one really works: it says
    # "Follow" until Sam follows them, then "Following" (tap it again to unfollow). The second
    # one is only drawn for now.
    std("ig_button_color", "#f0e6d2")
    std("ig_button_text_size", 15)
    std("ig_button_h", 34)
    std("ig_own_button_1", "Edit profile")
    std("ig_own_button_2", "Share profile")
    std("ig_other_button_1", "Following")
    std("ig_other_button_2", "Message")
    std("ig_other_button_follow", "Follow")  # the first button before Sam follows them ("Following" is ig_other_button_1)
    std("ig_follow_button_color", "#e8cf8a")  # the Follow button, before Sam follows (soft gold, so it invites a tap)
    std("ig_follow_hover_color", "#c9a24a")  # the Follow / Following button with the mouse over it

    # The little online / offline circle on the bottom right of the avatar.
    # Everyone has one. It is red (offline) until the story says someone is online.
    std("ig_dot_show", True)  # False: no online / offline circles anywhere
    std("ig_dot_default_online", False)  # what a person shows as until the story sets them: False = red (offline), True = green (online)
    std("ig_dot_size", 22)  # the circle's width and height
    std("ig_dot_ring", 3)  # the ring round it, which separates it from the picture
    std("ig_dot_ring_color", "#fbf3e4")  # the colour of that ring (the same cream as the background)
    std("ig_dot_online_color", "#25D366")  # green: online
    std("ig_dot_offline_color", "#FF3B30")  # red: offline
    std("ig_dot_nudge", (0, 0))  # moves the circle: (right, down). Use (-3, -3) to move it up and left, for example

    # The pictures on a profile.
    std("ig_grid_columns", 3)  # how many pictures across
    std("ig_grid_gap", 3)  # space between the pictures, sideways and up and down
    std("ig_grid_indent", 0)  # moves the pictures in from both sides. 0 = touching the edges
    std("ig_grid_min_tiles", 9)  # the game fills a page with blank tiles up to this many, so a page with few posts is never empty (the "posts" number still counts only the real ones)
    std("ig_tile_edge_color", "#c9a24a")  # the outline round each placeholder picture
    std("ig_tile_edge_width", 2)  # how thick the outline is (0 = no outline)

    # ----- the messages page -----
    std("ig_dm_avatar", 52)  # the avatar on each message row
    std("ig_dm_name_size", 17)
    std("ig_dm_text_size", 15)
    std("ig_dm_row_h", 72)  # how tall each message row is
    std("ig_dm_preview_chars", 30)  # the most letters of a message shown on a row (Messages, the bell); longer ones end with ... (an emoji counts as 2)
    std("ig_dm_pill_side", 8)  # each row sits on a gold-edged pill: space from the page edge to the pill (Messages, Likes, Followers)
    std("ig_dm_pill_gap", 8)  # the gap between one row's pill and the next
    std("ig_dm_empty_text", "No messages yet")


    ##############################################################################
    # DIRECT MESSAGES (DMs) AND THE INSTAGAB BANNER
    # A DM is the same chat as a WhatsHup chat, drawn in InstaGab's colours:
    # in the story it is  $ play_chat([...], app="instagab")  and it is brought in
    # with  $ ig_notify("dm", "bethany", chat="bethany_dm_night1", text="Are you up?")
    # Pictures are in game/engine/phone/images/.
    ##############################################################################

    # ----- the InstaGab logo pictures -----
    std("ig_logo_icon_image", "engine/phone/images/ig_logo_icon.png")  # the small icon on the banner
    std("ig_logo_text_image", "engine/phone/images/ig_logo_text.png")  # the white lettering, coloured below

    # ----- the top of a DM -----
    std("ig_dm_logo_w", 150)  # the logo lettering's box (it is shrunk to fit inside, keeping its shape)
    std("ig_dm_logo_h", 40)
    std("ig_dm_logo_color", ig_text_color)  # the lettering is white; the game colours it (dark ink)
    std("ig_dm_band_h", 64)  # the slim band with the avatar and the user name
    std("ig_dm_avatar_size", 40)
    std("ig_dm_avatar_ring", 2)
    std("ig_dm_head_name_size", 18)
    std("ig_dm_status_size", 13)
    std("ig_dm_chat_top", 244)  # where the chat window starts (the strip and the band end at 234)
    std("ig_dm_live_height", 586)  # how tall it is (it ends where a WhatsHup chat ends, at 830)

    # ----- the bubbles -----
    # Made from the banner's own pictures (new_banner_fill and new_banner_edge): a
    # see-through fill with a thin edge. The player's bubbles and everyone else's
    # have their own colours, chosen to sit against the cream and gold background:
    # soft periwinkle blue (across the colour wheel from the gold) for everyone else,
    # and soft rose (the InstaGab ring's pink) for the player.
    std("ig_dm_bubble_corner", 20)  # how round the corners are
    std("ig_dm_sent_color", "#dcd9d6")  # the player's bubbles (soft grey)
    std("ig_dm_recv_color", "#f2c6dd")  # everyone else's (soft rose)
    std("ig_dm_sent_edge_color", "#8f8a86")  # the player's thin edge (deeper grey)
    std("ig_dm_recv_edge_color", "#c13584")  # everyone else's thin edge (the ring pink)
    std("ig_dm_fill_alpha", 0.85)  # how solid the fill is: 1 = solid, lower = more see-through
    std("ig_dm_edge_alpha", 0.85)  # how strong the edge is: 0 = no edge
    std("ig_dm_text_color", "#221a1f")  # the words in a bubble
    std("ig_dm_time_color", "#6b5d4a")  # the time under a bubble

    # ----- the typing bar -----
    # The same pictures as WhatsHup's typing bar, coloured. None = leave a picture as it is.
    std("ig_dm_bar_color", "#c9a24a")  # the bar (gold)
    std("ig_dm_icon_color", "#221a1f")  # the emoji, attach, camera and mic icons

    # ----- the reply buttons inside a DM -----
    std("ig_dm_reply_text_color", "#221a1f")
    std("ig_dm_reply_body_color", "#fdf7f0")
    std("ig_dm_reply_body_alpha", 0.95)
    std("ig_dm_reply_border_color", "#c9a24a")
    std("ig_dm_reply_border_alpha", 1.0)
    std("ig_dm_reply_hover_text_color", "#221a1f")
    std("ig_dm_reply_hover_body_color", "#f1dfae")
    std("ig_dm_reply_hover_body_alpha", 1.0)
    std("ig_dm_reply_hover_border_color", "#c13584")
    std("ig_dm_reply_hover_border_alpha", 1.0)

    # ----- the banner (on the lock screen or the home screen) -----
    std("ig_notice_h", 92)  # how tall it is
    std("ig_notice_alpha", 0.97)  # how solid the cream is
    std("ig_notice_border_color", "#c9a24a")  # its border (gold)
    std("ig_notice_border_alpha", 1.0)
    std("ig_notice_label", "InstaGab \u00b7 now")  # the small line at the top
    std("ig_notice_avatar", 44)
    std("ig_notice_chars", 34)  # the most letters of the message shown (longer ones end with ...)
    std("sound_ig_notification", sound_notification)  # its sound: change to a file of your own, like "engine/phone/sounds/ig_ping.mp3"

    # ----- a friend request -----
    std("ig_request_text", "wants to follow you")  # the banner's second line
    std("ig_request_accept_text", "Accept")  # the two buttons on the person's page
    std("ig_request_decline_text", "Decline")
    std("ig_request_accept_color", "#e8cf8a")  # the Accept button (soft gold)
    std("ig_request_hover_color", "#c9a24a")  # either button with the mouse over it

    # ----- the friend request card -----
    # The card that sits over the person's page when a friend request arrives, and the
    # Exit button while Sam looks at that page (View profile).
    std("ig_request_title", "Friend Request")  # the title on the card
    std("ig_request_view_text", "View profile")  # the button under Accept and Decline
    std("ig_request_exit_text", "Exit")  # the button that brings the card back
    std("ig_request_logo_size", 36)  # the InstaGab logo at the top of the card
    std("ig_request_card_y", 430)  # the middle of the card, from the top of the game screen (bigger = lower)
    std("ig_request_card_h", 224)  # how tall the card is
    std("ig_pill_w", 140)  # the width of the round-ended buttons in InstaGab: Follow, Message, Exit and the friend request card (all the same size)
    std("ig_pill_h", 44)  # and their height
    std("ig_pill_gap", 16)  # the space between the buttons, across and down
    std("ig_request_dim_percent", 65)  # how dark the phone goes behind the card: 0 = not at all, 100 = solid (the thought card and the clock race use phone_dim_percent)
    std("ig_request_exit_y", 785)  # the top of the Exit button, from the top of the game screen

    # ----- the bottom bar buttons -----
    # Each icon is a white picture on a round disc. With the mouse over it the colours swap.
    std("ig_bar_circle_size", 42)  # the disc's width and height
    std("ig_bar_icon_in_circle", 22)  # the icon on it
    std("ig_bar_circle_color", "#d8bb78")  # the disc (gold, like the circles behind the heart)
    std("ig_bar_icon_color", "#ffffff")  # the icon (white)
    std("ig_bar_hover_circle_color", "#d8bb78")  # the disc with the mouse over it
    std("ig_bar_hover_icon_color", "#c13584")  # the icon with the mouse over it
    std("ig_bar_hover_edge_color", "#a9812c")  # a thin edge round the disc with the mouse over it
    std("ig_bar_hover_edge_width", 2)  # how thick that edge is
    std("ig_bar_hover_zoom", 1.12)  # how much the disc grows with the mouse over it (1.0 = not at all)
    std("ig_bar_pending_color", "#f2c230")  # the bell's disc while something is pending (yellow), with or without the mouse over it
    std("ig_bar_pending_icon_color", "#221a1f")  # the bell on it

    # ----- the pending list (the bell) -----
    std("ig_pending_title", "Notifications")  # the title on its page
    std("ig_pending_empty_text", "Nothing waiting")  # shown when the list is empty
    std("ig_pending_line_show", True)  # a gold line between the notifications (False = none)
    std("ig_pending_line_color", "#c9a24a")  # its colour (the same gold as the comments' lines)
    std("ig_pending_line_w", 2)  # how thick it is

    # ----- the pop-up banners: a like, a comment and the rest -----
    # They go by themselves after ig_activity_seconds. Nothing to tap. In the story:
    #   $ ig_notify("like", "bethany", image="sam_1")
    # Each one adds 1 to the red circle on the InstaGab icon (home screen, with any DMs
    # waiting) and to the heart in InstaGab's bottom bar.
    std("ig_activity_seconds", 2.0)  # how long a pop-up banner stays
    std("ig_dm_banner_seconds", 3.0)  # how long a DM banner stays, then it goes by itself (the DM stays unread in the list)
    std("ig_activity_texts", {                      # the words under the name (text="..." in the story replaces them)
        "like":     "liked your picture",
        "accepted": "accepted your follow request",
        "comment":  "commented on your post",
        "post":     "posted a new picture",
        "mention":  "mentioned you in a comment",
    })
    std("ig_notice_icons", {                        # the small icon at the top right of each kind (from engine/phone/images/ig_<name>.png)
        "like":     "heart_filled",
        "accepted": "plus",
        "comment":  "comment",
        "post":     "grid",
        "mention":  "comment",
    })
    std("insta_dm_text", "Sent you a message")  # the words under a DM in the messages list (insta_dm, insta_reply_dm, insta_when_liked), if the writer gives none
    std("insta_followed_text", "started following you")  # the notice when someone follows the player (insta_follow)
    std("insta_tag_text", "tagged you in a post")  # the notice when someone tags the player (insta_tag)
    std("insta_dm_coming_text", "A message is on its way...")  # the hint box, just before a private message arrives
    std("insta_leave_text", "Go back to the home screen.")  # the hint box, when the story goes on outside InstaGab
    std("insta_just_now", "just now")  # the time on a post the story adds (insta_post)
    std("insta_today_text", "today")  # the age of a post that was there before the story (days= on insta_post)
    std("insta_yesterday_text", "yesterday")
    std("insta_days_text", "%s days ago")
    std("insta_week_text", "1 week ago")
    std("insta_weeks_text", "%s weeks ago")
    std("insta_month_text", "1 month ago")
    std("insta_months_text", "%s months ago")
    std("insta_year_text", "1 year ago")
    std("insta_years_text", "%s years ago")
    std("insta_upload_seconds", 2.0)  # the pause before the player's own post appears (insta_my_post)
    std("ig_notice_thumb", 52)  # the small picture on the right (like, comment...)
