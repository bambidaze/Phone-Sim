##############################################################################
# advanced.rpy - YOUR CHANGES TO THE ENGINE'S STANDARD SETTINGS
#
# Every look-and-feel setting (sizes, colours, positions, fonts) has a STANDARD
# value in the engine:  engine/phone/settings/  and  engine/tablet/settings/.
# Never edit those files: an engine update replaces them. Change a setting HERE.
#
# HOW TO CHANGE A SETTING
#   1. Find it in the engine's settings file. It looks like this:
#          std("bubble_corner", 32)        # how round the bubbles are
#   2. Copy it below and write it as a define, with your own value:
#          define bubble_corner = 24
#   3. Save and restart the game. Your value wins.
#   To go back to the standard value, delete your line.
#
# RULES
#   - Write plain values (a number, "words in quotes", "#rrggbb" colours, file paths).
#   - Don't use the name of another engine setting as the value: this file is read
#     before the engine's, so those don't exist yet.
#   - Don't copy a line that is already in phone.rpy or tablet.rpy: change it there.
#   - log.txt lists each setting you changed ("SETTING yours: ...").
##############################################################################

# These lines are read before the engine's, so the engine knows what you changed.
init offset = -20

# Example (remove the # to use it):
# define bubble_corner = 24

# InstaGab feed header (Sam, 2026-12-17): smaller title and avatar, more room top and bottom.
define ig_feed_title_size = 30
define ig_feed_avatar = 48
define ig_feed_band_h = 90

# The numbers in the video timer (Sam, 2026-12-22): Roboto, because its numbers are all the
# same width, so the timer doesn't jiggle as it counts. The letters stay in Inter.
define font_system = FontGroup().add("engine/phone/fonts/roboto/Roboto-Regular.ttf", 0x30, 0x39).add("engine/phone/fonts/inter/Inter-Medium.ttf", None, None)

# No read ticks on a phone call: nobody "reads" what is said out loud. They come back
# by themselves in chats. (To have no ticks anywhere, delete this and write
# define read_ticks_show = False)
init python:
    read_ticks_show = True
    renpy.not_const("read_ticks_show")    # it changes while the game is running

    def ticks_off_in_calls():
        show = not getattr(store, "call_state", "")
        if store.read_ticks_show != show:
            store.read_ticks_show = show

    config.start_interact_callbacks.append(ticks_off_in_calls)
