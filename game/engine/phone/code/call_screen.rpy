##############################################################################
# call_screen.rpy - THE CALLS: THE LIST, THE CALL SCREENS AND THE CALL PLAYER (engine)
#
# ENGINE FILE: don't edit. An engine update replaces the whole engine folder.
# Settings: writer/settings/ (yours) and engine/phone/settings/ (standard values).
#
# A writer never needs to open this file, but the lines below are worth reading.
#
# WHAT THE PLAYER SEES
#   1. The calls icon on the home screen (the far left one) opens a list of the
#      people Sam can call: everyone who has messaged him, then any phone
#      numbers the story has given him.
#   2. Tapping a name opens the call screen: the name (or UNKNOWN and the
#      number), the avatar (or a plain silhouette) and a green button.
#   3. The green button starts the ring (callingout.mp3; a call that comes in
#      to Sam rings with callingin.mp3). It rings until the story
#      answers (queue_call) or, with no scripted answer, for call_ring_seconds,
#      and then NO ANSWER shows (noanswer.mp3 plays). The red button stops the
#      ringing at once: CALL ENDED.
#   4. While the phone rings, the « and home buttons do nothing. Afterwards « goes
#      back to the list.
#   5. A call that is answered plays like a chat: the same speech bubbles, the
#      same replies and thoughts, under a small avatar and the person's name.
#      When the lines are finished, the player ends the call with the red button.
#
# WHAT THE WRITER USES, in a day file or a chat file
#   $ queue_call("bethany", "bethany_call_label")      Sam can call her now: when he does,
#                                                       it rings, then she answers and the
#                                                       story jumps to that label
#   $ queue_call("bethany", "bethany_call_label", answer_after=8)    the same, but she
#                                                       answers after 8 seconds
#   $ queue_call("+62 1234 5678", "unknown_call")      the same, for a phone number
#   $ add_number("+62 1234 5678")                      puts a number in Sam's list as UNKNOWN
#   $ result = incoming_call("bethany")                the phone rings for Sam. It gives back
#                                                       "answer", "decline" or "missed"
#   $ play_call([ them("..."), me("..."), ... ])       the lines of an answered call, written
#                                                       exactly like a chat (put it at the top
#                                                       of the label queue_call jumps to, or
#                                                       after incoming_call gave "answer")
#   $ reveal_caller("+62 1234 5678", "Bethany", avatar="bethany")
#                                                       Sam has found out who this is: a Save
#                                                       contact button appears on the call screen
#   $ save_contact("+62 1234 5678", "Bethany", avatar="bethany")
#                                                       saves the contact at once, with no button
#   avatar= is a contact id like "bethany" (writer/cast/bethany/bethany_phone/bethany_avatar.png) or the
#   path of a picture.
#
# Where its settings are
#   the words, the ring time, the sounds, the look      core_calls.rpy
#   the pictures                                        engine/phone/images/call_*.png
#   the plain silhouette                                writer/cast/unknown/unknown_avatar.png
##############################################################################

init python:
    # A channel of its own, so the ringing can loop and be stopped on its own.
    renpy.music.register_channel("call", mixer="sfx", loop=True)

# Where a call is: "" (no call), "idle" (the call screen before the green button),
# "ringing", "no_answer", "ended", "incoming", "declined", "missed", "answered" and
# "hangup_ready" (the lines are over; the red button ends the call).
default call_state = ""

# Who the call is with: a contact id like "bethany", or "n:" and a number.
default call_who = ""

# The calls the story has set up: {who: [label, seconds before she answers]}.
default queued_calls = {}

# The phone numbers in Sam's list: [{"number", "name", "avatar", "reveal", "saved"}].
default call_numbers = []

init python:

    # ----- who is who -----

    # "bethany" stays "bethany". A number like "+62 1234 5678" becomes "n:+62 1234 5678".
    def call_norm(who):
        w = str(who)
        if w and (w[0] == "+" or w[0].isdigit()):
            return "n:" + w
        return w

    def call_is_number(cid):
        return str(cid).startswith("n:")

    def call_num_entry(cid):
        if not call_is_number(cid):
            return None
        for e in store.call_numbers:
            if e["number"] == cid[2:]:
                return e
        return None

    # Puts a number in the list (once) and gives back its entry.
    def call_ensure_number(number):
        number = str(number)
        for e in store.call_numbers:
            if e["number"] == number:
                return e
        e = {"number": number, "name": None, "avatar": None, "reveal": None, "saved": False}
        store.call_numbers.append(e)
        return e

    # A clear error when the story names someone who can't be called.
    def call_check_who(who, where):
        cid = call_norm(who)
        if call_is_number(cid):
            call_ensure_number(cid[2:])
            return cid
        # The phone in hand's own contacts (phone_contacts in its phone file), or the
        # standard list for a phone that has none.
        if cid not in phone_contact_ids():
            raise Exception(where + ": '" + str(who) + "' is not in this phone's contacts (" + str(store.phone_owner_now) + "). Use a contact id like \"bethany\", or a phone number like \"+62 1234 5678\".")
        return cid

    # The name on the screen: the contact's name, the saved name, or UNKNOWN.
    def call_name(cid):
        if call_is_number(cid):
            e = call_num_entry(cid)
            if e and e.get("name"):
                return chat_clean(e["name"])
            return store.call_unknown_word
        return contact_display(cid)

    def call_number_text(cid):
        return cid[2:] if call_is_number(cid) else ""

    # The picture to show: the contact's own avatar if the file exists, else the silhouette.
    def call_avatar(cid):
        path = None
        if call_is_number(cid):
            e = call_num_entry(cid)
            a = e.get("avatar") if e else None
            if a:
                path = a if "/" in a else contact_avatar(a)
        else:
            path = contact_avatar(cid)
        if path and renpy.loadable(path):
            return path
        return store.avatar_folder + "/unknown/unknown_avatar.png"

    # Everyone in the calls list: the people who have messaged Sam, then the numbers.
    def call_rows():
        ids = [c[0] for c in message_rows()]
        for e in store.call_numbers:
            ids.append("n:" + e["number"])
        return ids

    # ----- what the writer uses -----

    def add_number(number):
        call_ensure_number(number)

    def queue_call(who, label, answer_after=None):
        cid = call_check_who(who, "queue_call")
        if not renpy.has_label(label):
            raise Exception("queue_call: there is no label called '" + str(label) + "'.")
        if answer_after is not None and (isinstance(answer_after, bool) or not isinstance(answer_after, (int, float))):
            raise Exception("queue_call: answer_after= needs a number of seconds, like answer_after=8.")
        insta_before_story()                # anything left to do on InstaGab comes first
        store.queued_calls[cid] = [label, answer_after]

    def reveal_caller(number, name, avatar=None):
        e = call_ensure_number(number)
        if not e.get("saved"):
            e["reveal"] = {"name": name, "avatar": avatar}

    def save_contact(number, name, avatar=None):
        e = call_ensure_number(number)
        e["name"] = name
        e["avatar"] = avatar
        e["saved"] = True
        e["reveal"] = None

    # The Save contact button.
    def call_save_pressed(cid):
        e = call_num_entry(cid)
        r = e.get("reveal") if e else None
        if r:
            e["name"] = r["name"]
            e["avatar"] = r["avatar"]
            e["saved"] = True
            e["reveal"] = None

    # ----- ringing -----

    def call_stop_ring():
        renpy.music.stop(channel="call")

    def call_start(cid):
        call_stop_ring()
        store.call_who = cid
        store.call_state = "ringing"
        renpy.music.play(store.call_ring_out_sound, channel="call", loop=True)

    # The red button while it rings.
    def call_hangup():
        call_stop_ring()
        store.call_state = "ended"

    # Nobody picked up.
    def call_timeout():
        call_stop_ring()
        store.call_state = "no_answer"
        renpy.play(store.call_no_answer_sound, channel="sound")

    # The story picks up: the ring stops. (The screen then jumps to the call's label.)
    def call_pre_answer(cid):
        call_stop_ring()
        store.queued_calls.pop(cid, None)
        store.call_who = cid
        store.call_state = "answered"

    # How long a scripted call rings before she answers.
    def call_answer_delay(cid):
        q = store.queued_calls.get(cid)
        if q and q[1] is not None:
            return q[1]
        return store.call_answer_seconds

    # A call that comes in. Gives back "answer", "decline" or "missed".
    def incoming_call(who):
        cid = call_check_who(who, "incoming_call")
        insta_before_story()                # anything left to do on InstaGab comes first
        for name in ("phone_homescreen", "phone_lock", "message_list", "call_list", "call_dial"):
            renpy.hide_screen(name)
        store.call_who = cid
        store.call_state = "incoming"
        renpy.music.play(store.call_ring_in_sound, channel="call", loop=True)
        result = renpy.call_screen("call_incoming", cid)
        call_stop_ring()
        if result == "answer":
            store.call_state = "answered"
            return "answer"
        store.call_state = "declined" if result == "decline" else "missed"
        renpy.show_screen("call_incoming", cid)
        renpy.pause(store.call_message_seconds, hard=True)
        renpy.hide_screen("call_incoming")
        store.call_state = ""
        store.call_who = ""
        renpy.show_screen("phone_homescreen")
        return result

    # ----- the lines of an answered call -----

    # How tall the speech bubble window is: shorter while reply buttons show.
    def call_view_height():
        h = store.call_chat_height
        if store.reply_options:
            top = reply_panel_bottom - reply_panel_height(store.reply_options)
            return max(120, min(h, top - reply_window_gap - (50 + store.call_chat_top)))
        return h

    # The lines of a call, written exactly like a chat.
    def play_call(messages):
        cid = store.call_who
        if not cid:
            raise Exception("play_call: no call is going on. Use queue_call(...) first, or incoming_call(...) and answer it.")
        chat_check(messages, "call with " + str(cid))
        history = store.chat_history.setdefault("call:" + cid, [])
        store.phone_messages = []
        store.chat_app = "whatshup"
        store.current_contact = "" if call_is_number(cid) else cid
        store.current_status = ""
        for name in ("phone_homescreen", "phone_lock", "message_list", "call_list", "call_dial", "call_incoming", "phone_overlay", "instagab_dm"):
            renpy.hide_screen(name)
        ig_close_all()
        store.call_state = "answered"
        renpy.show_screen("call_live", cid)
        chat_scroll()
        state = {"left": 0.0, "explicit_typing": False}
        chat_play_lines(messages, state, history)

        # The lines are over: the red button ends the call.
        store.call_state = "hangup_ready"
        renpy.call_screen("call_wait_end")
        store.call_state = ""
        store.call_who = ""
        store.current_contact = ""
        store.phone_messages = []
        renpy.hide_screen("call_live")
        renpy.show_screen("phone_homescreen")

    def call_mmss(seconds):
        seconds = int(max(0, seconds))
        return "%02d:%02d" % (seconds // 60, seconds % 60)

    # A round picture of any square picture: the avatar mask at any size.
    def call_disc(d, color):
        return Transform(im.Scale("engine/phone/images/instagab_avatar_mask.png", d, d), matrixcolor=TintMatrix(color))


##############################################################################
# THE SCREENS
# Everything is measured from the top left corner of the phone's screen, inside
# a box 471 wide and 945 tall (the same box the navigation buttons use).
##############################################################################

# The background of every call screen: a plain colour inside the phone, with the
# status pills, the frame and the status bar over it.
screen call_backdrop():
    add Solid("#000000")
    add AlphaMask(Solid(call_bg_color, xysize=(471, 945)), phone_screen_mask) xalign 1.0 ypos 50
    use phone_pills
    add "phone_frame" xalign 1.0 ypos 50
    use phone_statusbar

# The Save contact button (only while the story has revealed who the caller is).
screen call_save(who, y, xa=0.5):
    $ e = call_num_entry(who)
    if e and e.get("reveal"):
        fixed:
            xalign 1.0
            ypos 50
            xsize 471
            ysize 945
            button:
                xalign xa
                xoffset (0 if xa == 0.5 else -call_header_x)
                ypos y
                padding (call_save_pad, 8)
                background reply_pill(call_save_color, 1.0)
                hover_background reply_pill(call_save_hover_color, 1.0)
                action Function(call_save_pressed, who)
                text call_save_label size call_save_text_size color call_text_color font font_banner_status

# The big picture: the name, the number, the avatar in a ring and the status words.
screen call_face(who, words):
    $ d = call_avatar_size
    $ r = call_avatar_ring
    fixed:
        xalign 1.0
        ypos 50
        xsize 471
        ysize 945
        text call_name(who):
            xalign 0.5
            ypos call_name_y
            yanchor 0.5
            size call_name_size
            color call_text_color
            font font_title
        $ num = call_number_text(who)
        if num:
            text num:
                xalign 0.5
                ypos call_number_y
                yanchor 0.5
                size call_number_size
                color call_muted_color
                font font_banner_status
        fixed:
            xalign 0.5
            ypos call_avatar_y
            xysize (d + 2 * r, d + 2 * r)
            add call_disc(d + 2 * r, call_avatar_ring_color)
            add AlphaMask(Transform(call_avatar(who), fit="cover", xysize=(d, d)), im.Scale("engine/phone/images/instagab_avatar_mask.png", d, d)) pos (r, r)
        text words:
            xalign 0.5
            ypos call_status_y
            yanchor 0.5
            size call_status_size
            color call_muted_color
            font font_banner_status

# The green and red buttons. Leave the green action out for the red button alone.
screen call_buttons(green_action, red_action):
    $ b = call_button_size
    fixed:
        xalign 1.0
        ypos 50
        xsize 471
        ysize 945
        if green_action:
            imagebutton:
                pos (135 - b // 2, call_buttons_y)
                idle Transform("engine/phone/images/call_answer_idle.png", xysize=(b, b))
                hover Transform("engine/phone/images/call_answer_hover.png", xysize=(b, b))
                action green_action
            imagebutton:
                pos (336 - b // 2, call_buttons_y)
                idle Transform("engine/phone/images/call_end_idle.png", xysize=(b, b))
                hover Transform("engine/phone/images/call_end_hover.png", xysize=(b, b))
                action red_action
        else:
            imagebutton:
                pos ((471 - b) // 2, call_buttons_y)
                idle Transform("engine/phone/images/call_end_idle.png", xysize=(b, b))
                hover Transform("engine/phone/images/call_end_hover.png", xysize=(b, b))
                action red_action

# THE LIST of people Sam can call. The rows are the same banners as the Messages
# list, with a green phone on the right.
screen call_list():
    modal True
    zorder 10
    use phone_backdrop

    key "mousedown_4" action NullAction()
    key "mousedown_5" action NullAction()

    $ rows = call_rows()
    $ list_top = banner_top + title_banner_height + title_banner_gap
    $ list_height = messages_list_bottom - list_top

    use title_banner(chat_clean(call_list_title))

    if not rows:
        text call_list_empty:
            xalign 1.0
            xoffset (banner_x - 24)
            ypos (list_top + 30)
            size 20
            color call_muted_color
            font font_banner_status

    viewport:
        id "call_list_vp"
        xfill True
        ypos list_top
        ysize list_height
        mousewheel True
        fixed:
            xfill True
            ysize (max(1, len(rows) * msg_row_gap))
            for i, cid in enumerate(rows):
                $ num = call_number_text(cid)
                use new_banner(call_name(cid), call_avatar(cid), (num if num else call_row_words), (new_banner_dot_color if cid in queued_calls else call_dot_off_color), new_banner_edge_color, False, i * msg_row_gap)
                add Transform("engine/phone/images/call_answer_idle.png", xysize=(46, 46)) xalign 1.0 xoffset (banner_x - 16) ypos (i * msg_row_gap + 17)
                button:
                    xalign 1.0
                    xoffset banner_x
                    ypos (i * msg_row_gap)
                    xsize new_banner_width
                    ysize new_banner_height
                    background None
                    action [SetVariable("call_who", cid), SetVariable("call_state", "idle"), Hide("call_list"), Show("call_dial", who=cid)]

    use scroll_handle("call_list_vp", len(rows) * msg_row_gap > list_height, list_top, list_height)

    use phone_nav([Hide("call_list"), Show("phone_homescreen")], [Hide("call_list"), Show("phone_homescreen")])

# THE CALL SCREEN for a call Sam makes: before the green button, while it rings,
# and after it has ended or nobody answered.
screen call_dial(who):
    modal True
    zorder 10
    use call_backdrop

    $ words = {"ringing": call_status_calling, "no_answer": call_status_no_answer, "ended": call_status_ended}.get(call_state, "")
    use call_face(who, words)
    use call_save(who, call_save_y)

    if call_state == "ringing":
        # The ring stops by itself: the story answers, or nobody does.
        if who in queued_calls:
            timer call_answer_delay(who) action [Function(call_pre_answer, who), Hide("call_dial"), Jump(queued_calls[who][0])]
        else:
            timer call_ring_seconds action Function(call_timeout)
        use call_buttons(None, Function(call_hangup))
        # While it rings, « and home do nothing.
        use phone_nav
    else:
        use call_buttons(Function(call_start, who), [SetVariable("call_state", ""), Hide("call_dial"), Show("call_list")])
        use phone_nav([SetVariable("call_state", ""), Hide("call_dial"), Show("call_list")], [SetVariable("call_state", ""), Hide("call_dial"), Show("phone_homescreen")])

# THE CALL SCREEN for a call that comes in to Sam.
screen call_incoming(who):
    modal True
    zorder 10
    use call_backdrop

    $ words = {"incoming": call_status_incoming, "declined": call_status_declined, "missed": call_status_missed}.get(call_state, "")
    use call_face(who, words)

    if call_state == "incoming":
        timer call_ring_seconds action Return("missed")
        use call_buttons(Return("answer"), Return("decline"))
    use phone_nav

# THE LIVE CALL: a small avatar and the name on top, the speech bubbles under
# them, and the round buttons along the bottom. Only the red button works, and
# only once the lines are over.
screen call_live(who):
    zorder 10
    default secs = 0

    use call_backdrop

    if call_show_timer:
        timer 1.0 repeat True action SetScreenVariable("secs", secs + 1)

    $ view_h = call_view_height()
    $ rsz = call_row_size
    $ can_end = (call_state == "hangup_ready")

    fixed:
        xalign 1.0
        ypos 50
        xsize 471
        ysize 945

        fixed:
            pos (call_header_x, call_header_y)
            xysize (call_small_avatar + 2 * call_avatar_ring, call_small_avatar + 2 * call_avatar_ring)
            add call_disc(call_small_avatar + 2 * call_avatar_ring, call_avatar_ring_color)
            add AlphaMask(Transform(call_avatar(who), fit="cover", xysize=(call_small_avatar, call_small_avatar)), im.Scale("engine/phone/images/instagab_avatar_mask.png", call_small_avatar, call_small_avatar)) pos (call_avatar_ring, call_avatar_ring)
        vbox:
            xpos (call_header_x + call_small_avatar + 2 * call_avatar_ring + 14)
            ypos (call_header_y + 4)
            spacing 2
            text call_name(who) size call_small_name_size color call_text_color font font_title
            if call_show_timer:
                text call_mmss(secs) size call_small_timer_size color call_muted_color font font_banner_status
            else:
                text call_status_answered size call_small_timer_size color call_muted_color font font_banner_status

        add Solid(call_line_color) ypos call_line_y xsize 471 ysize 1

    viewport:
        id "call_vp"
        xalign 1.0
        xoffset chat_xoffset
        ypos (50 + call_chat_top)
        xsize chat_window_width
        ysize view_h
        yadjustment chat_yadj
        yinitial 1.0
        mousewheel True
        vbox:
            xsize chat_window_width
            spacing message_gap
            null height view_h
            for msg in phone_messages:
                if msg.get("kind") == "system":
                    use chat_system_line(msg)
                else:
                    use chat_bubble(msg, is_player(msg.get("from", "")))

    use scroll_handle("call_vp", chat_yadj.range > view_h, 50 + call_chat_top, view_h)

    # The round buttons are hidden while reply buttons show (they sit in the same place).
    if not reply_options:
        fixed:
            xalign 1.0
            ypos 50
            xsize 471
            ysize 945
            # The three look-only buttons sit in the middle of the phone.
            $ row_left = (471 - (3 * rsz + 2 * call_row_gap)) // 2
            use call_round(row_left, call_row_y, rsz, "engine/phone/images/call_icon_speaker.png")
            use call_round(row_left + rsz + call_row_gap, call_row_y, rsz, "engine/phone/images/icon_camera.png")
            use call_round(row_left + 2 * (rsz + call_row_gap), call_row_y, rsz, "engine/phone/images/icon_mic.png")
        # Save contact sits under them, in the middle, while the reply buttons are away.
        use call_save(who, call_save_live_y)

    # The red end button sits in the header, level with the avatar, and stays
    # while the reply buttons show.
    fixed:
        xalign 1.0
        ypos 50
        xsize 471
        ysize 945
        imagebutton:
            pos (call_end_x, call_end_y)
            idle Transform("engine/phone/images/call_end_idle.png", xysize=(rsz, rsz))
            hover Transform("engine/phone/images/call_end_hover.png", xysize=(rsz, rsz))
            action (Return("end") if can_end else NullAction())

    use phone_nav

# A round button that is only for looks: it reacts to the mouse and does nothing.
screen call_round(x, y, dia, picture):
    button:
        pos (x, y)
        xysize (dia, dia)
        padding (0, 0)
        background call_disc(dia, call_row_color)
        hover_background call_disc(dia, call_row_hover_color)
        action NullAction()
        add Transform(picture, fit="contain", xysize=(call_row_icon, call_row_icon), matrixcolor=TintMatrix("#ffffff")) align (0.5, 0.5)

# Draws nothing: play_call waits here until the red button is pressed.
screen call_wait_end():
    zorder -1
    null
