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
# opens it in a black panel on the phone's screen. A click closes it.
# Positions are in pixels, like the banners.
##############################################################################

define viewer_x       = -37     # the panel's right edge, from the right edge of the game screen (more negative = further left)
define viewer_top     = 110     # the panel's top edge, from the top of the game screen
define viewer_width   = 400
define viewer_height  = 800
define viewer_margin  = 10      # empty space between the panel's edge and the picture
define viewer_color   = "#000000"    # the panel's colour
define viewer_upscale = True    # True: small pictures are enlarged to fit the panel
                                # False: they are never shown larger than they really are


##############################################################################
# LANDSCAPE VIDEO PLAYER
# A video from the landscape folder plays on a sideways phone: the upright
# phone turns 90 degrees, slides left and plays the video. Closing it turns
# the phone back.
##############################################################################

define video_landscape_frame  = "images/phone/phone_frame_landscape.png"   # the sideways phone picture
define video_landscape_size   = (945, 471)         # that picture's width and height
define video_landscape_screen = (19, 23, 904, 425) # the screen opening in it: left, top, width, height
define video_portrait_width   = 471                # the width of the upright phone picture
define video_landscape_right  = 0                  # gap between the phone and the right edge of the game screen
define video_landscape_centre = 522                # height of the phone's middle (the upright phone's middle is 522)
define video_rotate_seconds   = 0.6                # how long the turn takes. 0 = no turn, it just appears

# ----- the controls -----
# A bar along the bottom of the video. It hides when the mouse hasn't moved
# for a few seconds or has left the game window. A click on the video pauses
# it, the space bar pauses and plays, and the stop button (or Esc) closes it.
define video_controls_hide_seconds     = 2.0     # seconds without moving the mouse before the bar hides
define video_controls_stay_when_paused = True    # True: the bar stays while the video is paused
define video_update_seconds = 0.05     # how often the slider and the time update (smaller = smoother, but uses more power)
define video_volume_start              = 1.0     # the volume each video starts at (1 = full, 0.5 = half). It goes back to 1 when the video closes.

define video_controls_height   = 64               # how tall the bar is
define video_controls_gap      = 14               # space between the controls
define video_controls_bg_color = "#000000b3"      # the bar's colour (the last two letters are how solid)
define video_controls_color       = "#ffffff"     # buttons and text
define video_controls_hover_color = "#dfe6ec"     # a button when the mouse is over it
define video_controls_text_size   = 20            # the time text

define video_icon_size     = 30                   # how big the control icons are
define video_play_image    = "images/phone/video_play.png"      # shown while paused
define video_pause_image   = "images/phone/video_pause.png"     # shown while playing
define video_stop_image    = "images/phone/video_stop.png"
define video_volume_image  = "images/phone/video_volume.png"

define video_bar_width     = 440                  # the length of the time slider
define video_volume_width  = 90                   # the length of the volume slider
define video_time_width    = 120                  # room for the time text
define video_bar_thickness = 12                   # how thick both sliders are
define video_thumb_width   = 10                   # how wide the slider handles are
define video_bar_color      = "#ffffff30"         # a slider's empty part
define video_bar_done_color = "#ffffff8c"         # a slider's filled part
define video_thumb_color    = "#ffffff8c"         # the slider handles


##############################################################################
# GALLERY
# Every picture and video the player has seen in a chat is kept here, newest
# first. Tapping one opens it in the picture viewer. The grid sits in the same
# window as the chats, and leaves room on the right for the scroll handle.
##############################################################################

define gallery_title        = "Gallery"           # the title on its title bar
define gallery_found_text   = "found"             # after the count, like "14 found"
define gallery_empty_text   = "No pictures yet"   # shown while the gallery is empty

# The grid. The tile size works itself out from these.
define gallery_columns  = 3      # how many tiles across
define gallery_gap      = 3      # space between tiles
define gallery_width    = 400    # width of the grid window (the same as chat_window_width)
define gallery_top      = 205    # top edge of the grid, from the top of the game screen
define gallery_height   = 545    # height of the grid (it should end above the « button)

# The tiles
define gallery_tile_color   = "#2a343f"    # shows behind a video that has no thumbnail
define gallery_show_names   = False        # True: a small name tag on each tile
define gallery_name_size    = 13           # the name tag's size
define gallery_name_color   = "#ffffff"
define gallery_play_size    = 40           # the play mark on videos
define gallery_empty_size   = 20           # the "No pictures yet" text


##############################################################################
# WALLPAPERS SCREEN
# Opened from the "Wallpapers" button on the Gallery's title bar; its own
# "Gallery" button goes back. It uses the Gallery's grid settings (columns,
# gap, top and height). Tapping a wallpaper opens it in the picture viewer
# with a "Set as home wallpaper" button at the bottom.
##############################################################################

# Wording
define wallpapers_title       = "Wallpapers"                 # the title on its title bar
define wallpapers_button_text = "Wallpapers"                 # the button on the Gallery's title bar
define gallery_button_text    = "Gallery"                    # the button on the Wallpapers title bar
define wallpaper_set_text     = "Set as home wallpaper"
define wallpaper_done_text    = "Home wallpaper set"

# The tiles. Each tile has the phone screen's shape.
define wallpaper_tile_ratio  = 2.127                      # height divided by width (the phone screen is 425 x 904)
define wallpaper_screen_crop = (23, 19, 425, 904)         # the part of a wallpaper that shows on the phone screen
define wallpaper_ring_color  = "#25D366"                  # the outline round the wallpaper in use
define wallpaper_ring_width  = 4
define wallpaper_tick_image  = "images/phone/wallpaper_tick.png"    # the tick on the wallpaper in use

# The small buttons on the title bars (the Gallery's "Wallpapers" button and
# the Wallpapers screen's "Gallery" button). InstaGab borrows the same picture
# for its buttons.
define wallpaper_pill_image       = "images/phone/wallpaper_pill.png"
define wallpapers_pill_color      = "#394450"
define wallpapers_pill_hover      = "#4a5a6a"
define wallpapers_pill_text_color = "#ffffff"
define wallpapers_pill_size       = 15

# The big "Set as home wallpaper" button in the picture viewer. The gap is
# measured up from the bottom of the viewer panel.
define wallpaper_button_image       = "images/phone/wallpaper_button.png"
define wallpaper_button_width       = 300
define wallpaper_button_height      = 50
define wallpaper_button_gap         = 25
define wallpaper_button_size        = 17
define wallpaper_button_color       = "#25D366"
define wallpaper_button_hover       = "#3be07a"
define wallpaper_button_text_color  = "#081c0e"
define wallpaper_button_done_color  = "#232b33"    # the button after it has been pressed
define wallpaper_button_done_text   = "#25D366"    # its words after it has been pressed
