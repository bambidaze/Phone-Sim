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
# To add a font: copy the file into game/engine/phone/fonts/inter/ or game/engine/phone/fonts/roboto/,
# then add one line to part 1.
# To change how something looks: change its line in part 2 to another short
# name.
# InstaGab picks its fonts from part 1 too (core_instagab.rpy).
##############################################################################

# ----- PART 1: THE FONT FILES -----
# Inter files are in game/engine/phone/fonts/inter/, Roboto files are in game/engine/phone/fonts/roboto/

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

    std("font_inter_regular", "engine/phone/fonts/inter/Inter-Regular.ttf")
    std("font_inter_medium", "engine/phone/fonts/inter/Inter-Medium.ttf")
    std("font_inter_semibold", "engine/phone/fonts/inter/Inter-SemiBold.ttf")
    std("font_inter_bold", "engine/phone/fonts/inter/Inter-Bold.ttf")
    std("font_inter_italic", "engine/phone/fonts/inter/Inter-Italic.ttf")
    std("font_inter_display_semibold", "engine/phone/fonts/inter/InterDisplay-SemiBold.ttf")
    std("font_roboto_light", "engine/phone/fonts/roboto/Roboto-Light.ttf")
    std("font_roboto_regular", "engine/phone/fonts/roboto/Roboto-Regular.ttf")

    # ----- PART 2: WHICH FONT EACH KIND OF TEXT USES -----
    # Chats
    std("font_chat", font_inter_regular)  # chat bubbles, and the names above bubbles
    std("font_chat_time", font_inter_medium)  # the time under each bubble
    std("font_system", font_inter_medium)  # grey chat lines, and the label on a thought card
    std("font_thought", font_inter_italic)  # the thought itself
    std("font_reply", font_inter_medium)  # the words on the menu pills (reply buttons)
    # Lock screen and home screen
    std("font_clock", font_roboto_light)  # the big clock
    std("font_date", font_roboto_regular)  # the date under the clock
    std("font_button", font_inter_regular)  # "slide to unlock" and the » on the knob
    std("font_badge", font_inter_bold)  # the number on a red badge
    # Banners and title bars
    std("font_title", font_inter_display_semibold)  # the titles: "Chats", "Gallery", "Wallpapers"
    std("font_new_banner_name", font_inter_semibold)  # the contact's name on a banner
    std("font_banner_status", font_inter_medium)  # ONLINE, OFFLINE, New Message
    std("font_banner_typing", font_inter_italic)  # "typing..." on a banner
    # Status bar
    std("font_status_clock", font_inter_semibold)  # the small clock
    std("font_battery_percent", font_inter_medium)  # the battery percentage
    # Picture viewer
    std("font_wallpaper_button", font_inter_semibold)  # the "Set as home wallpaper" button


    ##############################################################################
    # SOUNDS
    # Keep each path exactly as it is written, starting from the game folder.
    ##############################################################################

    std("sound_notification", "engine/phone/sounds/incomingmessage.mp3")  # a new message banner appears
    std("sound_typing", "engine/phone/sounds/typingnotification.mp3")  # each message arriving in a chat
    std("sound_unlock", "engine/phone/sounds/lock.mp3")  # the phone is unlocked with the slider
    std("sound_speedup", "engine/phone/sounds/speedup.mp3")  # loops while the clock races forward
    std("sound_alarm", "engine/phone/sounds/alarm_clock.mp3")  # Sam's alarm clock
    std("alarm_ring_seconds", 4.0)  # alarm() with no thought: how long it rings
    std("alarm_snooze_seconds", 2.0)  # alarm(..., snooze=True): the short ring before the thought
    std("alarm_fadeout", 0.5)  # how quickly the ringing fades when it stops
