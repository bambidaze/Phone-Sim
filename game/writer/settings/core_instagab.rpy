##############################################################################
# core_instagab.rpy - INSTAGAB, THE PICTURE-SHARING APP
#
# Every look-and-feel setting for InstaGab: the background, where things sit,
# fonts, colours and sizes, and the wording on its pages.
#
# The PEOPLE on InstaGab (their bios, followers and the pictures they had
# posted before the game starts) are not here. They are in
#     game/writer/instagab/   (one file per person: ig_emma.rpy, ig_tammy.rpy...)
# The story lines, like $ ig_add_post(...), are listed in the header of day_one.rpy.
# Nothing in this file needs changing to write story.
#
# The background is two white pictures that the game colours:
#   instagab_bg_shape.png   the shape of the phone's screen (the background colour)
#   instagab_pattern.png    the little drawings (the pattern colour)
# The icons (ig_home.png, ig_heart.png ...) are white pictures that the game
# colours too. All of them are in game/images/phone/.
#
# Positions on InstaGab pages are measured from the top of the game screen.
# The pages are as wide as the chats (ig_page_w), and sit in the same place
# (chat_xoffset, in core_chats.rpy).
##############################################################################

# ----- the background -----
define ig_bg_shape      = "images/phone/instagab_bg_shape.png"
define ig_pattern       = "images/phone/instagab_pattern.png"
define ig_bg_color      = "#fbf3e4"    # the background (cream)
define ig_pattern_color = "#c9a24a"    # the little drawings (gold)
define ig_pattern_alpha = 0.18         # how strong the drawings are: 0 = gone, 1 = full colour

# The flat bands (the top strip, the posts, the bottom bar) sit on this colour.
define ig_panel_color   = "#fdf7f0"    # the colour of the bands
define ig_panel_alpha   = 0.93         # 1 = solid, lower lets the drawings show through a little
define ig_line_color    = "#e2d4bc"    # the thin lines between the bands

# ----- where things sit (pixels from the top of the game screen) -----
define ig_page_w         = 400         # the width of the page (the same window as the chats)
define ig_top            = 118         # the top edge of the top strip (bigger = lower, away from the status pills)
define ig_strip_h        = 52          # how tall the top strip is
define ig_bar_top        = 846         # the top edge of the bottom bar
define ig_bar_height     = 60          # how tall the bottom bar is

# ----- fonts, colours and sizes -----
define ig_font           = font_inter_medium      # the small words and the captions
define ig_font_bold      = font_inter_bold        # names and numbers
define ig_font_semi      = font_inter_semibold    # the buttons and the page titles

define ig_text_color     = "#221a1f"   # names, numbers and captions
define ig_muted_color    = "#7d7278"   # "View all comments", "Add a comment...", the time
define ig_label_color    = "#6b5d4a"   # the small words under the numbers on a profile
define ig_icon_color     = "#221a1f"   # the icons
define ig_icon_hover_color = "#c13584" # an icon when the mouse is over it
define ig_like_color     = "#ff3b30"   # the heart once something is liked

define ig_ring_color     = "#c13584"   # the coloured ring round an avatar
define ig_ring_none_color = "#ffffff"  # the plain ring on Sam's feed header while he has no messages
define ig_ring_edge_color = "#cdc0a8"  # the hairline round that plain ring, so it shows on the cream
define ig_avatar_mask    = "images/phone/instagab_avatar_mask.png"   # the white circle used to round avatars
define ig_avatar_fallback_color = "#e8dcc3"   # the circle shown when a person has no avatar picture

define ig_wordmark       = "InstaGab"  # the word in the middle of the feed's top strip
define ig_wordmark_size  = 26
define ig_strip_icon     = 26          # the icons on the top strip
define ig_strip_title_size = 20        # the title on the other pages ("Comments", "Messages")
define ig_strip_handle_size = 22       # the user name on the left of Sam's profile strip
define ig_comments_title = "Post Caption"              # the title at the top of the comments page
define ig_caption_bg_color = "#f3e6d4"                 # the block behind the poster's caption
define ig_comment_font = font_inter_semibold           # the words and names on the comments page (heavier than before)
define ig_comment_text_color = "#120d10"               # almost black, easier to read
define ig_messages_title = "Messages"

# ----- the feed's header: Sam's avatar and "Sam's Feed" -----
# <sam_nm> is Sam's first name as the player typed it. A white ring means no new
# messages; the ring turns coloured while Sam has unread ones.
define ig_feed_title       = "<sam_nm>'s Feed"
define ig_feed_title_size  = 36
define ig_feed_band_h      = 76        # how tall the header band is
define ig_feed_avatar      = 54        # Sam's avatar
define ig_feed_ring        = 4         # the ring round it
define ig_feed_title_shift = 10        # moves the title left (bigger = further left)

# ----- the bottom bar -----
define ig_bar_icon_size   = 28         # the icons
define ig_bar_avatar_size = 28         # Sam's own avatar, on the right of the bar
define ig_bar_avatar_ring = 2

# ----- one post -----
define ig_post_ratio     = 1.0         # the picture box's height divided by its width: 1.0 = square, 1.25 = tall (4 by 5), 0.8 = wide
define ig_post_fit       = "cover"     # "cover": the picture fills the box and the edges are cut off
                                       # "contain": the whole picture shows, with plain bars at the sides or top
# A single post can have its own shape: add "ratio": 1.25 to that post.
define ig_post_header_h   = 44         # the row with the small avatar and the name
define ig_post_avatar     = 30         # the small avatar
define ig_post_avatar_ring = 2
define ig_post_name_size  = 16
define ig_post_icons_h    = 36         # the row with the heart, comment, plane and ribbon
define ig_post_icon_size  = 26
define ig_post_icon_gap   = 16
define ig_post_row_pad    = 2          # a little space above and below each line of words
define ig_post_comment_h  = 26         # the "Add a comment..." row
define ig_post_text_size  = 15         # the likes line and the caption
define ig_post_small_size = 16         # "View all comments", "Add a comment..."
define ig_post_time_size  = 12
define ig_post_pad        = 14         # space from the left edge to the text
define ig_tile_colors     = ["#e9dcc0", "#e2d3b3", "#efe3cb"]   # placeholder pictures, until real ones exist

define ig_likes_word      = "likes"
define ig_like_word       = "like"     # used when there is exactly one

# WHO LIKED A POST (tap the likes count under a post)
define ig_likes_title       = "Likes"             # the title on its page
define ig_likes_empty_text  = "No likes yet"
define ig_likes_others_text = "and %s others"    # when the number is bigger than the names known

# ----- the Followers and Following lists (tap those numbers on a page) -----
define ig_follows_followers_title = "Followers"   # the title on the followers list
define ig_follows_following_title = "Following"   # the title on the following list
define ig_follows_empty_text      = "Nobody yet"  # shown when the list is empty
define ig_follows_others_text     = "and %s others"   # when the number is bigger than the people named
define ig_like_dm_delay     = 6.0                 # seconds before a DM set off by a like arrives (like_reaction)
define ig_comments_word   = "View all %d comments"
define ig_comment_word    = "View 1 comment"
define ig_add_comment_word = "Add a comment..."

# ----- the comments page (it fills the phone, like a chat) -----
define ig_end_waits_for_click = True   # True: after Sam's last comment and its replies, the page waits for a tap before the story goes on (like a chat does). False: the story goes on at once
define ig_sheet_bottom_gap = 4         # space between the "Add a comment..." box and the bottom edge of the phone's screen
define ig_sheet_input_h    = 56        # the "Add a comment..." box at the bottom of the page
define ig_comments_caption_pad = 12    # space above and below the poster's name and caption at the top
define ig_comments_image_h = 230       # how tall the picture area is (the whole picture is shown, centred)
define ig_comments_image_gap = 12      # blank space between the picture and the gold line under it
define ig_comments_image_bg = "#ede2cc" # the colour behind the picture (shows at the sides of a narrow picture)
define ig_comments_newest_color = "#f5e8c9"       # the band behind the newest comment
define ig_comments_newest_line_color = "#c9a24a"  # the two lines above and below it (gold)
define ig_comments_newest_line_w = 2              # how thick those lines are
define ig_comments_latest_word  = "Latest comment:"  # the small title inside the band, above the newest comment
define ig_comments_empty_word   = "Comments:"        # the same small title, when a post has no comments yet
define ig_comments_latest_size  = 13                 # its size
define ig_comments_latest_color = "#8a6a1e"          # its colour (deep gold-brown)
define ig_comment_avatar   = 36        # the avatar beside each comment
define ig_comment_text_size = 17
define ig_comment_gap      = 14        # space between one comment and the next
define ig_comment_pill_width = 300     # how wide the comment menu pills are (the chat pills are 300 too)
define ig_comment_pill_pad_y = 12      # how fat they are (top and bottom space inside a pill)
define ig_comment_pill_gap   = 8       # space between one pill and the next

# ----- when the mouse is over something you can press -----
define ig_hover_glow_color = "#c9a24a" # the soft circle that appears behind an icon (gold)
define ig_hover_glow_alpha = 0.30      # how strong that circle is: 0 = none, 1 = solid
define ig_hover_glow_pad   = 10        # how far the circle reaches beyond the icon
define ig_hover_dim_color  = "#000000" # a picture you can press is covered with this colour...
define ig_hover_dim        = 0.20      # ...this strongly (0 = no change, 1 = solid)
define ig_hover_text_color = "#c13584" # words you can press change to this colour (and get underlined)

# ----- a profile page -----
define ig_avatar_size  = 92            # the avatar's width and height
define ig_ring_width   = 3             # the coloured ring round the avatar
define ig_pad          = 16            # space from the left edge of the page to the avatar and the bio
define ig_name_size    = 32            # the person's name (to the right of the avatar)
define ig_name_shift   = 14            # moves the name and numbers left (bigger = further left)
define ig_number_size  = 16            # the numbers: posts, followers, following
define ig_label_size   = 12            # the words under the numbers
define ig_number_gap   = 14            # space between the three number groups
define ig_bio_size     = 15
define ig_posts_label     = "posts"
define ig_followers_label = "followers"
define ig_following_label = "following"

# The two buttons under the bio. On someone else's page the first one really works: it says
# "Follow" until Sam follows them, then "Following" (tap it again to unfollow). The second
# one is only drawn for now.
define ig_button_color      = "#f0e6d2"
define ig_button_text_size  = 15
define ig_button_h          = 34
define ig_own_button_1      = "Edit profile"
define ig_own_button_2      = "Share profile"
define ig_other_button_1    = "Following"
define ig_other_button_2    = "Message"
define ig_other_button_follow = "Follow"       # the first button before Sam follows them ("Following" is ig_other_button_1)
define ig_follow_button_color = "#e8cf8a"      # the Follow button, before Sam follows (soft gold, so it invites a tap)
define ig_follow_hover_color  = "#c9a24a"      # the Follow / Following button with the mouse over it

# The little online / offline circle on the bottom right of the avatar.
# Everyone has one. It is red (offline) until the story says someone is online.
define ig_dot_show          = True       # False: no online / offline circles anywhere
define ig_dot_default_online = False     # what a person shows as until the story sets them: False = red (offline), True = green (online)
define ig_dot_size          = 22         # the circle's width and height
define ig_dot_ring          = 3          # the ring round it, which separates it from the picture
define ig_dot_ring_color    = "#fbf3e4"  # the colour of that ring (the same cream as the background)
define ig_dot_online_color  = "#25D366"  # green: online
define ig_dot_offline_color = "#FF3B30"  # red: offline
define ig_dot_nudge         = (0, 0)     # moves the circle: (right, down). Use (-3, -3) to move it up and left, for example

# The pictures on a profile.
define ig_grid_columns   = 3           # how many pictures across
define ig_grid_gap       = 3           # space between the pictures, sideways and up and down
define ig_grid_indent    = 0           # moves the pictures in from both sides. 0 = touching the edges
define ig_grid_min_tiles = 9           # the game fills a page with blank tiles up to this many, so a page with few posts is never empty (the "posts" number still counts only the real ones)
define ig_tile_edge_color = "#c9a24a"  # the outline round each placeholder picture
define ig_tile_edge_width = 2          # how thick the outline is (0 = no outline)

# ----- the messages page -----
define ig_dm_avatar          = 52      # the avatar on each message row
define ig_dm_name_size       = 17
define ig_dm_text_size       = 15
define ig_dm_row_h           = 72      # how tall each message row is
define ig_dm_empty_text      = "No messages yet"


##############################################################################
# DIRECT MESSAGES (DMs) AND THE INSTAGAB BANNER
# A DM is the same chat as a WhatsHup chat, drawn in InstaGab's colours:
# in the story it is  $ play_chat([...], app="instagab")  and it is brought in
# with  $ ig_notify("dm", "bethany", chat="bethany_dm_night1", text="Are you up?")
# Pictures are in game/images/phone/.
##############################################################################

# ----- the InstaGab logo pictures -----
define ig_logo_icon_image = "images/phone/ig_logo_icon.png"    # the small icon on the banner
define ig_logo_text_image = "images/phone/ig_logo_text.png"    # the white lettering, coloured below

# ----- the top of a DM -----
define ig_dm_logo_w          = 150       # the logo lettering's box (it is shrunk to fit inside, keeping its shape)
define ig_dm_logo_h          = 40
define ig_dm_logo_color      = ig_text_color    # the lettering is white; the game colours it (dark ink)
define ig_dm_band_h          = 64        # the slim band with the avatar and the user name
define ig_dm_avatar_size     = 40
define ig_dm_avatar_ring     = 2
define ig_dm_head_name_size  = 18
define ig_dm_status_size     = 13
define ig_dm_chat_top        = 244       # where the chat window starts (the strip and the band end at 234)
define ig_dm_live_height     = 586       # how tall it is (it ends where a WhatsHup chat ends, at 830)

# ----- the bubbles -----
# Made from the banner's own pictures (new_banner_fill and new_banner_edge): a
# see-through fill with a thin edge. The player's bubbles and everyone else's
# have their own colours, chosen to sit against the cream and gold background:
# soft periwinkle blue (across the colour wheel from the gold) for everyone else,
# and soft rose (the InstaGab ring's pink) for the player.
define ig_dm_bubble_corner = 20          # how round the corners are
define ig_dm_sent_color    = "#dcd9d6"   # the player's bubbles (soft grey)
define ig_dm_recv_color    = "#f2c6dd"   # everyone else's (soft rose)
define ig_dm_sent_edge_color = "#8f8a86" # the player's thin edge (deeper grey)
define ig_dm_recv_edge_color = "#c13584" # everyone else's thin edge (the ring pink)
define ig_dm_fill_alpha    = 0.85        # how solid the fill is: 1 = solid, lower = more see-through
define ig_dm_edge_alpha    = 0.85        # how strong the edge is: 0 = no edge
define ig_dm_text_color  = "#221a1f"     # the words in a bubble
define ig_dm_time_color  = "#6b5d4a"     # the time under a bubble

# ----- the typing bar -----
# The same pictures as WhatsHup's typing bar, coloured. None = leave a picture as it is.
define ig_dm_bar_color   = "#c9a24a"     # the bar (gold)
define ig_dm_icon_color  = "#221a1f"     # the emoji, attach, camera and mic icons

# ----- the reply buttons inside a DM -----
define ig_dm_reply_text_color         = "#221a1f"
define ig_dm_reply_body_color         = "#fdf7f0"
define ig_dm_reply_body_alpha         = 0.95
define ig_dm_reply_border_color       = "#c9a24a"
define ig_dm_reply_border_alpha       = 1.0
define ig_dm_reply_hover_text_color   = "#221a1f"
define ig_dm_reply_hover_body_color   = "#f1dfae"
define ig_dm_reply_hover_body_alpha   = 1.0
define ig_dm_reply_hover_border_color = "#c13584"
define ig_dm_reply_hover_border_alpha = 1.0

# ----- the banner (on the lock screen or the home screen) -----
define ig_notice_h            = 92       # how tall it is
define ig_notice_alpha        = 0.97     # how solid the cream is
define ig_notice_border_color = "#c9a24a"    # its border (gold)
define ig_notice_border_alpha = 1.0
define ig_notice_label        = "InstaGab \u00b7 now"   # the small line at the top
define ig_notice_avatar       = 44
define ig_notice_chars        = 34       # the most letters of the message shown (longer ones end with ...)
define sound_ig_notification  = sound_notification   # its sound: change to a file of your own, like "audio/ig_ping.mp3"

# ----- a friend request -----
define ig_request_text         = "wants to follow you"   # the banner's second line
define ig_request_accept_text  = "Accept"                # the two buttons on the person's page
define ig_request_decline_text = "Decline"
define ig_request_accept_color = "#e8cf8a"               # the Accept button (soft gold)
define ig_request_hover_color  = "#c9a24a"               # either button with the mouse over it

# ----- the friend request card -----
# The card that sits over the person's page when a friend request arrives, and the
# Exit button while Sam looks at that page (View profile).
define ig_request_title        = "Friend Request"        # the title on the card
define ig_request_view_text    = "View profile"          # the button under Accept and Decline
define ig_request_exit_text    = "Exit"                  # the button that brings the card back
define ig_request_logo_size    = 36                      # the InstaGab logo at the top of the card
define ig_request_card_y       = 580                     # the middle of the card, from the top of the game screen (bigger = lower)
define ig_request_card_h       = 200                     # how tall the card is
define ig_request_exit_y       = 785                     # the top of the Exit button, from the top of the game screen
define ig_request_exit_w       = 160                     # the Exit button's width
define ig_request_exit_h       = 40                      # and height

# ----- the bottom bar buttons -----
# Each icon is a white picture on a round disc. With the mouse over it the colours swap.
define ig_bar_circle_size        = 42          # the disc's width and height
define ig_bar_icon_in_circle     = 22          # the icon on it
define ig_bar_circle_color       = "#221a1f"   # the disc (black)
define ig_bar_icon_color         = "#ffffff"   # the icon (white)
define ig_bar_hover_circle_color = "#ffffff"   # the disc with the mouse over it
define ig_bar_hover_icon_color   = "#221a1f"   # the icon with the mouse over it
define ig_bar_hover_edge_color   = "#221a1f"   # a thin edge round the white disc, so it shows on the cream
define ig_bar_hover_edge_width   = 2           # how thick that edge is
define ig_bar_hover_zoom         = 1.12        # how much the disc grows with the mouse over it (1.0 = not at all)
define ig_bar_pending_color      = "#f2c230"   # the bell's disc while something is pending (yellow), with or without the mouse over it
define ig_bar_pending_icon_color = "#221a1f"   # the bell on it

# ----- the pending list (the bell) -----
define ig_pending_title      = "Notifications"   # the title on its page
define ig_pending_empty_text = "Nothing waiting" # shown when the list is empty
define ig_pending_line_show  = True              # a gold line between the notifications (False = none)
define ig_pending_line_color = "#c9a24a"         # its colour (the same gold as the comments' lines)
define ig_pending_line_w     = 2                 # how thick it is

# ----- the pop-up banners: a like, a comment and the rest -----
# They go by themselves after ig_activity_seconds. Nothing to tap. In the story:
#   $ ig_notify("like", "bethany", image="sam_1")
# Each one adds 1 to the red circle on the InstaGab icon (home screen, with any DMs
# waiting) and to the heart in InstaGab's bottom bar.
define ig_activity_seconds = 2.0                  # how long a pop-up banner stays (a DM banner stays notify_time)
define ig_activity_texts = {                      # the words under the name (text="..." in the story replaces them)
    "like":     "liked your picture",
    "accepted": "accepted your follow request",
    "comment":  "commented on your post",
    "post":     "posted a new picture",
    "mention":  "mentioned you in a comment",
}
define ig_notice_icons = {                        # the small icon at the top right of each kind (from images/phone/ig_<name>.png)
    "like":     "heart_filled",
    "accepted": "plus",
    "comment":  "comment",
    "post":     "grid",
    "mention":  "comment",
}
define ig_notice_thumb = 52                       # the small picture on the right (like, comment...)
