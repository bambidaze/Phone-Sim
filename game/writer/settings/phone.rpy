##############################################################################
# phone.rpy - THE PHONE: THE SETTINGS A WRITER CHANGES
#
# The words on screen, the sounds, the wallpapers and the timings. Change any
# value here and the game uses yours. Delete a line and the engine's standard
# value comes back, so nothing breaks.
#
# Write each value plainly (a number, words in quotes, a file path). A line here
# can use another line from THIS file, but not a setting that only the engine has.
#
# Everything else (sizes, colours, positions, fonts) has a standard value in
# engine/phone/settings/. To change one of those, see writer/settings/advanced.rpy.
##############################################################################

# These lines are read before the engine's, so the engine knows what you changed.
init offset = -20


# ----- CALLS -----
define call_list_title      = "Calls"                   # the title bar of the list
define call_row_words       = "Mobile"                  # the small words under a name in the list (a number shows instead when there is one)
define call_save_label       = "Save contact"           # the button that saves an unknown caller
define call_saved_label      = "Saved"                  # what it says once saved
define call_ring_seconds     = 10     # how long a call rings with nobody picking up, in seconds
define call_answer_seconds   = 5      # how long a call rings before a scripted answer picks up (queue_call can set its own)
define call_message_seconds  = 2      # how long "MISSED CALL" or "CALL DECLINED" stays before the phone goes back to the home screen
define call_ring_out_sound   = "engine/phone/sounds/callingout.mp3"  # loops while Sam's call rings
define call_ring_in_sound    = "engine/phone/sounds/callingin.mp3"   # loops while a call comes in to Sam
define call_no_answer_sound  = "engine/phone/sounds/noanswer.mp3"    # plays once when nobody picks up

# ----- CHATS -----
# The look of a chat (a phone file in writer/cast/<id>/ can still give its own).
define chat_background_alpha  = 1.0     # how strong the chat background picture is: 1 = full, 0.5 = half, 0 = invisible
define bubble_corner          = 32      # how round the bubbles' corners are
define bubble_edge_strength   = 0.30    # the bubbles' outline: 0 = invisible, 1 = full colour
define composer_emoji_image   = "engine/phone/images/icon_emoji.png"    # the typing bar's four icons
define composer_attach_image  = "engine/phone/images/icon_attach.png"
define composer_camera_image  = "engine/phone/images/icon_camera.png"
define composer_mic_image     = "engine/phone/images/icon_mic.png"

define thought_seconds       = 8            # how long the card stays before it fades away by itself; a click on it clears it sooner (0 = it waits for a click)
define end_card_text = "End of content. See you next episode!"    # the words on the card
define reply_send_pause = 0.7        # typing dots shown after a tap, before the player's bubble arrives
define reply_picture_text = "Send a picture"
define reply_video_text   = "Send a video"
define chat_typing_per_char = 0.055
define chat_typing_min      = 1.5
define chat_typing_max      = 5.0
define chat_read_min        = 1.0    # the shortest time a message stays before the next one
define chat_read_max        = 3.0    # the longest
define waiting_message_pause = 0.5
define deleted_mine_text   = "You deleted this message"
define deleted_theirs_text = "This message was deleted"
define chat_clock_speed = 12
define typing_default_pause = 0.8    # typing dots for a dots-only line, {"kind": "typing"}, that sets no pause
define skip_delay           = 2.0    # wait before an add_mins(...) line ("5 minutes later")
define skip_pause           = 2.0    # wait after it
define system_line_pause    = 2.5    # how long a notice(...) line stays before the chat carries on
define chat_end_waits_for_click = True
define chat_end_delay           = 1.0    # wait after the last message
define chat_offline_delay       = 1.5    # wait after the contact goes "offline"
define end_of_chat_text     = "End of chat"       # the grey line at the end of every chat (the date is added after it)
define video_label_text     = "[Video]"           # shown in a chat when a video has no thumbnail
define thinking_text        = "Thoughts..."       # the thought card's label, with no name
define thinking_named_text  = "%s's thoughts..."  # the label with a name (%s is the name)
define later_minute_text  = "1 minute later"
define later_minutes_text = "%d minutes later"
define later_hour_text    = "1 hour later"
define later_hours_text   = "%d hours later"
define later_day_text     = "1 day later"
define later_days_text    = "%d days later"
define later_week_text    = "1 week later"
define later_weeks_text   = "%d weeks later"
define read_tick_delay        = 1.0         # seen(): the wait before the ticks turn blue
define read_tick_pause        = 1.5         # seen(): the wait after, before the next line
define read_tick_online_delay  = 1.5
define messages_title       = "Chats"   # the title on its title bar

# ----- SOUNDS -----
define sound_notification = "engine/phone/sounds/incomingmessage.mp3"       # a new message banner appears
define sound_typing       = "engine/phone/sounds/typingnotification.mp3"    # each message arriving in a chat
define sound_unlock       = "engine/phone/sounds/lock.mp3"                  # the phone is unlocked with the slider
define sound_speedup      = "engine/phone/sounds/speedup.mp3"               # loops while the clock races forward
define sound_alarm        = "engine/phone/sounds/alarm_clock.mp3"                  # Sam's alarm clock
define alarm_ring_seconds   = 4.0     # alarm() with no thought: how long it rings
define alarm_snooze_seconds = 2.0     # alarm(..., snooze=True): the short ring before the thought

# ----- GALLERY AND PICTURES -----
define viewer_dm_photo_text   = "Photo"     # the small grey word under the sender's name
define viewer_dm_sent_text    = "Sent %s"   # the line under the print (%s is the time)
define gallery_title        = "Gallery"           # the title on its title bar
define gallery_found_text   = "found"             # after the count, like "14 found"
define gallery_empty_text   = "No pictures yet"   # shown while the gallery is empty
define wallpapers_title       = "Wallpapers"                 # the title on its title bar
define wallpapers_button_text = "Wallpapers"                 # the button on the Gallery's title bar
define gallery_button_text    = "Gallery"                    # the button on the Wallpapers title bar
define wallpaper_set_text     = "Set as home wallpaper"
define wallpaper_done_text    = "Home wallpaper set"

# ----- INSTAGAB -----
define ig_comments_title = "Post"                      # the title at the top of the comments page
define ig_messages_title = "Messages"
define ig_feed_title       = "<sam_nm>'s Feed"
define ig_likes_title       = "Likes"             # the title on its page
define ig_likes_empty_text  = "No likes yet"
define ig_likes_others_text = "and %s others"    # when the number is bigger than the names known
define ig_follows_followers_title = "Followers"   # the title on the followers list
define ig_follows_following_title = "Following"   # the title on the following list
define ig_follows_empty_text      = "Nobody yet"  # shown when the list is empty
define ig_dm_history_empty_text = "You and %s haven't messaged yet."   # %s is their user name
define ig_follows_others_text     = "and %s others"   # when the number is bigger than the people named
define ig_like_dm_delay     = 6.0                 # seconds before a DM set off by a like arrives (like_reaction)
define ig_end_waits_for_click = True   # True: after Sam's last comment and its replies, the page waits for a tap before the story goes on (like a chat does). False: the story goes on at once
define ig_followers_label = "followers"
define ig_following_label = "following"
define ig_dm_empty_text      = "No messages yet"
define ig_notice_label        = "InstaGab \u00b7 now"   # the small line at the top
define sound_ig_notification  = sound_notification   # its sound: change to a file of your own, like "engine/phone/sounds/ig_ping.mp3"
define ig_request_text         = "wants to follow you"   # the banner's second line
define ig_request_accept_text  = "Accept"                # the two buttons on the person's page
define ig_request_decline_text = "Decline"
define ig_request_title        = "Friend Request"        # the title on the card
define ig_request_view_text    = "View profile"          # the button under Accept and Decline
define ig_request_exit_text    = "Exit"                  # the button that brings the card back
define ig_pending_title      = "Notifications"   # the title on its page
define ig_pending_empty_text = "Nothing waiting" # shown when the list is empty
define ig_activity_seconds = 2.0                  # how long a pop-up banner stays
define ig_dm_banner_seconds = 3.0                 # how long a DM banner stays, then it goes by itself (the DM stays unread in the list)
define ig_activity_texts = {                      # the words under the name (text="..." in the story replaces them)
    "like":     "liked your picture",
    "accepted": "accepted your follow request",
    "comment":  "commented on your post",
    "post":     "posted a new picture",
    "mention":  "mentioned you in a comment",
}

# ----- THE PHONE: WALLPAPERS, BANNERS, HINTS -----
define slide_to_unlock_text   = "slide to unlock"   # the words on the slider
define lock_wallpaper       = "writer/media/wallpapers/bugatti_1_w.png"
define home_wallpaper_start = "bugatti_1"    # a short name from system_wallpapers
define save_to_my_phone_text      = "Save to my phone"
define save_to_my_phone_done_text = "Saved"
define system_wallpapers = [
    ("bugatti_1", "writer/media/wallpapers/bugatti_1.png", "writer/media/wallpapers/bugatti_1_w.png"),
    ("bugatti_2", "writer/media/wallpapers/bugatti_2.png", "writer/media/wallpapers/bugatti_2_w.png"),
]
define picture_wallpapers = {
    "emma_1":      "writer/cast/emma/pictures/wallpapers/emma_1_w.png",
    "emma_dm_1":   "writer/cast/emma/pictures/wallpapers/emma_dm_1_w.png",
    "emma_dm_2":   "writer/cast/emma/pictures/wallpapers/emma_dm_2_w.png",
    "emma_ig_red": "writer/cast/emma/pictures/wallpapers/emma_ig_red_w.png",
    "megan_1": "writer/cast/megan/wallpapers/megan_1_w.png",
    "tammy_1": "writer/cast/tammy/pictures/wallpapers/tammy_1_w.png",
    "tammy_2": "writer/cast/tammy/pictures/wallpapers/tammy_2_w.png",
}
define status_online_text  = "ONLINE"
define status_offline_text = "OFFLINE"
define status_new_text     = "New Message"
define status_notify_text  = "Message Notification"
define status_typing_text  = "typing..."
define notify_delay = 0.5    # seconds to wait before the banner appears
define notify_time  = 3.0    # seconds the banner stays
define time_lapse_seconds = 1.2    # how long the race takes, in real seconds
define battery_per_hour = 5        # how much the battery goes down for every hour the clock jumps. 0 = it never changes by itself
define battery_low_thought = "Oh dang, need to plug in my charger."    # the thought when it gets down to 3%. "" = no thought
define hint_enabled     = True               # False: no hint box at all
define hint_prefix      = "Hint: "           # the word in front of every hint
define hint_message_text   = "You have a message from %s."
define hint_message_out_text = "Message %s."    # start_message: the owner of the phone writes first
define hint_dm_text        = "You have an InstaGab message from %s."
define hint_request_text   = "You have a pending friend request on InstaGab."
define hint_instagab_text  = "Respond to a post in InstaGab."
define hint_comment_text   = "Add a comment to this post."
define hint_continue_text  = "Tap outside the phone to carry on."
define hint_answer_text    = "Tap the green button to answer the call."
define hint_hangup_text    = "Tap the red button to end the call."
define hint_dial_text      = "Tap the green button to call."
define hint_browse_text    = "Look around the phone, then press \"%s\"."   # browse_phone: %s is the button's words
define hint_slide_text     = "Slide to unlock %s's phone."              # a locked phone with a code: the owner's name
define hint_code_text      = "Type in %s's code: %s"                    # the number pad is open: the owner's name, then the code
define hint_reply_text     = "Choose a reply."
define hint_queued_call_text = "Open Calls and call %s."
define hint_end_text       = "That's all for now. Tap the card, then slide to unlock to look around the phone."
define hint_time_text      = "Time is passing..."                    # the clock is moving on by itself
define hint_default_text   = "Tap to carry on."                       # nothing else is waiting: the box is never empty
