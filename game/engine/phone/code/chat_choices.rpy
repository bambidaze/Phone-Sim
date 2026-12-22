##############################################################################
# chat_choices.rpy - REPLY BUTTONS INSIDE A CHAT (engine)
#
# ENGINE FILE: don't edit. An engine update replaces the whole engine folder.
# Settings: writer/settings/ (yours) and engine/phone/settings/ (standard values).
#
# A writer never needs to open this file, but the cheat sheet below is worth
# reading.
#
# WHAT THE PLAYER SEES
# Where the chat reaches a choice, the typing bar at the bottom is replaced
# by 2 to 4 reply buttons. The player taps one (or presses the number key),
# and that reply is sent as the player's own bubble. The chat then carries
# on with whatever that reply leads to, and every path joins up again after.
#
# HOW A WRITER WRITES ONE (inside play_chat, like any other line)
#
#   choice([
#       option("Ha, nice one!"),
#       option("Not sure about that, to be honest.", then=[
#           them("Oh. Okay."),
#           think("That came out wrong."),
#       ]),
#       option("Careful, she's pretty.", value="careful"),
#   ]),
#   them("Anyway... see you tonight."),      <- everyone carries on from here
#
#   option("the words the player sends")      the reply. It is sent exactly as written.
#   then=[ ... ]                              lines that play after THIS reply only
#                                             (any chat lines, even another choice)
#   value="careful"                           a name for this reply, remembered below
#   label="Be careful"                        short words for the button (see below)
#   send=me_pic("selfie_1", "Look!")          send a picture or video instead of words
#   time="19:30" and the other extras         work as they do on me(...)
#   silent=True                               the player sends NOTHING (a "say nothing" button):
#                                             option("Say nothing.", label="Say nothing", silent=True)
#
# REMEMBERING WHAT THE PLAYER CHOSE
#   choice([...], save="outfit"),             stores the chosen reply's value in
#                                             the variable  outfit  (put
#                                             default outfit = ""  in your story first)
#   The variable last_choice always holds the value of the most recent choice.
#   A reply with no value= is remembered as its number: 1, 2, 3 or 4.
#
# CHANGING THE COUNTERS WHEN THE PLAYER CHOOSES (see counters.rpy)
#   option("The first one.", change={"emma_to_sam": 1, "tammy_to_sam": 1}),
#   change={...}   the counters this reply moves, and by how much (+ or -)
#   choice([...], remember="day1_outfit"),
#                  keeps what the player chose under this name, for good, so a
#                  later day can ask:  remembered_choice("day1_outfit")
#
# PILLS ON THE LOCK SCREEN OR HOME SCREEN, for a decision in the day file (on
# the phone, never outside it). The same buttons show; nothing is sent. It gives
# back the value:
#   $ pick = phone_choice([
#         ("Unlock it", "unlock", {"sam_corruption": 1}),
#         ("Put it back", "leave", {"sam_loyalty": 1}),
#     ], remember="emma_phone_pickup")
#   if pick == "unlock":
#       ...
#   Each line: (the words on the button, its value, the counters it moves). The
#   counters are optional. remember= keeps it for later days, like a chat choice.
#
# THE LOOK of the buttons, and whether they show the whole reply, its first
# few words, or a separate short label, is set in core_chats.rpy (section
# REPLY BUTTONS).
##############################################################################

# The labels of the buttons showing right now (None when there is no choice).
default reply_options = None

# The value of the reply the player chose last (see "REMEMBERING" above).
default last_choice = None

init python:
    import math

    # ----- the lines the writer uses -----

    def option(text=None, then=None, label=None, value=None, send=None, change=None, silent=False, **kw):
        return {"kind": "option", "text": text, "then": then if then is not None else [],
                "label": label, "value": value, "send": send, "change": change, "silent": silent, "extra": kw}

    def choice(options, save=None, remember=None, **kw):
        numbered = []
        if isinstance(options, (list, tuple)):
            for number, o in enumerate(options, 1):
                if isinstance(o, dict) and o.get("kind") == "option":
                    o = dict(o)
                    if o.get("value") is None:
                        o["value"] = number
                numbered.append(o)
        else:
            numbered = options
        d = {"kind": "choice", "options": numbered, "save": save, "remember": remember}
        d.update(kw)
        return d

    # ----- the check, with plain-English errors (called from chat_check) -----

    def chat_check_choice(msg, chat_name, path, number, where):
        options = msg.get("options")
        if not isinstance(options, list) or not (2 <= len(options) <= reply_max_options):
            raise Exception(where + " is a choice, which needs between 2 and %d replies, each written as option(\"words\"), inside [ ]." % reply_max_options)

        remember = msg.get("remember")
        if remember is not None and (not isinstance(remember, str) or not remember):
            raise Exception(where + " has remember= but it is not a name in quotes, like remember=\"day1_outfit\".")

        save = msg.get("save")
        if save and not hasattr(store, save):
            raise Exception(where + " says save=\"%s\", but there is no variable called %s. Add this line to your story files:  default %s = \"\"" % (save, save, save))

        for n, o in enumerate(options, 1):
            here = "%s, reply %d" % (where, n)
            if not (isinstance(o, dict) and o.get("kind") == "option"):
                raise Exception(here + " is not a reply. Each one must look like option(\"your words\") and end with a comma.")

            send = o.get("send")
            if send is None:
                if not o.get("text"):
                    raise Exception(here + " has no words. Write what the player sends, like option(\"Okay.\").")
            else:
                if not isinstance(send, dict) or not (send.get("text") or send.get("image") or send.get("video")):
                    raise Exception(here + " has send= but it is not a message. Use send=me_pic(\"name\") or send=me_video(\"name\").")

            change = o.get("change")
            if change is not None:
                if not isinstance(change, dict):
                    raise Exception(here + " has change= but it is not written as { }. Example: change={\"emma_to_sam\": 1}")
                counters_check_changes(change, here)

            then = o.get("then")
            if not isinstance(then, list):
                raise Exception(here + " has then= but it is not a list. Write it as then=[ ... ] with each line ending in a comma.")
            chat_check(then, chat_name, "%s, message %d, reply %d" % (path, number, n))

    # ----- what a button says -----

    # The words on a reply's button, made from the reply and the
    # reply_button_style setting (core_chats.rpy).
    def reply_label(o):
        full = o.get("text") or ""
        send = o.get("send")
        if not full and send:
            full = send.get("text") or (reply_video_text if send.get("video") else reply_picture_text)

        text = full
        if reply_button_style in ("trimmed", "label"):
            words = full.split()
            if o.get("label") and reply_button_style == "label":
                text = o["label"]
            elif len(words) > reply_trim_words:
                text = " ".join(words[:reply_trim_words]).rstrip(",;:.-!?") + "..."
        return chat_text(text)

    # ----- room for the buttons -----

    # How tall the menu pills come out, so the chat window can shrink to make
    # room for them. Each pill's words are measured to find how many lines they
    # wrap to. If a text can't be measured, reply_chars_per_line is used instead.
    def reply_panel_height(labels):
        room = max(1, reply_button_width - 2 * reply_button_pad_x)
        total = 0
        for label in labels:
            size = measure_text(label, font_reply, reply_text_size)
            if size:
                lines = max(1, int(math.ceil(size[0] / float(room))))
            else:
                lines = max(1, int(math.ceil(len(label) / float(reply_chars_per_line))))
            total += lines * reply_line_height + 2 * reply_button_pad_y
        return total + reply_button_gap * (len(labels) - 1)

    # One menu pill, in one colour (core_chats.rpy, REPLY BUTTONS). Each button
    # uses two: an outer one in the border colour, and an inner one in the body
    # colour, smaller by the border width.
    def reply_pill(color, alpha):
        c = reply_pill_corner
        return Transform(Frame(reply_pill_image, c, c, c, c), matrixcolor=TintMatrix(color), alpha=alpha)

    # The colours of the reply buttons: the WhatsHup ones (core_chats.rpy), or
    # the cream and gold ones inside an InstaGab DM (core_instagab.rpy).
    def reply_look():
        if store.chat_app == "instagab":
            return {"text": ig_dm_reply_text_color, "hover_text": ig_dm_reply_hover_text_color,
                    "body": ig_dm_reply_body_color, "body_alpha": ig_dm_reply_body_alpha,
                    "border": ig_dm_reply_border_color, "border_alpha": ig_dm_reply_border_alpha,
                    "hbody": ig_dm_reply_hover_body_color, "hbody_alpha": ig_dm_reply_hover_body_alpha,
                    "hborder": ig_dm_reply_hover_border_color, "hborder_alpha": ig_dm_reply_hover_border_alpha}
        return {"text": reply_text_color, "hover_text": reply_hover_text_color,
                "body": reply_body_color, "body_alpha": reply_body_alpha,
                "border": reply_border_color, "border_alpha": reply_border_alpha,
                "hbody": reply_hover_body_color, "hbody_alpha": reply_hover_body_alpha,
                "hborder": reply_hover_border_color, "hborder_alpha": reply_hover_border_alpha}

    def chat_choosing(vp_id):
        return bool(store.reply_options) and vp_id == "chat_vp"

    # How tall the live chat window is: shorter while buttons show.
    def chat_visible_height(vp_id, height):
        if not chat_choosing(vp_id):
            return height
        top = reply_panel_bottom - reply_panel_height(store.reply_options)
        return max(120, min(height, top - reply_window_gap - chat_top()))

    # ----- pills outside a chat -----

    def phone_choice(options, remember=None):
        if not isinstance(options, (list, tuple)) or not (2 <= len(options) <= reply_max_options):
            raise Exception("phone_choice needs between 2 and %d buttons, each written as (\"words\", \"value\") inside [ ]." % reply_max_options)
        for n, o in enumerate(options, 1):
            if not isinstance(o, (list, tuple)) or len(o) not in (2, 3) or not o[0]:
                raise Exception("phone_choice, button %d: write it as (\"the words\", \"its value\") or (\"the words\", \"its value\", {\"counter\": 1})." % n)
            if len(o) == 3 and o[2]:
                counters_check_changes(o[2], "phone_choice, button %d" % n)
        labels = [chat_text(o[0]) for o in options]
        # On the lock screen the pills sit just above the slider, and the slider
        # can't unlock the phone while they show.
        on_lock = bool(renpy.get_screen("phone_lock"))
        bottom = (lock_slider_ypos - 14) if on_lock else None
        was_busy = store.slider_busy
        store.slider_busy = True
        store.reply_options = labels
        try:
            picked = renpy.call_screen("reply_wait", labels, bottom)
        finally:
            store.reply_options = None
            store.slider_busy = was_busy
        o = options[picked]
        store.last_choice = o[1]
        if remember:
            remember_choice(remember, o[1])
        if len(o) == 3 and o[2]:
            apply_counter_changes(o[2], why=remember or ("phone_choice " + str(o[1])))
        return o[1]

    # ----- playing a choice -----

    # Shows the buttons, waits for a tap, sends that reply as the phone
    # owner's bubble, then plays the lines that belong to it.
    def chat_do_choice(msg, state, history):
        options = msg["options"]
        labels = [reply_label(o) for o in options]

        store.reply_options = labels
        chat_scroll()
        picked = renpy.call_screen("reply_wait", labels)
        store.reply_options = None

        o = options[picked]
        store.last_choice = o["value"]
        if msg.get("save"):
            setattr(store, msg["save"], o["value"])
        if msg.get("remember"):
            remember_choice(msg["remember"], o["value"])
        if o.get("change"):
            apply_counter_changes(o["change"], why=msg.get("remember") or ("reply " + str(o["value"])))

        if not o.get("silent"):
            sent = o.get("send")
            if sent is None:
                sent = chat_message(phone_me(), text=o["text"], extra=o.get("extra"))    # sent by the phone's owner
            chat_do_message(sent, state, history, chosen=True)
        chat_play_lines(o.get("then") or [], state, history)

# THE REPLY BUTTONS (the menu pills). They sit where the typing bar normally
# is, centred under the chat. Each is a pill with a border; under the mouse the
# whole pill changes colour. Tapping one, or pressing its number key, ends the
# wait with that reply's number.
screen reply_wait(labels, bottom=None):
    zorder 15
    $ look = reply_look()

    if reply_number_keys:
        for i in range(len(labels)):
            key (str(i + 1)) action Return(i)

    vbox:
        xalign 1.0
        xoffset chat_xoffset
        xsize chat_window_width
        ypos (bottom or reply_panel_bottom)
        yanchor 1.0
        spacing reply_button_gap
        for i, label in enumerate(labels):
            # The outer pill is the border; the frame inside it is the body.
            # The frame changes with the button, because it sits inside it.
            button:
                xalign 0.5
                xsize reply_button_width
                padding (reply_border_width, reply_border_width)
                background reply_pill(look["border"], look["border_alpha"])
                hover_background reply_pill(look["hborder"], look["hborder_alpha"])
                action Return(i)
                frame:
                    xfill True
                    padding (reply_button_pad_x - reply_border_width, reply_button_pad_y - reply_border_width)
                    background reply_pill(look["body"], look["body_alpha"])
                    hover_background reply_pill(look["hbody"], look["hbody_alpha"])
                    text label:
                        xalign 0.5
                        text_align 0.5
                        size reply_text_size
                        color look["text"]
                        hover_color look["hover_text"]
                        font font_reply
