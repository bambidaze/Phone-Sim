##############################################################################
# tablet.rpy - THE TABLET: THE SETTINGS A WRITER CHANGES
#
# The words on screen, the sounds, the wallpapers and the timings. Change any
# value here and the game uses yours. Delete a line and the engine's standard
# value comes back, so nothing breaks.
#
# Write each value plainly (a number, words in quotes, a file path). A line here
# can use another line from THIS file, but not a setting that only the engine has.
#
# Everything else (sizes, colours, positions, fonts) has a standard value in
# engine/tablet/settings/. To change one of those, see writer/settings/advanced.rpy.
##############################################################################

# These lines are read before the engine's, so the engine knows what you changed.
init offset = -20


# ----- THE TABLET -----
define tablet_wallpaper = "engine/tablet/images/test.png"        # the wallpaper picture ("" = none)
define tablet_test_text = "This is the tablet screen."   # the words on the test screen

# ----- THE TABLET'S VIDEOS -----
define tablet_video_wallpaper = "engine/tablet/images/tablet_video_black.png"    # behind the tablet while it is in ("" = the normal wallpaper)
define tablet_thought_min_seconds = 4.0
define tablet_continue_text = "click to go on"
