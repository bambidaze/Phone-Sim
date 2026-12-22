##############################################################################
# message_screen.rpy - NEW MESSAGES AND THE MESSAGES LIST (engine)
#
# ENGINE FILE: don't edit. An engine update replaces the whole engine folder.
# Settings: writer/settings/ (yours) and engine/phone/settings/ (standard values).
#
# A writer never needs to open this file.
#
# What it does in the game:
#   - new_message(...): the banner that says someone has messaged, with its
#     sound and the red badge on the home screen
#   - the Messages list ("Chats"): one row per contact. Chats waiting to be
#     read sit at the top and say "New Message"; tapping one plays it, the
#     same as tapping the banner. Everyone else says "OFFLINE"; tapping them
#     opens their old chat to read.
#   - the one-time question: show this person by first name or nickname?
#
# What the writer uses from here, in a day file:
#   $ new_message("emma", "emma_chat_day1")              the banner on the home screen
#   $ new_message("emma", "emma_chat_night1", lock=True) the banner on the lock screen
#   $ new_message("emma", "emma_chat_day1", thought="Speak of the devil...")
#                                                        the same, with a thought card
#                                                        while the banner shows
#
# Where its settings are:
#   the contacts                   writer_game_setup.rpy (CONTACTS)
#   the question's words and look  writer_game_setup.rpy (WELCOME AND NAMES)
#   the list                       core_chats.rpy (MESSAGES LIST)
#   banners, notification timing   core_phone.rpy (BANNERS)
##############################################################################

# Chats waiting to be read: {contact id: the label of the chat to play}.
default waiting_chats = {}
default waiting_out = {}      # "phone:person" for the chats the phone's owner starts (start_message)

# First name or nickname, as the player chose for each person:
# {contact id: "name" or "nick"}.
default contact_choice = {}

# A different name the phone shows for someone, for a while: {contact id: "Plumber"}.
# The story sets and clears it with set_contact_alias and clear_contact_alias.
default contact_alias = {}

init python:

    # ----- contacts: ids, names and pictures -----

    # A contact's fixed name (like "Office Talk"), or None.
    # THIS PHONE'S CONTACTS, as (id, fixed name) rows: the list in its phone
    # file (phone_contacts), or message_contacts if it has none. A name the
    # owner saved someone as is kept in contact_alias.
    def phone_contact_list(owner=None):
        owner = owner or store.phone_owner_now
        rows = phones.get(owner, {}).get("contacts")
        if rows is None:
            return list(message_contacts)
        return [(cid, None) for cid, saved in rows]

    def phone_contact_ids(owner=None):
        return [c[0] for c in phone_contact_list(owner)]

    def contact_fixed(cid):
        for c in message_contacts:
            if c[0] == cid:
                return c[1]
        return None

    # A contact's avatar picture. It lives with their phone files:
    # <avatar_folder>/<id>/<id>_phone/<id>_avatar.png. If it is not there, the default
    # shows (the stand-in picture on banners, the lettered circle on InstaGab).
    def contact_avatar(cid):
        if not cid:
            return ""
        return avatar_folder + "/" + cid + "/" + cid + "_phone/" + cid + "_avatar.png"

    # The picture on a banner or a Messages row: the person's avatar, or the
    # stand-in picture (unknown_avatar.png) if theirs isn't made yet.
    def contact_picture(cid):
        path = contact_avatar(cid)
        if not path or renpy.loadable(path):
            return path
        return avatar_folder + "/unknown/unknown_avatar.png"

    # Shows a different name for a contact everywhere the phone shows names (banners,
    # the Messages list, the Calls list), for example how Sam saved someone in his phone:
    #     $ set_contact_alias("bethany", "Plumber")
    #     $ clear_contact_alias("bethany")
    # The name tokens in chat text (<bethany_nk> and the rest) do not change.
    def set_contact_alias(cid, text):
        store.contact_alias[cid] = str(text)

    def clear_contact_alias(cid):
        store.contact_alias.pop(cid, None)

    # The name the phone shows for a contact: the alias the story gave it, the fixed name,
    # or the first name or nickname the player chose.
    def contact_display(cid):
        if not cid:
            return ""
        if cid in store.contact_alias:
            return chat_clean(store.contact_alias[cid])
        fixed = contact_fixed(cid)
        if fixed:
            return chat_clean(fixed)
        if cid not in [cm.ident for cm in cast]:
            return chat_clean(cid)
        if store.contact_choice.get(cid) == "nick":
            return chat_clean(getattr(store, cid + "_nk"))
        return chat_clean(getattr(store, cid + "_nm"))

    # Checks the CONTACTS list once, when the game starts, with plain-English
    # errors.
    def check_contacts():
        seen = []
        ids = [cm.ident for cm in cast]
        for c in message_contacts:
            if not isinstance(c, (tuple, list)) or len(c) != 2:
                raise Exception("message_contacts: each line must look like (\"emma\", None) or (\"office\", \"Office Talk\").")
            if c[0] in seen:
                raise Exception("message_contacts: the id '" + str(c[0]) + "' is listed twice.")
            seen.append(c[0])
            if not c[1] and c[0] not in ids:
                raise Exception("message_contacts: '" + str(c[0]) + "' has no fixed name and is not a character. Add it to CHARACTERS, or give it a fixed name like (\"" + str(c[0]) + "\", \"Name\").")

    # The first time a person with a nickname is about to appear on the phone,
    # asks which name to show. Asked once per person. Someone with no nickname
    # (or a nickname the same as their name) isn't asked. With
    #   define ask_name_or_nickname = False   nobody is asked: the first name shows.
    def ask_contact_name(cid):
        if not ask_name_or_nickname:
            return
        if cid in store.contact_choice:
            return
        if contact_fixed(cid):
            return
        nm = getattr(store, cid + "_nm")
        nk = getattr(store, cid + "_nk")
        if not getattr(store, cid + "_has_nk") or nk.lower() == nm.lower():
            store.contact_choice[cid] = "name"
            return
        store.contact_choice[cid] = renpy.call_screen("contact_name_choice", nm, nk)

    # ----- waiting chats and the banner -----

    # Adds a chat to the waiting list. The id must be in message_contacts.
    def queue_chat(cid, chat_label):
        if cid not in phone_contact_ids():
            raise Exception("queue_chat: '" + cid + "' is not in this phone's contacts (message_contacts, or phone_contacts in its phone file).")
        if not renpy.has_label(chat_label):
            raise Exception("queue_chat: there is no label called '" + chat_label + "'.")
        store.waiting_chats[cid] = chat_label

    # NEW MESSAGE: the one line a day file uses to bring in a chat.
    #   $ new_message("emma", "emma_chat_day1")                on the home screen
    #   $ new_message("emma", "emma_chat_night1", lock=True)   on the lock screen
    #   thought="..."   adds a thought card while the banner shows (it waits for a click)
    #   wait=False      the story carries straight on after the banner (the chat
    #                   waits in Messages), for a message that lands while the player
    #                   is busy, like during browse_phone
    # What the player sees:
    #   1. the first time, the first name or nickname question (if needed)
    #   2. a short wait (notify_delay)
    #   3. the banner, the sound and the red badge, all at once
    #   4. the thought card, if there is one, until the player clicks
    #   5. the banner stays for notify_time, then goes
    # The game then waits. The chat plays when the player taps the banner
    # while it shows, or the row in the Messages list.
    def new_message(cid, chat_label, lock=False, thought=None, wait=True):
        # The checks come first, so a mistake in the story shows straight away.
        if cid not in phone_contact_ids():
            raise Exception("new_message: '" + cid + "' is not in this phone's contacts (message_contacts, or phone_contacts in its phone file).")
        if not renpy.has_label(chat_label):
            raise Exception("new_message: there is no label called '" + chat_label + "'.")
        if wait:
            insta_before_story()            # anything left to do on InstaGab comes first
        ask_contact_name(cid)
        store.current_contact = cid
        store.current_status = "Message Notification"
        store.notification_target = chat_label
        store.show_notification = False
        if lock:
            renpy.show_screen("phone_lock")
        else:
            renpy.show_screen("phone_homescreen")
        renpy.pause(notify_delay, hard=True)
        # The chat joins the waiting list (so the red badge appears) at the
        # same moment as the banner and the sound.
        queue_chat(cid, chat_label)
        store.show_notification = True
        renpy.play(sound_notification, channel="sound")
        # An optional thought while the banner shows: waits for a click.
        if thought:
            phone_think(thought)
        renpy.pause(notify_time, hard=True)
        store.show_notification = False
        if not wait:
            return
        # The game now waits for the player to tap the banner or open Messages,
        # which jumps into the chat. If the wait ever ends by accident (Space,
        # Enter, Ctrl-skip or a click), it simply waits again.
        while True:
            renpy.config.skipping = None
            renpy.pause(hard=True)

    # START MESSAGE: the phone's owner reaches out first, to someone who has not
    # messaged them. Nothing arrives: no banner, no sound, no red badge. The game
    # waits on the home screen, the hint box says "Message <name>.", and the player
    # opens Messages and taps that person. The chat then plays, and starts with the
    # owner's own line.
    #   $ start_message("emma", "emma_chat_day1")
    def chat_is_out(cid):
        return (store.phone_owner_now + ":" + cid) in store.waiting_out

    def start_message(cid, chat_label):
        if cid not in phone_contact_ids():
            raise Exception("start_message: '" + cid + "' is not in this phone's contacts (message_contacts, or phone_contacts in its phone file).")
        if not renpy.has_label(chat_label):
            raise Exception("start_message: there is no label called '" + chat_label + "'.")
        insta_before_story()                # anything left to do on InstaGab comes first
        ask_contact_name(cid)
        store.show_notification = False
        queue_chat(cid, chat_label)
        out = dict(store.waiting_out)
        out[store.phone_owner_now + ":" + cid] = True
        store.waiting_out = out
        renpy.show_screen("phone_homescreen")
        renpy.restart_interaction()
        while True:
            renpy.config.skipping = None
            renpy.pause(hard=True)

    # The rows of the Messages list, in order: waiting chats first, then
    # everyone else. A contact only appears once they have sent something.
    def message_rows():
        shown = [c for c in phone_contact_list()
                 if c[0] in store.waiting_chats or store.chat_history.get(c[0])]
        waiting = [c for c in shown if c[0] in store.waiting_chats]
        others = [c for c in shown if c[0] not in store.waiting_chats]
        return waiting + others

init 2 python:
    check_contacts()

# The one-time question: show this person by first name or nickname?
screen contact_name_choice(nm, nk):
    modal True
    zorder 200
    add Solid(contact_choice_backdrop_color)
    frame:
        align (0.5, 0.5)
        padding (60, 40)
        background setup_card_color
        vbox:
            spacing 24
            xalign 0.5
            text chat_clean(contact_choice_title) size contact_choice_title_size color setup_text_color xalign 0.5
            text chat_clean(contact_choice_hint) size setup_small_size color setup_hint_color xalign 0.5
            hbox:
                xalign 0.5
                spacing 60
                textbutton chat_clean(nm):
                    text_size contact_choice_button_size
                    text_color setup_text_color
                    text_hover_color setup_hover_color
                    action Return("name")
                textbutton chat_clean(nk):
                    text_size contact_choice_button_size
                    text_color setup_text_color
                    text_hover_color setup_hover_color
                    action Return("nick")

# THE MESSAGES LIST. A title bar, then one banner per contact in a scrolling
# window. The background, frame and buttons are shared pieces from
# phone_screens.rpy.
screen message_list():
    modal True
    zorder 10
    use phone_backdrop

    # Stops the mouse wheel from rolling the game back while the list is open.
    # These sit under the scrolling window, so the window gets the wheel first.
    key "mousedown_4" action NullAction()
    key "mousedown_5" action NullAction()

    $ rows = message_rows()
    $ list_top = banner_top + title_banner_height + title_banner_gap
    $ list_height = messages_list_bottom - list_top

    # The title bar stays at the top. The list starts just below it.
    use title_banner(chat_clean(messages_title))

    viewport:
        id "list_vp"
        xfill True
        ypos list_top
        ysize list_height
        mousewheel True
        fixed:
            xfill True
            ysize (max(1, len(rows) * msg_row_gap))
            # One banner per contact. A waiting chat says "New Message" (and has
            # the coloured bar, if new_banner_show_accent is True). Everyone
            # else says "OFFLINE".
            for i, c in enumerate(rows):
                $ is_new = c[0] in waiting_chats
                # A person the owner is about to write to (start_message) shows as ONLINE, with the
                # green dot; everyone else is OFFLINE; a message that has arrived says New Message.
                $ is_out = chat_is_out(c[0])
                $ row_words, row_dot = banner_status("online" if is_out else ("new" if is_new else "offline"))
                $ row_alert = is_new and not is_out
                use new_banner(contact_display(c[0]), contact_picture(c[0]), row_words, row_dot, (new_banner_ring_color if row_alert else new_banner_edge_color), row_alert, i * msg_row_gap)
                if is_new:
                    # Waiting: tapping it plays the chat.
                    button:
                        xalign 1.0
                        xoffset banner_x
                        ypos (i * msg_row_gap)
                        xsize new_banner_width
                        ysize new_banner_height
                        background None
                        action [
                            SetVariable("show_notification", False),
                            Hide("message_list"),
                            Jump(waiting_chats[c[0]])
                        ]
                elif chat_history.get(c[0]):
                    # Not waiting, but has an old chat: tapping it opens it to read.
                    button:
                        xalign 1.0
                        xoffset banner_x
                        ypos (i * msg_row_gap)
                        xsize new_banner_width
                        ysize new_banner_height
                        background None
                        action [Hide("message_list"), Show("message_history", cid=c[0])]

    # The scroll handle. It only shows when the list is taller than its window.
    use scroll_handle("list_vp", len(rows) * msg_row_gap > list_height, list_top, list_height)

    use phone_back_button([Hide("message_list"), Show("phone_homescreen")])

# AN OLD CHAT, to read only. The same bubbles, background and scroll handle as
# a live chat, but a shorter window so it ends above the « button
# (chat_old_height in core_chats.rpy). Its banner always says OFFLINE.
screen message_history(cid):
    modal True
    zorder 10

    # Remembers how far the chat is scrolled.
    default hist_adj = ui.adjustment()

    use phone_backdrop

    # Stops the mouse wheel from rolling the game back while this is open.
    key "mousedown_4" action NullAction()
    key "mousedown_5" action NullAction()

    use chat_view("history_vp", hist_adj, chat_history.get(cid, []), chat_old_height)

    # One redraw just after it opens, once the chat's real height is known,
    # so the scroll handle shows on a long chat.
    timer 0.05 action Function(renpy.restart_interaction)

    # Opening it counts as reading it: the sender's ticks turn blue (read_ticks.rpy).
    on "show" action Function(chat_seen_history, cid)

    $ old_words, old_dot = banner_status("offline")
    use new_banner(contact_display(cid), contact_picture(cid), old_words, old_dot, new_banner_edge_color, False, banner_top)

    use phone_back_button([Hide("message_history"), Show("message_list")])
