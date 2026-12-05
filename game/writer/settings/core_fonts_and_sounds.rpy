##############################################################################
# core_fonts_and_sounds.rpy - THE FONTS AND THE SOUNDS
#
#   FONTS    the font files, and which font each kind of text uses
#   SOUNDS   the sound files the phone plays
#
# The text SIZES are with the things they belong to: core_phone.rpy,
# core_chats.rpy and core_instagab.rpy.
##############################################################################


##############################################################################
# FONTS
# Part 1 is the list of font files. Each file is written ONCE here, with a
# short name.
# Part 2 says which font each kind of text uses. It only ever uses the short
# names from part 1, never a file path.
#
# To add a font: copy the file into game/fonts/inter/ or game/fonts/roboto/,
# then add one line to part 1.
# To change how something looks: change its line in part 2 to another short
# name.
# InstaGab picks its fonts from part 1 too (core_instagab.rpy).
##############################################################################

# ----- PART 1: THE FONT FILES -----
# Inter files are in game/fonts/inter/, Roboto files are in game/fonts/roboto/
define font_inter_regular          = "fonts/inter/Inter-Regular.ttf"
define font_inter_medium           = "fonts/inter/Inter-Medium.ttf"
define font_inter_semibold         = "fonts/inter/Inter-SemiBold.ttf"
define font_inter_bold             = "fonts/inter/Inter-Bold.ttf"
define font_inter_italic           = "fonts/inter/Inter-Italic.ttf"
define font_inter_display_semibold = "fonts/inter/InterDisplay-SemiBold.ttf"
define font_roboto_light           = "fonts/roboto/Roboto-Light.ttf"
define font_roboto_regular         = "fonts/roboto/Roboto-Regular.ttf"

# ----- PART 2: WHICH FONT EACH KIND OF TEXT USES -----
# Chats
define font_chat            = font_inter_regular          # chat bubbles, and the names above bubbles
define font_chat_time       = font_inter_medium           # the time under each bubble
define font_system          = font_inter_medium           # grey chat lines, and the label on a thought card
define font_thought         = font_inter_italic           # the thought itself
define font_reply           = font_inter_medium           # the words on the menu pills (reply buttons)
# Lock screen and home screen
define font_clock           = font_roboto_light           # the big clock
define font_date            = font_roboto_regular         # the date under the clock
define font_button          = font_inter_regular          # "slide to unlock" and the » on the knob
define font_badge           = font_inter_bold             # the number on a red badge
# Banners and title bars
define font_title           = font_inter_display_semibold # the titles: "Chats", "Gallery", "Wallpapers"
define font_new_banner_name = font_inter_semibold         # the contact's name on a banner
define font_banner_status   = font_inter_medium           # ONLINE, OFFLINE, New Message
define font_banner_typing   = font_inter_italic           # "typing..." on a banner
# Status bar
define font_status_clock    = font_inter_semibold         # the small clock
define font_battery_percent = font_inter_medium           # the battery percentage
# Picture viewer
define font_wallpaper_button = font_inter_semibold        # the "Set as home wallpaper" button


##############################################################################
# SOUNDS
# Keep each path exactly as it is written, starting from the game folder.
##############################################################################

define sound_notification = "audio/incomingmessage.mp3"       # a new message banner appears
define sound_typing       = "audio/typingnotification.mp3"    # each message arriving in a chat
define sound_unlock       = "audio/lock.mp3"                  # the phone is unlocked with the slider
define sound_speedup      = "audio/speedup.mp3"               # loops while the clock races forward
