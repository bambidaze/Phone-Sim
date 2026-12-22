##############################################################################
# core_calls.rpy - THE CALLS (settings)
#
#   CALLS WORDING     every word on the calls list and the call screens
#   RING AND SOUNDS   how long a call rings, and the two sound files
#   CALL SCREEN LOOK  colours and sizes
#
# The calls icon on the home screen (the far left one) opens a list of the
# people Sam can call. Tapping a name opens the call screen, and the green
# button starts the call. The engine is in game/engine/phone/code/call_screen.rpy, and the
# lines a writer uses are listed at the top of that file.
##############################################################################


##############################################################################
# CALLS WORDING
##############################################################################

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

    std("call_list_title", "Calls")  # the title bar of the list
    std("call_list_empty", "No one to call yet.")  # shown when the list is empty
    std("call_row_words", "Mobile")  # the small words under a name in the list (a number shows instead when there is one)
    std("call_unknown_word", "UNKNOWN")  # the name of a caller the player does not know yet

    std("call_status_calling", "CALLING...")  # while the phone rings (a call Sam makes)
    std("call_status_no_answer", "NO ANSWER")  # when nobody picks up
    std("call_status_ended", "CALL ENDED")  # after the red button
    std("call_status_answered", "CONNECTED")  # the small words in a live call
    std("call_status_incoming", "INCOMING CALL")  # while the phone rings (a call Sam receives)
    std("call_status_missed", "MISSED CALL")  # an incoming call nobody answered
    std("call_status_declined", "CALL DECLINED")  # an incoming call Sam turned down

    std("call_save_label", "Save contact")  # the button that saves an unknown caller
    std("call_saved_label", "Saved")  # what it says once saved


    ##############################################################################
    # RING AND SOUNDS
    ##############################################################################

    std("call_ring_seconds", 10)  # how long a call rings with nobody picking up, in seconds
    std("call_answer_seconds", 5)  # how long a call rings before a scripted answer picks up (queue_call can set its own)
    std("call_message_seconds", 2)  # how long "MISSED CALL" or "CALL DECLINED" stays before the phone goes back to the home screen
    std("call_show_timer", True)  # True: a live call shows how long it has lasted (00:23)

    std("call_ring_out_sound", "engine/phone/sounds/callingout.mp3")  # loops while Sam's call rings
    std("call_ring_in_sound", "engine/phone/sounds/callingin.mp3")  # loops while a call comes in to Sam
    std("call_no_answer_sound", "engine/phone/sounds/noanswer.mp3")  # plays once when nobody picks up


    ##############################################################################
    # CALL SCREEN LOOK
    # Everything is measured from the top left corner of the phone's screen.
    ##############################################################################

    std("call_bg_color", "#000000")  # the background of every call screen
    std("call_text_color", "#ffffff")  # names and big words
    std("call_muted_color", "#b9cfca")  # the number, the timer and other small words
    std("call_dot_off_color", "#d94040")  # the dot in the Calls list for someone who can't be called right now (green shows when a call is waiting)

    # The big screen (before and after a call, and while it rings)
    std("call_name_y", 120)
    std("call_name_size", 38)
    std("call_number_y", 172)
    std("call_number_size", 22)
    std("call_avatar_size", 210)
    std("call_avatar_y", 240)
    std("call_avatar_ring", 4)
    std("call_avatar_ring_color", "#5fb7a6")
    std("call_status_y", 490)
    std("call_status_size", 26)
    std("call_save_y", 598)  # the Save contact button
    std("call_buttons_y", 700)  # the green and red buttons
    std("call_button_size", 84)

    # The live call (small avatar on top, speech bubbles under it)
    std("call_small_avatar", 64)
    std("call_header_x", 54)  # the avatar's left edge (the same place as the chat banner's picture)
    std("call_header_y", 66)
    std("call_small_name_size", 26)
    std("call_small_timer_size", 18)
    std("call_line_y", 150)
    std("call_line_color", "#3d5f59")
    std("call_chat_top", 165)  # where the speech bubbles start
    std("call_chat_height", 565)  # how tall their window is
    std("call_row_y", 778)  # the three round buttons along the bottom
    std("call_row_size", 64)
    std("call_row_icon", 28)
    std("call_row_color", "#2c4a45")
    std("call_row_hover_color", "#3d6a62")
    std("call_row_gap", 28)  # the space between the three round buttons (they sit in the middle)
    std("call_end_x", 359)  # the red end button: its left edge (its right edge lines up with the chat banner)
    std("call_end_y", 70)  # the red end button: its top, level with the avatar
    std("call_save_live_y", 732)  # the Save contact button during a call, under the round buttons

    # The Save contact button
    std("call_save_color", "#2c4a45")
    std("call_save_hover_color", "#3d6a62")
    std("call_save_text_size", 20)
    std("call_save_pad", 16)
