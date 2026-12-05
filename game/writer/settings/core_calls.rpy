##############################################################################
# core_calls.rpy - THE CALLS (settings)
#
#   CALLS WORDING     every word on the calls list and the call screens
#   RING AND SOUNDS   how long a call rings, and the two sound files
#   CALL SCREEN LOOK  colours and sizes
#
# The calls icon on the home screen (the far left one) opens a list of the
# people Sam can call. Tapping a name opens the call screen, and the green
# button starts the call. The engine is in game/phone/call_screen.rpy, and the
# lines a writer uses are listed at the top of that file.
##############################################################################


##############################################################################
# CALLS WORDING
##############################################################################

define call_list_title      = "Calls"                   # the title bar of the list
define call_list_empty      = "No one to call yet."     # shown when the list is empty
define call_row_words       = "Mobile"                  # the small words under a name in the list (a number shows instead when there is one)
define call_unknown_word    = "UNKNOWN"                 # the name of a caller the player does not know yet

define call_status_calling   = "CALLING..."             # while the phone rings (a call Sam makes)
define call_status_no_answer = "NO ANSWER"              # when nobody picks up
define call_status_ended     = "CALL ENDED"             # after the red button
define call_status_answered  = "CONNECTED"              # the small words in a live call
define call_status_incoming  = "INCOMING CALL"          # while the phone rings (a call Sam receives)
define call_status_missed    = "MISSED CALL"            # an incoming call nobody answered
define call_status_declined  = "CALL DECLINED"          # an incoming call Sam turned down

define call_save_label       = "Save contact"           # the button that saves an unknown caller
define call_saved_label      = "Saved"                  # what it says once saved


##############################################################################
# RING AND SOUNDS
##############################################################################

define call_ring_seconds     = 10     # how long a call rings with nobody picking up, in seconds
define call_answer_seconds   = 5      # how long a call rings before a scripted answer picks up (queue_call can set its own)
define call_message_seconds  = 2      # how long "MISSED CALL" or "CALL DECLINED" stays before the phone goes back to the home screen
define call_show_timer       = True   # True: a live call shows how long it has lasted (00:23)

define call_ring_out_sound   = "audio/callingout.mp3"  # loops while Sam's call rings
define call_ring_in_sound    = "audio/callingin.mp3"   # loops while a call comes in to Sam
define call_no_answer_sound  = "audio/noanswer.mp3"    # plays once when nobody picks up


##############################################################################
# CALL SCREEN LOOK
# Everything is measured from the top left corner of the phone's screen.
##############################################################################

define call_bg_color         = "#000000"    # the background of every call screen
define call_text_color       = "#ffffff"    # names and big words
define call_muted_color      = "#b9cfca"    # the number, the timer and other small words
define call_dot_off_color    = "#d94040"    # the dot in the Calls list for someone who can't be called right now (green shows when a call is waiting)

# The big screen (before and after a call, and while it rings)
define call_name_y           = 120
define call_name_size        = 38
define call_number_y         = 172
define call_number_size      = 22
define call_avatar_size      = 210
define call_avatar_y         = 240
define call_avatar_ring      = 4
define call_avatar_ring_color = "#5fb7a6"
define call_status_y         = 490
define call_status_size      = 26
define call_save_y           = 598        # the Save contact button
define call_buttons_y        = 700        # the green and red buttons
define call_button_size      = 84

# The live call (small avatar on top, speech bubbles under it)
define call_small_avatar     = 64
define call_header_x         = 54        # the avatar's left edge (the same place as the chat banner's picture)
define call_header_y         = 66
define call_small_name_size  = 26
define call_small_timer_size = 18
define call_line_y           = 150
define call_line_color       = "#3d5f59"
define call_chat_top         = 165        # where the speech bubbles start
define call_chat_height      = 565        # how tall their window is
define call_row_y            = 778        # the three round buttons along the bottom
define call_row_size         = 64
define call_row_icon         = 28
define call_row_color        = "#2c4a45"
define call_row_hover_color  = "#3d6a62"
define call_row_gap          = 28         # the space between the three round buttons (they sit in the middle)
define call_end_x            = 359        # the red end button: its left edge (its right edge lines up with the chat banner)
define call_end_y            = 70         # the red end button: its top, level with the avatar
define call_save_live_y      = 732        # the Save contact button during a call, under the round buttons

# The Save contact button
define call_save_color       = "#2c4a45"
define call_save_hover_color = "#3d6a62"
define call_save_text_size   = 20
define call_save_pad         = 16
