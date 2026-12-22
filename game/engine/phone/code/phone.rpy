##############################################################################
# phone.rpy - THE PHONE'S CLOCK AND THE CHAT PLAYER (engine)
#
# ENGINE FILE: don't edit. An engine update replaces the whole engine folder.
# Settings: writer/settings/ (yours) and engine/phone/settings/ (standard values).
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
image new_banner_fill   = "engine/phone/images/new_banner_fill.png"
image new_banner_edge   = "engine/phone/images/new_banner_edge.png"
image new_banner_accent = "engine/phone/images/new_banner_accent.png"
image new_banner_ring   = "engine/phone/images/new_banner_ring.png"

# The four home-screen icons, normal and with the mouse over them. Their size
# and position are in core_phone.rpy (section HOME SCREEN).
image call_idle = "engine/phone/images/buttons/call.idle.button.png"
image call_active = "engine/phone/images/buttons/call.active.button.png"
image message_idle = "engine/phone/images/buttons/message.idle.button.png"
image message_active = "engine/phone/images/buttons/message.active.button.png"
image instagram_idle = "engine/phone/images/buttons/instagram.idle.button.png"
image instagram_active = "engine/phone/images/buttons/instagram.active.button.png"
image gallery_idle = "engine/phone/images/buttons/gallery.idle.button.png"
image gallery_active = "engine/phone/images/buttons/gallery.active.button.png"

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
        battery_pass(hours * 60 + minutes)

    # The batteries go down when a chat or a call moves the clock (the rules are in
    # time_lapse.rpy). The charger thought waits for the next time jump, so it never
    # interrupts a conversation.
    def battery_pass(minutes):
        if battery_per_hour > 0 and minutes > 0:
            battery_land_all(minutes, False)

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

# A wait that nothing can block. Ren'Py's own timed pause stops counting while a
# modal screen (any InstaGab page) is open; this timer sits above every screen.
screen phone_wait_timer(seconds):
    zorder 100
    timer seconds action Return(True)

init python:
    # Waits this many seconds, even while an InstaGab page is open:
    #     $ phone_wait(2.0)
    def phone_wait(seconds):
        renpy.call_screen("phone_wait_timer", seconds)

    # A thought card inside a chat. It stays until it is clicked or its time
    # runs out (thought_seconds), then fades away.
    def show_thought(msg):
        thought_wait(msg.get("text", ""), msg.get("name"), msg.get("who"))

    # Shows a thought card and waits until it goes: a click ON the card, or
    # thought_seconds passing. A click anywhere else does nothing. While it
    # shows, the slider can be dragged but snaps back without unlocking, and
    # the banner can't be tapped; both work again once the card has gone.
    # who: whose thought it is (a character id). A person listed in
    # thought_person_colors (core_chats.rpy) gets their own card colours.
    def thought_wait(text, shown_name, who=None):
        was_busy = store.slider_busy
        store.slider_busy = True
        store.phone_thinking = True
        try:
            renpy.call_screen("phone_thought", text, shown_name, who)
        finally:
            store.phone_thinking = False
            store.slider_busy = was_busy
        # A short breath after the card has gone (thought_gap in core_chats.rpy),
        # so a run of thoughts does not come one straight after the other.
        gap = getattr(store, "thought_gap", 0)
        if gap:
            phone_wait(gap)

    # A thought OUTSIDE a chat (on the lock screen or home screen):
    #     $ phone_think("<emma_nm>'s been shopping again.")     labelled with the player's name
    #     $ phone_think("...", name="alex")                      labelled with Alex's name
    #     $ phone_think("...", name="")                          no name, just "Thoughts..."
    # The card works the same as in a chat (see thought_wait above). Name
    # tokens like <emma_nm> are filled in.
    def phone_think(text, name=None):
        who = (getattr(store, "phone_pov", None) or player_id) if name is None else name
        shown_name = chat_clean(speaker_name(who)) if who else None
        thought_wait(chat_text(text), shown_name, who)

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
        # A chat between two phone owners (Sam and Emma) is one shared chat.
        history = shared_chat_link(chat_name) if store.chat_app == "whatshup" else None
        if history is None:
            history = store.chat_history.setdefault(chat_name, [])
        store.phone_messages = []
        store.phone_messages.extend(chat_shown_on(history))
        if store.chat_app == "instagab":
            # An InstaGab DM: its own waiting list, its own screen.
            # Opening a DM always clears the DM banner, however the chat was reached.
            store.show_ig_notification = False
            renpy.hide_screen("ig_dm_flash")

            dm_who = chat_name.split(":")[0]
            if dm_who in store.waiting_dms:
                phone_snoop(chat_name)     # an unopened DM on someone else's phone
                chat_note_reader(dm_who)
            if store.waiting_dms.pop(dm_who, None) is not None:
                store.ig_unread = max(0, store.ig_unread - 1)

            ig_close_all()
            for name in ("phone_homescreen", "phone_lock", "message_list", "message_history"):
                renpy.hide_screen(name)
            renpy.show_screen("instagab_dm")
        else:
            if hasattr(store, "waiting_chats"):
                if chat_name in store.waiting_chats:
                    phone_snoop(chat_name)     # an unopened chat on someone else's phone
                    chat_note_reader(chat_name)
                store.waiting_chats.pop(chat_name, None)
            if hasattr(store, "waiting_out"):
                out = dict(store.waiting_out)
                out.pop(store.phone_owner_now + ":" + chat_name, None)
                store.waiting_out = out
            renpy.show_screen("phone_overlay")
            # This phone has the chat open: what was sent to its owner is read.
            chat_seen_on_phone(history)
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
        # A message that was already waiting when the chat was opened is simply there:
        # no typing dots (see chat_mark_already_sent).
        typing_secs = 0 if msg.get("already_sent") else chat_typing_seconds(msg)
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
        elif not state["explicit_typing"] and not msg.get("already_sent"):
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
        # Read ticks (read_ticks.rpy): your own message starts grey. A message
        # from anyone else means they have read yours, so those turn blue.
        if is_player(sender):
            shown.setdefault("read", False)
        else:
            chat_set_read(history, from_who=phone_me())
        # In a shared chat, "them" is kept as the real person, so the line
        # sits on the correct side on both phones.
        if shown.get("from") == "them" and store.chat_app == "whatshup" and shared_chat_key(store.phone_owner_now, store.current_contact):
            shown["from"] = store.current_contact

        renpy.play(sound_typing, channel="sound")
        history.append(shown)
        gallery_add(shown)
        chat_append(shown)
        if msg.get("change"):
            apply_counter_changes(msg["change"], why="chat with " + str(store.current_contact))

        read_secs = chat_read_seconds(msg)
        if is_player(sender) and chat_read_while_online(msg):
            # The contact is online: your message turns blue while you watch
            # (read_tick_online_delay in core_chats.rpy).
            wait = min(read_tick_online_delay, read_secs)
            if wait > 0:
                renpy.pause(wait)
            shown["read"] = True
            renpy.restart_interaction()
            if read_secs - wait > 0.05:
                renpy.pause(read_secs - wait)
        else:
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
        # Someone with no phone of their own: your messages count as read when
        # the chat ends, if read_ticks_blue_at_end is True (core_chats.rpy).
        if read_ticks_blue_at_end and store.chat_app == "whatshup" and not shared_chat_key(store.phone_owner_now, store.current_contact):
            chat_set_read(history, from_who=phone_me())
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
        # The chat is over: back to the phone in hand (the player's own, unless
        # the story has picked up another one with borrow_phone).
        phone_owner(store.phone_in_hand)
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

    # look_at(...): the picture big, a thought card for each thought, then it closes.
    def chat_do_look(msg):
        renpy.show_screen("image_preview", img=msg["image"], wallpaper_btn=False, _zorder=35)   # under the thought cards (zorder 40)
        try:
            renpy.pause(msg.get("pause", 0.6))
            who = getattr(store, "phone_pov", None) or player_id
            for t in msg.get("thoughts", []):
                thought_wait(t, chat_clean(speaker_name(who)), who)
        finally:
            renpy.hide_screen("image_preview")

    # delete_mine(): the phone's owner deletes the messages they sent since the chat
    # was opened (or only the last few). They vanish from this phone's copy.
    # delete_chat(): the same, but the other person's replies go too.
    # A chat shared by two phones (Sam and Emma) keeps its lines for the OTHER phone:
    # they are only hidden on the phone in hand (chat_shown_on).
    def chat_do_delete(msg, state, history):
        me = phone_me()
        owner = store.phone_owner_now
        def picked(m):
            if msg.get("everyone"):
                return True
            if msg.get("theirs"):
                return not is_player(m.get("from", ""))
            return is_player(m.get("from", ""))
        mine = [i for i in range(state.get("start", 0), len(history))
                if isinstance(history[i], dict) and history[i].get("kind") is None
                and not history[i].get("deleted")
                and owner not in history[i].get("gone_for", ())
                and picked(history[i])]
        if msg.get("last"):
            mine = mine[-msg["last"]:]
        renpy.pause(msg.get("delay", 0.8))
        gone = set(id(history[i]) for i in mine)
        # marks=True: each message turns into a grey "deleted" mark, for everyone in the
        # chat (like "delete for everyone"). Without it the messages simply vanish.
        if msg.get("marks"):
            swap = {}
            for i in mine:
                old = history[i]
                mark = {"from": old.get("from"), "deleted": True, "time": old.get("time"),
                        "text": chat_text(deleted_mine_text if is_player(old.get("from", "")) else deleted_theirs_text)}
                if old.get("name"):
                    mark["name"] = old["name"]
                history[i] = mark
                swap[id(old)] = mark
            store.phone_messages = [swap.get(id(m), m) for m in store.phone_messages]
            chat_scroll()
            renpy.restart_interaction()
            renpy.pause(msg.get("pause", 0.8))
            return
        shared = any(h is history for h in store.shared_chats.values())
        for i in reversed(mine):
            if shared:
                history[i] = dict(history[i], gone_for=list(history[i].get("gone_for", ())) + [owner])
            else:
                history.pop(i)
        store.phone_messages = [m for m in store.phone_messages if id(m) not in gone]
        chat_scroll()
        renpy.restart_interaction()
        renpy.pause(msg.get("pause", 0.8))

    # The other person's FIRST message in a chat that was waiting to be opened: it was
    # sent before the owner looked (it is the one on the banner), so it shows at once,
    # then waits waiting_message_pause seconds (core_chats.rpy). Everything after it
    # gets the usual typing dots.
    def chat_mark_already_sent(messages):
        out = list(messages)
        for i, m in enumerate(out):
            # Only the first one (the words on the banner) is already there. The rest
            # are still being typed when the chat opens, so they get their typing dots.
            if i >= 1:
                break
            if not (isinstance(m, dict) and m.get("kind") is None and not is_player(m.get("from", ""))):
                break
            m = dict(m)
            m["already_sent"] = True
            if m.get("pause") is None:
                m["pause"] = waiting_message_pause
            out[i] = m
        return out

    # The lines of a chat that the phone in hand still shows (a line deleted on one
    # phone of a shared chat stays on the other).
    def chat_shown_on(history, owner=None):
        owner = owner or store.phone_owner_now
        return [m for m in history if not (isinstance(m, dict) and owner in m.get("gone_for", ()))]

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
            elif kind == "read":
                chat_do_read(msg, history)
            elif kind == "delete":
                chat_do_delete(msg, state, history)
            elif kind == "look":
                chat_do_look(msg)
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

        # Was this chat waiting to be opened (a banner, a red number)? Then the other
        # person's first messages were sent before it was opened: they are already there.
        if app == "instagab":
            was_waiting = chat_name.split(":")[0] in store.waiting_dms
        else:
            was_waiting = chat_name in getattr(store, "waiting_chats", {})
        if was_waiting:
            messages = chat_mark_already_sent(messages)

        history = chat_open(chat_name)
        state = {"left": 0.0, "explicit_typing": False, "start": len(history)}

        # Time that passed since THIS chat was last open. Used once, then cleared.
        lapse_key = chat_lapse_key(store.phone_owner_now, chat_name)
        jumped = store.lapse_by_chat.get(lapse_key, 0)
        store.lapse_by_chat[lapse_key] = 0
        # (Not straight after an old chat: its "End of chat" line has the date.)
        if history and jumped > 0 and not history[-1].get("old"):
            chat_do_system({"kind": "system", "text": chat_later_text(jumped)}, history)

        chat_play_lines(messages, state, history)

        chat_close(history, group)
