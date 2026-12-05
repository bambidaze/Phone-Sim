##############################################################################
# phone.rpy - THE PHONE'S CLOCK AND THE CHAT PLAYER (engine)
#
# A writer never needs to open this file.
#
# What it does in the game:
#   - keeps the phone's date and time, and moves it on
#   - plays a chat: the typing dots, each message arriving, the time on each
#     bubble, the grey lines, thoughts, and the "End of chat" line
#   - remembers every chat, so it can be read again later
#
# What the writer uses from here:
#   $ play_chat([...])               at the top of every chat (see chat_helpers.rpy)
#   $ play_chat([...], group=True)   for a group chat
#   $ play_chat([...], app="instagab")   an InstaGab DM (its own look and history)
#
# Where its settings are:
#   start date and time            writer_game_setup.rpy (START DATE AND TIME)
#   speed, how a chat ends, wording   core_chats.rpy
#   sounds                         core_fonts_and_sounds.rpy
# The screens are in phone_screens.rpy.
##############################################################################

# The phone frame: the bevel, status bar strip and bottom strip, with the
# screen cut out so whatever is behind it shows through.
image phone_frame = DynamicImage("[phone_frame_file]")   # the frame of the phone being used (see phone_owner.rpy)

# The pictures every banner is built from. The game colours them (core_phone.rpy,
# section BANNERS).
image new_banner_fill   = "images/phone/new_banner_fill.png"
image new_banner_edge   = "images/phone/new_banner_edge.png"
image new_banner_accent = "images/phone/new_banner_accent.png"
image new_banner_ring   = "images/phone/new_banner_ring.png"

# The four home-screen icons, normal and with the mouse over them. Their size
# and position are in core_phone.rpy (section HOME SCREEN).
image call_idle = "images/phone/buttons/call.idle.button.png"
image call_active = "images/phone/buttons/call.active.button.png"
image message_idle = "images/phone/buttons/message.idle.button.png"
image message_active = "images/phone/buttons/message.active.button.png"
image instagram_idle = "images/phone/buttons/instagram.idle.button.png"
image instagram_active = "images/phone/buttons/instagram.active.button.png"
image gallery_idle = "images/phone/buttons/gallery.idle.button.png"
image gallery_active = "images/phone/buttons/gallery.active.button.png"

# Where the live chat is scrolled to. The game moves it to the bottom whenever
# a new message arrives.
define chat_yadj = ui.adjustment()

# ----- saved with the game -----

# The contact whose chat is open (their id, like "emma"), and the status on
# their banner (online, offline, typing...).
default current_contact = ""
default current_status = ""

# The new-message banner: whether it is showing, and the chat it opens.
default show_notification = False
default notification_target = ""

# True while a thought card shows on the lock or home screen (phone_think).
# The slider and the banner wait until it is cleared.
default phone_thinking = False

# The messages in the chat on screen now, and every chat so far:
# {contact id: [messages]}.
default phone_messages = []
default chat_history = {}

# The time and date as the phone shows them, like "19:30" and "Sun 04 Jan".
default phone_time = "%02d:%02d" % (start_hour, start_minute)
default phone_date = phone_date_words(start_year, start_month, start_day)

# The phone's date and time, starting from writer_game_setup.rpy.
default game_hour = start_hour
default game_minute = start_minute
default game_day = start_day
default game_month = start_month
default game_year = start_year

# Which day of the story is playing (used by day_master.rpy).
default current_day = 1

init python:
    import datetime

    # Sets the phone's date and time. Leave the year out to keep the current one.
    def set_phone_time(hour, minute, day, month, year=None):
        if year is None:
            year = store.game_year
        store.game_hour = hour
        store.game_minute = minute
        store.game_day = day
        store.game_month = month
        store.game_year = year
        update_phone_display()

    # Moves the time on. It follows the real calendar, so the ends of months
    # and leap years come out right.
    def advance_phone_time(hours=0, minutes=0):
        now = datetime.datetime(store.game_year, store.game_month, store.game_day,
                                store.game_hour, store.game_minute)
        now += datetime.timedelta(hours=hours, minutes=minutes)
        set_phone_time(now.hour, now.minute, now.day, now.month, now.year)

    # Makes the words the phone shows: the time ("19:30") and the date
    # ("Sun 04 Jan").
    def update_phone_display():
        store.phone_time = "{:02d}:{:02d}".format(store.game_hour, store.game_minute)
        store.phone_date = phone_date_words(store.game_year, store.game_month, store.game_day)

    # The date as the phone shows it, like "Fri 04 Dec". The game uses it for
    # the first lock screen too, so a new game shows the start date from
    # writer_game_setup.rpy.
    def phone_date_words(year, month, day):
        try:
            dt = datetime.date(year, month, day)
            weekdays = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
            return "{} {:02d} {}".format(weekdays[dt.weekday()], day, dt.strftime("%b"))
        except:
            return "Day {} Month {}".format(day, month)

init python:
    # A thought card inside a chat. It stays until it is clicked or its time
    # runs out (thought_seconds), then fades away.
    def show_thought(msg):
        thought_wait(msg.get("text", ""), msg.get("name"))

    # Shows a thought card and waits until it goes: a click ON the card, or
    # thought_seconds passing. A click anywhere else does nothing. While it
    # shows, the slider can be dragged but snaps back without unlocking, and
    # the banner can't be tapped; both work again once the card has gone.
    def thought_wait(text, shown_name):
        was_busy = store.slider_busy
        store.slider_busy = True
        store.phone_thinking = True
        try:
            renpy.call_screen("phone_thought", text, shown_name)
        finally:
            store.phone_thinking = False
            store.slider_busy = was_busy
        # A short breath after the card has gone (thought_gap in core_chats.rpy),
        # so a run of thoughts does not come one straight after the other.
        gap = getattr(store, "thought_gap", 0)
        if gap:
            renpy.pause(gap)

    # A thought OUTSIDE a chat (on the lock screen or home screen):
    #     $ phone_think("<emma_nm>'s been shopping again.")     labelled with the player's name
    #     $ phone_think("...", name="alex")                      labelled with Alex's name
    #     $ phone_think("...", name="")                          no name, just "Thoughts..."
    # The card works the same as in a chat (see thought_wait above). Name
    # tokens like <emma_nm> are filled in.
    def phone_think(text, name=None):
        who = player_id if name is None else name
        shown_name = chat_clean(speaker_name(who)) if who else None
        thought_wait(chat_text(text), shown_name)

    # Moves the chat window to the bottom.
    def chat_scroll():
        # Set the position to "far below the bottom" in the same moment the
        # message is added. The window pulls it back to the real bottom as it
        # redraws, so the scroll bar never shows the in-between position.
        chat_yadj.value = 1000000

    # Adds something to the chat on screen, then scrolls down to it.
    def chat_append(item):
        store.phone_messages.append(item)
        chat_scroll()

    # ----- the chat player, in small steps -----

    # Opens the chat window. A chat opened again starts with its old messages,
    # which end with last time's grey "End of chat" line.
    # Gives back this contact's history.
    def chat_open(chat_name):
        # A thought card left over from before the chat is cleared.
        renpy.hide_screen("phone_thought")
        history = store.chat_history.setdefault(chat_name, [])
        store.phone_messages = []
        store.phone_messages.extend(history)
        if store.chat_app == "instagab":
            # An InstaGab DM: its own waiting list, its own screen.

            if store.waiting_dms.pop(chat_name.split(":")[0], None) is not None:
                store.ig_unread = max(0, store.ig_unread - 1)

            ig_close_all()
            for name in ("phone_homescreen", "phone_lock", "message_list", "message_history"):
                renpy.hide_screen(name)
            renpy.show_screen("instagab_dm")
        else:
            if hasattr(store, "waiting_chats"):
                store.waiting_chats.pop(chat_name, None)
            if hasattr(store, "waiting_out"):
                out = dict(store.waiting_out)
                out.pop(store.phone_owner_now + ":" + chat_name, None)
                store.waiting_out = out
            renpy.show_screen("phone_overlay")
        chat_scroll()
        return history

    # The name a chat's history is kept under. A WhatsHup chat uses the
    # contact's id ("bethany"); an InstaGab DM with the same person uses
    # "bethany:dm", so the two never mix.
    def chat_key():
        cid = store.current_contact or "unknown"
        return cid + ":dm" if store.chat_app == "instagab" else cid

    # The words for the grey line at the top of a chat opened again, like
    # "5 minutes later" or "2 weeks later". It picks the biggest unit that
    # fits, and rounds to the nearest whole number. The wording is in
    # core_chats.rpy (section CHAT WORDING).
    def chat_later_text(minutes):
        if minutes < 60:
            if minutes <= 1:
                return later_minute_text
            return later_minutes_text % minutes

        if minutes < 24 * 60:
            hours = int(minutes / 60.0 + 0.5)
            if hours <= 1:
                return later_hour_text
            return later_hours_text % hours

        if minutes < 7 * 24 * 60:
            days = int(minutes / (24 * 60.0) + 0.5)
            if days <= 1:
                return later_day_text
            return later_days_text % days

        weeks = int(minutes / (7 * 24 * 60.0) + 0.5)
        if weeks <= 1:
            return later_week_text
        return later_weeks_text % weeks

    # While someone else's typing dots show, their banner says "typing...".
    # The player's own dots don't (they wait for a click).
    # _on gives back the old status, and _off puts it back.
    def chat_typing_status_on(sender):
        if is_player(sender):
            return None
        old = store.current_status
        store.current_status = "typing"
        return old

    def chat_typing_status_off(old):
        if old is not None:
            store.current_status = old

    # A typing line: only the dots, for a set time, with no message after.
    # There is no short helper for it; it is written as
    #     {"kind": "typing", "from": "them", "pause": 2.0},
    def chat_do_typing(msg, state):
        pause = msg.get("pause", typing_default_pause)
        was = chat_typing_status_on(msg.get("from", ""))
        chat_append(msg)
        renpy.pause(pause)
        store.phone_messages.pop()
        chat_typing_status_off(was)
        chat_tick(state, pause)
        state["explicit_typing"] = True

    # An add_mins(...) line: the clock jumps on, with a grey line.
    def chat_do_skip(msg, state, history):
        renpy.pause(msg.get("delay", skip_delay))
        advance_phone_time(minutes=msg["minutes"])
        state["left"] = 0.0
        line = {"kind": "system", "text": msg["text"]}
        history.append(line)
        chat_append(line)
        renpy.pause(msg.get("pause", skip_pause))

    # A notice(...) line: a grey line in the middle of the chat.
    def chat_do_system(msg, history):
        history.append(msg)
        chat_append(msg)
        renpy.pause(msg.get("pause", system_line_pause))

    # A message: words, a picture or a video.
    # chosen=True means the player picked this as a reply button (chat_choices.rpy):
    # the tap already happened, so it only shows the typing dots for a moment.
    def chat_do_message(msg, state, history, chosen=False):
        sender = msg.get("from", "")
        typing_secs = chat_typing_seconds(msg)
        typing_bubble = {"from": sender, "name": msg.get("name"), "kind": "typing"}

        # The player's own messages wait for a click. Everyone else's
        # arrive by themselves, after the typing dots.
        if is_player(sender):
            chat_append(typing_bubble)
            if chosen:
                renpy.pause(reply_send_pause)
            else:
                renpy.call_screen("wait_for_click")
            store.phone_messages.pop()
        elif not state["explicit_typing"]:
            was = chat_typing_status_on(sender)
            chat_append(typing_bubble)
            renpy.pause(typing_secs)
            store.phone_messages.pop()
            chat_typing_status_off(was)
        state["explicit_typing"] = False

        # The clock moves on just before the bubble gets its time (including
        # the reading time left over from the last message), so the status bar
        # clock always matches the newest bubble.
        if msg.get("time"):
            chat_snap(state, msg["time"])
            state["pending"] = 0.0
        else:
            chat_tick(state, typing_secs + state.get("pending", 0.0))
            state["pending"] = 0.0

        shown = dict(msg)
        if not shown.get("time"):
            shown["time"] = store.phone_time

        renpy.play(sound_typing, channel="sound")
        history.append(shown)
        gallery_add(shown)
        chat_append(shown)
        if msg.get("change"):
            apply_counter_changes(msg["change"], why="chat with " + str(store.current_contact))

        read_secs = chat_read_seconds(msg)
        renpy.pause(read_secs)
        if not msg.get("time"):
            # Kept for the next message, so the clock doesn't move while this
            # bubble is on screen.
            state["pending"] = read_secs

        # A picture or video waits for a click, so the player can tap it.
        if msg.get("image") or msg.get("video"):
            renpy.call_screen("wait_for_click")

    # The end of a chat (see HOW A CHAT ENDS in core_chats.rpy): the contact
    # goes "offline" (not in group chats), the grey "End of chat" line
    # appears, then the chat waits for a click and the home screen returns.
    def chat_close(history, group):
        renpy.pause(chat_end_delay)
        if not group:
            store.current_status = "offline"
            renpy.pause(chat_offline_delay)
        end_line = {"kind": "system", "text": end_of_chat_text + "  ·  " + store.phone_date}
        history.append(end_line)
        chat_append(end_line)
        if chat_end_waits_for_click:
            renpy.call_screen("wait_for_click")
        else:
            renpy.pause(system_line_pause)
        store.show_notification = False
        store.current_contact = ""
        store.current_status = ""
        renpy.hide_screen("phone_overlay")
        renpy.hide_screen("instagab_dm")
        store.chat_app = "whatshup"
        # A chat on another phone (phone_owner) is over: the first phone is back.
        phone_owner(phone_first)
        renpy.show_screen("phone_homescreen")

    # An if_counter(...) line: reads the counter now and plays the lines that fit.
    def chat_do_if(msg, state, history):
        value = get_counter(msg["counter"])
        ok = True
        if msg.get("at_least") is not None and value < msg["at_least"]:
            ok = False
        if msg.get("below") is not None and value >= msg["below"]:
            ok = False
        chat_play_lines(msg["then"] if ok else msg["otherwise"], state, history)

    # Plays a list of chat lines in order. A choice's lines come back through here.
    def chat_play_lines(messages, state, history):
        for msg in messages:
            kind = msg.get("kind")
            if kind == "thought":
                show_thought(msg)
            elif kind == "typing":
                chat_do_typing(msg, state)
            elif kind == "skip":
                chat_do_skip(msg, state, history)
            elif kind == "system":
                chat_do_system(msg, history)
            elif kind == "choice":
                chat_do_choice(msg, state, history)
            elif kind == "if":
                chat_do_if(msg, state, history)
            else:
                chat_do_message(msg, state, history)

    # THE CHAT PLAYER. Plays every line of a chat in order.
    #     $ play_chat([...])               a chat with one person
    #     $ play_chat([...], group=True)   a group chat (nobody goes "offline" at the end)
    # It checks the lines first (chat_check, with plain-English errors). If the
    # chat has old messages and the clock has jumped since it was last open, a
    # grey line like "5 minutes later" comes first.
    def play_chat(messages, group=False, app="whatshup"):
        if app not in ("whatshup", "instagab"):
            raise Exception("play_chat: app= must be \"whatshup\" or \"instagab\", not " + repr(app) + ".")
        store.chat_app = app
        chat_name = chat_key()
        chat_check(messages, chat_name)

        history = chat_open(chat_name)
        state = {"left": 0.0, "explicit_typing": False}

        # Time that passed since THIS chat was last open. Used once, then cleared.
        jumped = store.lapse_by_chat.get(chat_name, 0)
        store.lapse_by_chat[chat_name] = 0
        if history and jumped > 0:
            chat_do_system({"kind": "system", "text": chat_later_text(jumped)}, history)

        chat_play_lines(messages, state, history)

        chat_close(history, group)
