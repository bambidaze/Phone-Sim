##############################################################################
# core_tablet.rpy - THE TABLET ITSELF
#
# Where the tablet sits on the game screen, how big it is, and what is on its
# screen. Every value below is safe to change.
#
#   THE PICTURES           the three pictures in game/engine/tablet/images/
#   SIZE AND POSITION      how big the tablet is and where it sits
#   THE SCREEN BACKGROUND  the colour and pattern behind everything on the screen
#   THE SCREEN LOOK        brightness, softness and glass, so it feels like a real screen
#   THE STATUS BAR         the time, the date, the wifi and the battery along the top
#   THE TEST WORDS         the words you see while testing
#   THE TEST KEY           the key that shows and hides the tablet
#
# HOW POSITIONS WORK ON THE TABLET
# Positions are measured from the top-left corner of the game screen, in
# pixels. The game screen is 1920 wide and 1080 high. Bigger x means further
# right, and bigger y means lower. The phone is not moved: its frame sits
# against the right edge, from x = 1449 to x = 1920.
##############################################################################


# ----- THE PICTURES -----
# The three pictures are in game/engine/tablet/images/ and are all the same size:
#   tablet_frame.png    the tablet itself, with the screen cut out
#   tablet_mask.png    the shape of the screen (white = screen)
#   tablet_screen.png   a plain dark screen, used until the story fills it
# If you replace them with pictures of a different size, change the numbers
# below to match.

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

    std("tablet_picture_w", 1513)  # the width of the three pictures, in pixels
    std("tablet_picture_h", 1021)  # the height of the three pictures, in pixels

    # Where the top-left corner of the screen opening sits INSIDE the picture.
    # Measured from the top-left corner of the picture, not of the game screen.
    std("tablet_screen_x", 64)  # the left edge of the screen opening
    std("tablet_screen_y", 64)  # the top edge of the screen opening
    std("tablet_screen_w", 1385)  # the width of the screen opening
    std("tablet_screen_h", 893)  # the height of the screen opening


    # ----- SIZE AND POSITION -----
    std("tablet_width", 1420)  # how wide the tablet picture is shown on the game screen
    std("tablet_x", 10)  # the left edge of the tablet, from the left of the game screen
    std("tablet_y", 43)  # the top edge of the tablet, from the top of the game screen
    std("tablet_zorder", 90)  # what the tablet sits in front of (a bigger number is more in front)


    # ----- THE SCREEN BACKGROUND -----
    # A coloured background with a faint pattern of little drawings on top. It
    # uses the same picture and the same gold as InstaGab, on a dark background so
    # it is easy on the eyes. For InstaGab's bright cream, use "#fbf3e4" for the
    # background, "#c9a24a" at 0.18 for the pattern, and "#3b3226" for the words.
    # A WALLPAPER: name a picture and it fills the screen. It is placed at the
    # top-left corner of the screen opening by itself, so there are no position
    # numbers. Make it exactly 1385 x 893 pixels (the size of the screen opening).
    # Use "" for no wallpaper, and the background below shows instead.
    std("tablet_wallpaper", "engine/tablet/images/test.png")  # the wallpaper picture ("" = none)

    std("tablet_bg_color", "#1a1d24")  # the background (dark slate)
    std("tablet_pattern", "engine/phone/images/instagab_pattern.png")  # the picture of little drawings
    std("tablet_pattern_crop", (23, 19, 425, 904))  # the part of that picture to repeat: x, y, width, height (this trims its empty edges)
    std("tablet_pattern_color", "#c9a24a")  # the little drawings (gold)
    std("tablet_pattern_alpha", 0.16)  # how strong the drawings are: 0 = gone, 1 = full colour


    # ----- THE SCREEN LOOK -----
    # What makes the wallpaper feel like it is on a real tablet screen and not a
    # photo stuck on top. All four are safe to change.
    std("tablet_brightness", -0.08)  # how bright the picture is: 0 = as it is, below 0 darker, above 0 brighter (try -0.2 to 0.2)
    std("tablet_contrast", 0.92)  # how punchy: 1 = as it is, lower is softer, higher is harder
    std("tablet_saturation", 0.90)  # how strong the colours are: 1 = as it is, 0 = black and white
    std("tablet_glass", 0.70)  # the glass: a soft shadow round the edges and a faint sheen. 0 = off, 1 = full strength
                                           # (its picture is engine/tablet/images/tablet_glass.png)


    # ----- THE STATUS BAR -----
    # The strip along the top of the tablet screen: the time and the date in two
    # small dark pills on the left, and the wifi, battery and percentage in one
    # pill on the right (the camera notch is in the middle). It looks like the
    # phone's status bar and shows the same time, date and battery, but these
    # settings are the tablet's own: changing them never changes the phone.
    # Sizes and positions are in game-screen pixels, the same as on the phone.
    #
    # The tablet has its own battery, separate from the phone. In the story:
    #              $ set_tablet_battery(40)     the battery level, any number 0 to 100
    # It stays as the story left it, and is saved with the game. The time and
    # the date are the only things the tablet and the phone share (the game's clock).
    std("tablet_status_show", True)  # False: no status bar at all
    std("tablet_battery_start_level", 100)  # the tablet's battery when a new game starts
    std("tablet_wifi_image", "engine/phone/images/status_wifi.png")  # the wifi picture

    # Where it sits. Measured from the top-left of the tablet's screen, not of the game screen.
    std("tablet_status_row_y", 14)  # the middle of the pills, down from the top of the screen
    std("tablet_status_left_x", 26)  # the left end of the time words, in from the left of the screen
    std("tablet_status_right_inset", 18)  # how far the right pill stops short of the right edge of the screen
    std("tablet_pill_gap", 8)  # the space between the time pill and the date pill

    # The words
    std("tablet_status_text_size", 14)  # the time and the date (both the same size)
    std("tablet_status_text_color", "#ffffff")
    std("tablet_percent_size", 12)  # the battery percentage
    std("tablet_percent_color", "#ffffff")

    # The battery is drawn by the game: an outline with a fill that follows the level.
    std("tablet_battery_fill_color", "#ffffff")  # the fill
    std("tablet_battery_low_color", "#ff3d32")  # the fill when the battery is low
    std("tablet_battery_low_level", 20)  # at this level or below the fill turns the low colour

    # The pills
    std("tablet_pill_height", 28)
    std("tablet_pill_corner", 16)  # the rounded end in the picture
    std("tablet_pill_pad_x", 18)  # space each side of the words in the time and date pills
    std("tablet_pill_color", "#0c1016")  # the dark body
    std("tablet_pill_alpha", 0.46)  # how solid the body is: 0 = invisible, 1 = solid
    std("tablet_pill_edge_color", "#ffffff")  # the thin edge
    std("tablet_pill_edge_alpha", 0.18)  # how strong the edge is: 0 = no edge
    std("tablet_pill_fill_image", "engine/phone/images/status_pill_fill.png")  # the pill pictures (white, the game colours them)
    std("tablet_pill_edge_image", "engine/phone/images/status_pill_edge.png")

    # Inside the right pill. Distances are measured from the left end of the pill.
    std("tablet_right_pad_left", 11)  # space left of the wifi
    std("tablet_right_pad_right", 12)  # space right of the percentage
    std("tablet_battery_dx", 40)  # the battery, right of the wifi
    std("tablet_percent_dx", 88)  # the percentage, right of the wifi
    std("tablet_wifi_dx", 2)  # the wifi picture, in from the left end of the wifi space
    std("tablet_wifi_y", 5)  # the wifi picture, down from the top of the pill
    std("tablet_battery_y", 3)  # the battery, down from the top of the pill


    # ----- THE TEST WORDS -----
    # What shows on the tablet screen while we are testing.
    std("tablet_test_text", "This is the tablet screen.")  # the words on the test screen
    std("tablet_test_text_color", "#f5eddc")  # their colour
    std("tablet_test_text_size", 48)  # their size
    std("tablet_test_text_x", 80)  # how far in from the left of the screen opening
    std("tablet_test_text_y", 80)  # how far down from the top of the screen opening


    # ----- THE TEST KEY -----
    # Press this key while the game is running to show or hide the tablet. A key
    # name looks like "K_F9" (the F9 key) or "K_F10". Use "" to turn the key off.
    std("tablet_test_key", "")
