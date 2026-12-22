##############################################################################
# core_gallery_and_video.rpy - THE GALLERY, THE PICTURE VIEWER AND VIDEOS
#
#   PICTURE VIEWER          the black panel a picture or video opens in
#   LANDSCAPE VIDEO PLAYER  the sideways phone that plays landscape videos
#   GALLERY                 the Gallery app
#   WALLPAPERS SCREEN       where the player picks the home screen wallpaper,
#                           and the "Set as home wallpaper" button
#
# Which videos are portrait or landscape, and the list of pictures and videos,
# are in writer_pictures_and_videos.rpy. The list of wallpapers is in
# core_phone.rpy (section WALLPAPERS).
##############################################################################


##############################################################################
# PICTURE VIEWER
# Tapping a picture or a portrait video (in a chat, the Gallery or InstaGab)
# opens it over the phone's whole screen. A click closes it.
# Positions are in pixels, like the banners.
##############################################################################

# Where the picture goes on the phone's screen: left, top, width, height,
# measured from the top-left corner of the phone. The top leaves room for the
# clock and battery. The "Set as home wallpaper" and "Save to my phone" buttons
# sit at the bottom of this space, and the picture shrinks to make room for them.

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

    std("viewer_area", (23, 60, 425, 800))
    std("viewer_ig_background", False)  # True: InstaGab pictures open on InstaGab's cream background
                                           # False: they open on viewer_color like everything else

    # The old panel settings below. InstaGab's comment sheet still uses viewer_top
    # and viewer_height, so keep them.
    std("viewer_x", -37)  # the panel's right edge, from the right edge of the game screen (more negative = further left)
    std("viewer_top", 110)  # the panel's top edge, from the top of the game screen
    std("viewer_width", 400)
    std("viewer_height", 800)
    std("viewer_margin", 0)  # empty space round the picture (0: it fills the width)
    std("viewer_color", "#000000")  # the background behind the picture (outside InstaGab)
    std("viewer_upscale", True)  # True: small pictures are enlarged to fit the panel
                                    # False: they are never shown larger than they really are

    # DM PICTURES. A picture opened from an InstaGab DM is shown as part of
    # InstaGab: the DM's top strip (with a back arrow), the sender's picture and
    # name, and the picture as a print on the cream page, in a cream frame with a
    # gold edge and a soft shadow, with the time it was sent under it.
    std("viewer_dm_style", True)  # False: DM pictures open like any other InstaGab picture
    std("viewer_dm_edge_color", "#c9a24a")  # the edge round the print (the banners' gold)
    std("viewer_dm_mat_color", "#fdf7f0")  # the frame between the edge and the picture (InstaGab's band cream)
    std("viewer_dm_mat", 10)  # how wide that cream frame is
    std("viewer_dm_side", 22)  # space between the print and the sides of the page
    std("viewer_dm_gap", 22)  # space above the print, and below the "Sent" line
    std("viewer_dm_shadow", True)  # False: no shadow under the print
    std("viewer_dm_shadow_alpha", 0.18)  # how dark the shadow is (0 to 1)
    std("viewer_dm_shadow_offset", 6)  # how far down the shadow sits
    std("viewer_dm_photo_text", "Photo")  # the small grey word under the sender's name
    std("viewer_dm_sent_text", "Sent %s")  # the line under the print (%s is the time)
    std("viewer_dm_sent_size", 14)
    std("viewer_dm_sent_color", "#8a6a1e")  # deep gold-brown, as in the comments
    std("viewer_dm_sent_gap", 10)  # space between the print and the "Sent" line


    ##############################################################################
    # LANDSCAPE VIDEO PLAYER
    # A video from the landscape folder plays on a sideways phone: the upright
    # phone turns 90 degrees, slides left and plays the video. Closing it turns
    # the phone back.
    ##############################################################################

    std("video_landscape_frame", "engine/phone/images/phone_frame_landscape.png")  # the sideways phone picture
    std("video_landscape_size", (945, 471))  # that picture's width and height
    std("video_landscape_screen", (19, 23, 904, 425))  # the screen opening in it: left, top, width, height
    std("video_portrait_width", 471)  # the width of the upright phone picture
    std("video_landscape_right", 0)  # gap between the phone and the right edge of the game screen
    std("video_landscape_centre", 522)  # height of the phone's middle (the upright phone's middle is 522)
    std("video_rotate_seconds", 0.6)  # how long the turn takes. 0 = no turn, it just appears

    # ----- the controls -----
    # A bar along the bottom of the video. It hides when the mouse hasn't moved
    # for a few seconds or has left the game window. A click on the video pauses
    # it, the space bar pauses and plays, and the stop button (or Esc) closes it.
    std("video_controls_hide_seconds", 2.0)  # seconds without moving the mouse before the bar hides
    std("video_controls_stay_when_paused", True)  # True: the bar stays while the video is paused
    std("video_update_seconds", 0.05)  # how often the slider and the time update (smaller = smoother, but uses more power)
    std("video_volume_start", 1.0)  # the volume each video starts at (1 = full, 0.5 = half). It goes back to 1 when the video closes.

    std("video_controls_height", 64)  # how tall the bar is
    std("video_controls_gap", 14)  # space between the controls
    std("video_controls_bg_color", "#000000b3")  # the bar's colour (the last two letters are how solid)
    std("video_controls_color", "#ffffff")  # buttons and text
    std("video_controls_hover_color", "#dfe6ec")  # a button when the mouse is over it
    std("video_controls_text_size", 20)  # the time text

    std("video_icon_size", 30)  # how big the control icons are
    std("video_play_image", "engine/phone/images/video_play.png")  # shown while paused
    std("video_pause_image", "engine/phone/images/video_pause.png")  # shown while playing
    std("video_stop_image", "engine/phone/images/video_stop.png")
    std("video_volume_image", "engine/phone/images/video_volume.png")

    std("video_bar_width", 440)  # the length of the time slider
    std("video_volume_width", 90)  # the length of the volume slider
    std("video_time_width", 120)  # room for the time text
    std("video_bar_thickness", 12)  # how thick both sliders are
    std("video_thumb_width", 10)  # how wide the slider handles are
    std("video_bar_color", "#ffffff30")  # a slider's empty part
    std("video_bar_done_color", "#ffffff8c")  # a slider's filled part
    std("video_thumb_color", "#ffffff8c")  # the slider handles


    ##############################################################################
    # GALLERY
    # Every picture and video the player has seen in a chat is kept here, newest
    # first. Tapping one opens it in the picture viewer. The grid sits in the same
    # window as the chats, and leaves room on the right for the scroll handle.
    ##############################################################################

    std("gallery_title", "Gallery")  # the title on its title bar
    std("gallery_found_text", "found")  # after the count, like "14 found"
    std("gallery_empty_text", "No pictures yet")  # shown while the gallery is empty

    # The grid. The tile size works itself out from these.
    std("gallery_columns", 3)  # how many tiles across
    std("gallery_gap", 3)  # space between tiles
    std("gallery_width", 400)  # width of the grid window (the same as chat_window_width)
    std("gallery_top", 205)  # top edge of the grid, from the top of the game screen
    std("gallery_height", 545)  # height of the grid (it should end above the « button)

    # The tiles
    std("gallery_tile_color", "#2a343f")  # shows behind a video that has no thumbnail
    std("gallery_show_names", False)  # True: a small name tag on each tile
    std("gallery_name_size", 13)  # the name tag's size
    std("gallery_name_color", "#ffffff")
    std("gallery_play_size", 40)  # the play mark on videos
    std("gallery_empty_size", 20)  # the "No pictures yet" text


    ##############################################################################
    # WALLPAPERS SCREEN
    # Opened from the "Wallpapers" button on the Gallery's title bar; its own
    # "Gallery" button goes back. It uses the Gallery's grid settings (columns,
    # gap, top and height). Tapping a wallpaper opens it in the picture viewer
    # with a "Set as home wallpaper" button at the bottom.
    ##############################################################################

    # Wording
    std("wallpapers_title", "Wallpapers")  # the title on its title bar
    std("wallpapers_button_text", "Wallpapers")  # the button on the Gallery's title bar
    std("gallery_button_text", "Gallery")  # the button on the Wallpapers title bar
    std("wallpaper_set_text", "Set as home wallpaper")
    std("wallpaper_done_text", "Home wallpaper set")

    # The tiles. Each tile has the phone screen's shape.
    std("wallpaper_tile_ratio", 2.127)  # height divided by width (the phone screen is 425 x 904)
    std("wallpaper_screen_crop", (23, 19, 425, 904))  # the part of a wallpaper that shows on the phone screen
    std("wallpaper_ring_color", "#25D366")  # the outline round the wallpaper in use
    std("wallpaper_ring_width", 4)
    std("wallpaper_tick_image", "engine/phone/images/wallpaper_tick.png")  # the tick on the wallpaper in use

    # The small buttons on the title bars (the Gallery's "Wallpapers" button and
    # the Wallpapers screen's "Gallery" button). InstaGab borrows the same picture
    # for its buttons.
    std("wallpaper_pill_image", "engine/phone/images/wallpaper_pill.png")
    std("wallpapers_pill_color", "#394450")
    std("wallpapers_pill_hover", "#4a5a6a")
    std("wallpapers_pill_text_color", "#ffffff")
    std("wallpapers_pill_size", 15)

    # The big "Set as home wallpaper" button in the picture viewer. The gap is
    # measured up from the bottom of the viewer panel.
    std("wallpaper_button_image", "engine/phone/images/wallpaper_button.png")
    std("wallpaper_button_width", 300)
    std("wallpaper_button_height", 50)
    std("wallpaper_button_gap", 25)
    std("wallpaper_button_size", 17)
    std("wallpaper_button_color", "#25D366")
    std("wallpaper_button_hover", "#3be07a")
    std("wallpaper_button_text_color", "#081c0e")
    std("wallpaper_button_done_color", "#232b33")  # the button after it has been pressed
    std("wallpaper_button_done_text", "#25D366")  # its words after it has been pressed


    ##############################################################################
    # SAVED PICTURES
    # When Sam is on someone else's phone (Emma's) and presses "Save to my phone",
    # the game remembers it. This table says what a save does, by who first sent
    # or posted the picture. Each picture only counts once.
    #   change    counters to move, like a chat reply
    #   consent   a content family (writer_paths.rpy): when the player chose "Not
    #             for me" for it, the save still works but the counters don't move
    #   risky     True: the picture is compromising. While it is on Sam's phone,
    #             risky_pictures() counts it, for a scene where Emma finds it.
    # A sender who isn't listed is still remembered, but moves nothing.
    # In story files: saved_from("clyde"), saved_picture("clyde_dm_1"),
    # risky_pictures(), risky_pictures("tammy").
    ##############################################################################

    std("saved_picture_effects", {
        "clyde":   {"change": {"sam_same_sex_interest": 1}, "consent": "same_sex", "risky": True},
        "bethany": {"change": {"sam_to_bethany": 1, "sam_horny": 1}, "risky": True},
        "megan":   {"change": {"sam_attraction_megan": 1, "sam_horny": 1}, "risky": True},
        "tammy":   {"change": {"sam_to_tammy": 1, "sam_horny": 1}, "risky": True},
    })
