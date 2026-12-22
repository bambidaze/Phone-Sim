##############################################################################
# hints.rpy - THE HINT BOX (engine)
#
# ENGINE FILE: don't edit. An engine update replaces the whole engine folder.
# Settings: writer/settings/ (yours) and engine/phone/settings/ (standard values).
#
# A writer never needs to open this file.
#
# What it does in the game: a small light grey box on the left of the game screen
# (beside the phone) that tells the player what the story is waiting for. It appears
# the moment something is waiting and goes the moment it has been dealt with, with
# nothing to write in the story, because the game already knows what is waiting:
#   - a call coming in (answer it with the green button), or a finished call (end it
#     with the red button)
#   - the dial screen, waiting for the green button
#   - a locked phone with a code: first "slide to unlock", then (number pad open) the code to type
#   - reply buttons on screen, waiting for a pick
#   - a picture, a video or the end of a chat, waiting for a click
#   - a phone call coming in, waiting for Sam to answer it with the green button
#   - a call whose lines are finished, waiting for Sam to end it with the red button
#   - an InstaGab scene that is over and waiting for a tap to go on
#   - a scripted InstaGab scene waiting for Sam to tap the InstaGab icon
#   - a comments page that is open with a comment menu Sam has not opened yet
#   - a friend request waiting for an answer
#   - an InstaGab DM waiting to be opened
#   - a WhatsHup message waiting to be opened
#   - a call the story has queued (queue_call), waiting for Sam to make it
#   - the end card at the end of the written story
# If more than one is waiting, the box shows the first of them, in the order above.
#
# FREE ROAM. When nothing is waiting, the box can show a line of your own, for the
# parts of the story where the player is free to wander round the phone:
#     $ set_free_roam_hint("Have a look around the phone.")     show this line
#     $ clear_free_roam_hint()                                  take it away again
# ONE STEP AT A TIME: give a list of steps instead of one line. The box shows the
# first step, and moves on by itself once the player reaches the screen that step
# asks for:
#     $ set_free_roam_hint([
#         hint_step("Open InstaGab.", screen="instagab_feed"),
#         hint_step("Tap your avatar at the top.", screen="instagab_profile", who="sam"),
#         hint_step("Tap Followers.", screen="instagab_follows", which="followers"),
#         hint_step("Have a look around."),       a step with no screen stays until the end
#     ])
# browse_phone(..., hint=[...]) takes the same list, and adds "Then press ..." at the end.
# Anything the story is waiting for always comes before it. With no line set, the box
# stays hidden when nothing is waiting.
#
# Where its settings are: core_phone.rpy (section HINT BOX): the words, colours,
# position, and an on/off switch.
##############################################################################

# The writer's free-roam line (saved with the game). Empty = none. A list = steps.
default hint_free_roam = ""
default hint_step_at = 0        # which step of a list the player is on

init python:

    # THE STORY LINES for free roam (see the top of this file).
    def set_free_roam_hint(text):
        if isinstance(text, (list, tuple)):
            store.hint_free_roam = [hint_step(s) if isinstance(s, str) else s for s in text]
        else:
            store.hint_free_roam = str(text)
        store.hint_step_at = 0

    def clear_free_roam_hint():
        store.hint_free_roam = ""
        store.hint_step_at = 0

    # One step of a step-by-step hint (see the top of this file). screen= is the
    # screen that shows the step is done; any other words must match that screen's
    # own values (who="tammy", which="following"...). who= on a profile also matches
    # the phone owner's own page.
    def hint_step(text, screen=None, **match):
        return {"text": text, "screen": screen, "match": match}

    def hint_step_done(step):
        if not step.get("screen"):
            return False
        scr = renpy.get_screen(step["screen"])
        if scr is None:
            return False
        scope = getattr(scr, "scope", None) or {}
        for k, v in step.get("match", {}).items():
            have = scope.get(k)
            if k == "who" and have is None:
                have = ig_me()
            if have != v:
                return False
        return True

    # The free-roam words now. For a list of steps, the first step not done yet.
    def hint_free_roam_text():
        h = store.hint_free_roam
        if not isinstance(h, (list, tuple)):
            return h
        if not h:
            return ""
        i = store.hint_step_at
        while i < len(h) - 1 and hint_step_done(h[i]):
            i += 1
        if i != store.hint_step_at:
            store.hint_step_at = i
        return h[min(i, len(h) - 1)]["text"]

    # The words the box should show right now, or None for no box. The checks run in the
    # order of the list at the top of this file; the first one that is true wins.
    def hint_current():
        if not hint_enabled:
            return None

        # Not over the full-screen name screens at the start of the game.
        for name in counters_table_hide_on:
            if renpy.get_screen(name):
                return None

        try:
            # A. A call is coming in: the green button answers it.
            if getattr(store, "call_state", "") == "incoming":
                return chat_clean(hint_answer_text)

            # B. A call's lines are finished: the red button ends it.
            if getattr(store, "call_state", "") == "hangup_ready":
                return chat_clean(hint_hangup_text)

            # C. Sam is on the dial screen: the green button makes the call.
            if getattr(store, "call_state", "") == "idle":
                return chat_clean(hint_dial_text)

            # C2. A locked phone with a code is in hand (phone_unlock.rpy). The
            # next step: slide the lock screen; then, with the number pad open,
            # type in the code (the hint shows it).
            if renpy.get_screen("phone_lock") and phone_needs_code():
                owner = store.phone_owner_now
                if renpy.get_screen("phone_keypad"):
                    return chat_clean(hint_code_text) % (chat_clean(speaker_name(owner)), str(phones[owner].get("lock_code")))
                return chat_clean(hint_slide_text) % chat_clean(speaker_name(owner))

            # D. Reply buttons are on screen: pick one.
            if store.reply_options:
                return chat_clean(hint_reply_text)

            # E. A picture, a video or the end of a chat is waiting for a click.
            if renpy.get_screen("wait_for_click"):
                return chat_clean(hint_continue_text)

            # 0. An InstaGab scene is over and the page is waiting for a tap to go on.
            if store.ig_tap_wait:
                return chat_clean(hint_continue_text)

            # 1. A scripted InstaGab scene is waiting for Sam to tap the icon.
            if store.ig_scene_waiting:
                return chat_text(store.ig_scene_hint) if store.ig_scene_hint else chat_clean(hint_instagab_text)

            # 1b. A scripted scene is waiting for Sam to comment, and the writer gave it a hint.
            if store.ig_browsing and store.ig_scene_hint:
                return chat_text(store.ig_scene_hint)

            # 1c. A comments page is open and Sam has a comment menu he has not opened yet
            # (the pills show only after he taps "Add a comment..."). While the insta_ lines
            # are waiting (insta_helpers.rpy) they give the step themselves.
            view = store.ig_comments_view
            if view and not store.insta_hinting and not store.ig_pills_open and ig_comment_now(view[0], view[1]):
                return chat_clean(hint_comment_text)

            # 2. A friend request is waiting for an answer.
            for p in ig_pending_rows():
                if p["kind"] == "follow_request":
                    return chat_clean(hint_request_text)

            # 3. An InstaGab DM is waiting to be opened.
            if store.waiting_dms:
                return chat_clean(hint_dm_text) % contact_display(list(store.waiting_dms)[0])

            # 4. A WhatsHup message is waiting to be opened.
            if store.waiting_chats:
                first = list(store.waiting_chats)[0]
                if chat_is_out(first):
                    return chat_clean(hint_message_out_text) % contact_display(first)
                return chat_clean(hint_message_text) % contact_display(first)

            # 4b. A call the story queued is waiting for Sam to make it.
            queued = getattr(store, "queued_calls", {})
            if queued:
                return chat_clean(hint_queued_call_text) % call_name(list(queued)[0])

            # 4c. The end of the written story: the end card is waiting for a tap.
            if getattr(store, "phone_at_end", False):
                return chat_clean(hint_end_text)

            # 5. Nothing is waiting: the writer's free-roam line, if there is one.
            roam = hint_free_roam_text()
            if roam:
                return chat_text(roam)

            # 6. The clock is moving on by itself: nothing to tap.
            if renpy.get_screen("time_lapse_dim"):
                return chat_clean(hint_time_text)

            # 7. Nothing else: the box never goes empty. A tap moves the story on.
            return chat_clean(hint_default_text)
        except Exception as e:
            # A hint is only a help: never let it stop the game, and never leave the box empty.
            renpy.write_log("hint_current: %r", e)
            return chat_clean(hint_default_text)

init 1 python:
    config.overlay_screens.append("phone_hint")

# THE HINT BOX: light grey, black words, on the left of the game screen, above the counters
# table. Its look and place are in core_phone.rpy (section HINT BOX).
screen phone_hint():
    zorder 490
    $ hint = hint_current()
    if hint:
        frame:
            pos hint_pos
            xmaximum hint_width
            padding hint_padding
            background Transform(Frame("new_banner_fill", 20, 20, 20, 20), matrixcolor=TintMatrix(hint_box_color), alpha=hint_box_alpha)
            text (chat_clean(hint_prefix) + hint):
                size hint_size
                color hint_text_color
                font hint_font
