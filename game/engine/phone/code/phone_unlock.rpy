##############################################################################
# phone_unlock.rpy - PICKING UP ANOTHER PHONE (engine)
#
# ENGINE FILE: don't edit. An engine update replaces the whole engine folder.
# Settings: writer/settings/ (yours) and engine/phone/settings/ (standard values).
#
# A writer never needs to open this file. The settings (words, sizes,
# colours) are in core_phone.rpy, section PICKING UP ANOTHER PHONE.
#
# CHEAT SHEET FOR WRITERS: the story lines for someone else's phone
#   $ borrow_phone("emma")
#         Sam picks up Emma's phone. Her lock screen shows, with her look.
#         A chat that plays now plays on her phone, and when it ends her phone
#         stays in his hand.
#   $ unlock_phone("emma")
#         The story waits while the player opens her phone: they slide the
#         lock screen, the number pad comes up, and they type her code in
#         themselves. The hint box (top left) shows the code (lock_code in
#         phone_emma.rpy). A wrong code clears the dots; Cancel goes back to
#         the lock screen. A phone with no code just opens.
#   $ unlock_phone("emma", auto=True)
#         The same, but the code types itself in, one digit at a time, with no
#         slide (for a moment the player shouldn't have to do it themselves).
#   $ browse_phone("Put the phone down")
#         The player looks around freely: Messages, Gallery, Calls. A button
#         with these words, beside the phone, ends it.
#   $ put_phone_down()
#         Back to the player's own phone (its lock screen). Nothing on either
#         phone is lost or mixed.
#   $ become("emma")     and later    $ become("sam")
#         Whose eyes the player sees through. Thoughts (think, phone_think)
#         are labelled with this person's name.
#
# While someone else's phone is in hand:
#   - Reading one of its unopened chats adds 1 to <person>_snooping (for Sam:
#     sam_snooping, writer_counters.rpy), once each time the phone is picked up.
#   - A picture or video shows a "Save to my phone" button: it copies it into
#     the gallery of the person looking. The original stays where it was.
#   - Its own ringtone and message sound play (its phone file).
#
# A waiting chat tapped while browsing plays its label. To come back to
# browsing afterwards, end that label with a jump to a label that calls
# browse_phone again.
##############################################################################

# THE NUMBER PAD. auto=True: unlock_phone types the code itself, one digit at a
# time, then the phone opens. auto=False: the player types it (after sliding
# the lock screen); a wrong code clears the dots and says so.
screen phone_keypad(owner, auto=False):
    modal True
    zorder 60

    default typed = ""
    default wrong = False
    $ code = str(phones[owner].get("lock_code") or "")

    add AlphaMask(Solid(keypad_dim_color, xysize=(471, 945)), phone_screen_mask):
        xalign 1.0
        ypos 50

    vbox:
        xalign 1.0
        xoffset chat_xoffset
        xsize chat_window_width
        ypos keypad_top
        spacing 26

        text chat_clean(keypad_wrong_text if wrong else keypad_title_text):
            xalign 0.5
            size keypad_text_size - 8
            color keypad_text_color
            font font_system

        # One dot for each digit of the code: filled once typed.
        hbox:
            xalign 0.5
            spacing 18
            for i in range(len(code)):
                add Transform("engine/phone/images/lock_knob.png", xysize=(22, 22), alpha=(1.0 if i < len(typed) else 0.3))

        null height 10

        # The keys: 1 to 9, then Cancel, 0, Delete.
        $ keys = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "cancel", "0", "delete"]
        grid 3 4:
            xalign 0.5
            spacing keypad_key_gap
            for k in keys:
                if k in ("cancel", "delete"):
                    if auto:
                        null width keypad_key_size height keypad_key_size
                    else:
                        textbutton chat_clean(keypad_cancel_text if k == "cancel" else keypad_delete_text):
                            xysize (keypad_key_size, keypad_key_size)
                            text_xalign 0.5
                            text_yalign 0.5
                            text_size keypad_text_size - 18
                            text_color keypad_text_color
                            text_font font_button
                            background None
                            action (Hide("phone_keypad") if k == "cancel" else SetScreenVariable("typed", typed[:-1]))
                else:
                    button:
                        xysize (keypad_key_size, keypad_key_size)
                        padding (0, 0)
                        background Transform("engine/phone/images/lock_knob.png", xysize=(keypad_key_size, keypad_key_size), alpha=keypad_key_alpha)
                        hover_background Transform("engine/phone/images/lock_knob.png", xysize=(keypad_key_size, keypad_key_size), alpha=min(1.0, keypad_key_alpha + 0.25))
                        sensitive (not auto)
                        action If(len(typed) < len(code), [SetScreenVariable("typed", typed + k), SetScreenVariable("wrong", False)], NullAction())
                        text k:
                            align (0.5, 0.5)
                            size keypad_text_size
                            color keypad_text_color
                            font font_button

    if auto:
        # unlock_phone: one digit at a time, then the phone opens.
        timer keypad_auto_speed repeat True action If(len(typed) < len(code), SetScreenVariable("typed", typed + code[len(typed):len(typed) + 1]), [Function(phone_unlock_done, owner), Return(True)])
    elif code and len(typed) == len(code):
        # The player has typed the whole code: right opens the phone, wrong starts again.
        timer 0.3 action If(typed == code, Function(phone_unlock_done, owner), [SetScreenVariable("typed", ""), SetScreenVariable("wrong", True)])

# unlock_phone waits on this until the phone in hand has been opened. It has
# nothing to show: the lock screen and the number pad under it stay usable.
screen phone_unlock_wait(owner):
    timer 0.1 repeat True action If(not phone_needs_code(owner), Return(True))

# THE BUTTON THAT ENDS browse_phone. It sits beside the phone; while it shows,
# the phone can be used freely.
screen phone_browse_done(button_text):
    zorder 70

    button:
        xpos browse_button_xpos
        ypos browse_button_ypos
        xanchor 0.5
        yanchor 0.5
        padding (40, 22)
        background Fixed(
            Transform(Frame("new_banner_fill", 20, 20, 20, 20), matrixcolor=TintMatrix(thought_bar_color), alpha=thought_card_alpha),
            Transform(Frame("new_banner_edge", 20, 20, 20, 20), matrixcolor=TintMatrix(thought_edge_color), alpha=thought_edge_alpha))
        hover_background Fixed(
            Transform(Frame("new_banner_fill", 20, 20, 20, 20), matrixcolor=TintMatrix(thought_edge_color), alpha=thought_card_alpha),
            Transform(Frame("new_banner_edge", 20, 20, 20, 20), matrixcolor=TintMatrix(thought_edge_color), alpha=thought_edge_alpha))
        action Return(True)
        text chat_clean(fill_names(button_text)):
            size browse_button_size
            color thought_text_color
            font font_button
