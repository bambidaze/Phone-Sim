##############################################################################
# core_tablet_video.rpy - THE TABLET'S SWAP WITH THE PHONE AND ITS VIDEO PLAYER
#
# Every value below is safe to change. The tablet itself (its size, position, pictures
# and screen) is in core_tablet.rpy. The code that uses these is in tablet_video.rpy.
#
#   SWAPPING WITH THE PHONE   the slide, where the tablet stops, the black wallpaper
#   THE VIDEO PLAYER          the full screen button and how long a thought stays
#   THE CARDS                 the words and sizes on a card or panel
#   THE REVIEW PANEL          the size of the words and the space between lines
##############################################################################


# ----- SWAPPING WITH THE PHONE -----
# $ tablet_swap_in() slides the phone to the right and the tablet in from the left.
# $ tablet_swap_out() puts them back. (tablet_video.rpy)

# How long the slide takes, in seconds.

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

    std("tablet_slide_seconds", 0.8)

    # How far the phone slides right, in pixels. The phone is 471 wide, so 441 leaves about 30
    # pixels of its left edge showing.
    std("tablet_phone_shift", 441)

    # How far the tablet slides in from where it normally sits (its left edge at tablet_x
    # above). 225 puts it about in the middle of the game screen, clear of the phone's edge.
    # Bigger = further right.
    std("tablet_shift", 225)

    # How far inside the tablet's screen opening words and video stay, in pixels (keeps square
    # corners off the tablet's rounded bevel).
    std("tablet_inset", 26)

    # The tablet's wallpaper from when it slides in until it has slid out again. A black picture
    # the size of the screen opening. Use "" to keep the normal wallpaper.
    std("tablet_video_wallpaper", "")

    # True: the stat table (counters_debug_enabled in writer_counters.rpy) and the hint box are
    # hidden while the tablet is swapped in, so they do not draw over the tablet. They come back
    # when the phone does. Set False to keep them showing all the time.
    std("tablet_hide_stats", True)

    # The phone screens that $ tablet_swap_in() closes first, so none of them stays in place while
    # the phone slides away (the home screen is always swapped). Add a screen name if you add an
    # app of your own.
    std("tablet_swap_closes", [
        "phone_lock", "message_list", "message_history", "gallery", "wallpapers", "image_preview",
        "call_list", "call_dial", "call_incoming", "call_live",
        "instagab_backdrop", "instagab_feed", "instagab_comments", "instagab_profile",
        "instagab_messages", "instagab_pending", "instagab_dm", "instagab_dm_history",
    ])


    # ----- THE VIDEO PLAYER -----
    # call tablet_video_play(...) plays a video on the tablet's screen with the phone's control
    # bar (see core_gallery_and_video.rpy for its look) and a full screen button at its right end.

    # The full screen button's two pictures, white on clear, coloured like the other controls.
    # The first is shown in the tablet, the second while the video fills the whole game screen.
    std("tablet_fullscreen_image", "engine/tablet/images/tablet_fullscreen.png")
    std("tablet_fullscreen_off_image", "engine/tablet/images/tablet_fullscreen_off.png")

    # A thought over the video stays for the longer of these two: the minimum, or the number of
    # letters times the seconds per letter. Then it goes away by itself. The video never stops
    # for it.
    std("tablet_thought_min_seconds", 4.0)
    std("tablet_thought_per_char", 0.06)

    # ----- THE CARDS (a card, a thought over the video, the review panel) -----
    # The words under a card or panel that waits for a click, their size and colour.
    std("tablet_continue_text", "click to go on")
    std("tablet_continue_size", 17)
    std("tablet_continue_color", "#7d8790")

    # The small label above a thought and the size of the words on a card.
    std("tablet_card_label_size", 22)
    std("tablet_card_text_size", 32)


    # The review panel (screen tablet_review): how big the words are, and the space between lines.
    std("tablet_review_text_size", 28)
    std("tablet_review_spacing", 20)
