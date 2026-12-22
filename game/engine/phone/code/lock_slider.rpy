##############################################################################
# lock_slider.rpy - THE "SLIDE TO UNLOCK" SLIDER (engine)
#
# ENGINE FILE: don't edit. An engine update replaces the whole engine folder.
# Settings: writer/settings/ (yours) and engine/phone/settings/ (standard values).
#
# A writer never needs to open this file.
#
# What it does in the game: the player drags the knob to the right to unlock
# the phone and reach the home screen. Let go too early and the knob slides
# back. While the clock is racing forward it can't unlock. At the end of the
# written story the lock screen shows the end card (phone_end_card, in
# phone_screens.rpy) until it is tapped, and the slider still works, so the player can go on to
# the Gallery and the wallpapers.
#
# Where its settings are:
#   position, unlock point, words, colours   core_phone.rpy (LOCK SCREEN)
#   font and unlock sound                    core_fonts_and_sounds.rpy
##############################################################################

# True once the written story is over: the lock screen shows the end card.
default phone_at_end = False
default story_over = False      # True once the story has run out (end_of_content): the player is only browsing

# True while a time animation is running. The knob can be dragged, but it
# can't unlock the phone until the animation has finished (see time_lapse.rpy).
default slider_busy = False

init python:
    # Clears the phone screens that may still be up when the story ends, so the
    # lock screen appears on its own.
    def end_of_content_clear_screens():
        for name in ("phone_homescreen", "phone_overlay", "instagab_dm", "message_list", "message_history", "gallery", "wallpapers"):
            renpy.hide_screen(name)

    def lock_slider_released(drags, drop):
        knob = drags[0]
        if store.slider_busy:
            # A time animation is running: put the knob back, don't unlock.
            knob.snap(0, 0, 0.25)
            return
        if knob.x >= lock_slide_unlock_x and phone_needs_code():
            # This phone has a code: the number pad comes up (phone_unlock.rpy).
            knob.snap(0, 0, 0.25)
            renpy.show_screen("phone_keypad", store.phone_owner_now, False)
            renpy.restart_interaction()
            return
        if knob.x >= lock_slide_unlock_x:
            renpy.play(sound_unlock, channel="sound")
            store.phone_at_end = False
            renpy.hide_screen("phone_lock")
            renpy.show_screen("phone_homescreen")
            renpy.restart_interaction()
        else:
            knob.snap(0, 0, 0.25)

screen lock_slider():
    fixed:
        xalign 1.0
        xoffset lock_slider_xoffset
        ypos lock_slider_ypos
        xysize (320, 70)

        # Track. lock_track_panel = True: drawn like the dark panel behind the
        # big clock (same colour, see-through and edge). Otherwise the 320x70
        # pill picture, drawn lock_track_layers times over itself (more layers =
        # more solid) and tinted by lock_track_color (core_phone.rpy).
        if lock_track_panel:
            use text_panel((0, 0, 320, 70), clock_panel_fill_image, clock_panel_edge_image, clock_panel_corner)
        else:
            for _layer in range(max(1, int(lock_track_layers))):
                if lock_track_color:
                    add Transform("engine/phone/images/lock_track.png", matrixcolor=TintMatrix(lock_track_color))
                else:
                    add "engine/phone/images/lock_track.png"

        text chat_clean(slide_to_unlock_text):
            xpos lock_slider_text_x
            xanchor 0.5
            yalign 0.5
            size slider_text_size
            color lock_slider_text_color
            font font_button

        draggroup:
            drag:
                drag_name "lock_knob"
                draggable True
                droppable False
                xpos 0
                ypos 0
                dragged lock_slider_released
                fixed:
                    xysize (70, 70)
                    # Knob (64x64 circle image)
                    add "engine/phone/images/lock_knob.png" align (0.5, 0.5)
                    text "»" size slider_arrow_size color lock_slider_arrow_color font font_button align (0.5, 0.5)