##############################################################################
# read_ticks.rpy - READ TICKS (engine)
#
# ENGINE FILE: don't edit. An engine update replaces the whole engine folder.
# Settings: writer/settings/ (yours) and engine/phone/settings/ (standard values).
#
# Every message you send has two small ticks beside its time:
#   grey   sent, but not read yet
#   blue   read
# (Only on your own messages, and only in WhatsHup chats, not InstaGab DMs.
# The colours and size are in core_chats.rpy, section READ TICKS.)
#
# WHEN YOUR MESSAGES TURN BLUE (by themselves)
#   - the other person sends a message in the chat (you can't reply without reading)
#   - the other person's phone opens the chat: a live chat, or the old chat
#     from their Messages list. This counts even if SOMEONE ELSE is holding
#     their phone, so a snooper leaves blue ticks behind.
#   - in a live chat, while the other person shows "online" (or typing): each
#     message you send turns blue a moment after it goes
#     (read_ticks_while_online and read_tick_online_delay in core_chats.rpy)
#
# CHEAT SHEET FOR WRITERS
#   In a chat, read but no answer ("left on read"):
#       me("Are you still mad at me?"),
#       seen(),                          <- the ticks turn blue, nobody replies
#
#   In the story, someone reads their messages offstage:
#       $ mark_read("emma", "sam")      <- Emma has read everything Sam sent her
#
#   A message that stays grey, even while they are online ("she saw the
#   notification and ignored it"). In a live chat or an old chat:
#       me("Call me back?", read=False),
#   (It still turns blue later if they reply, or a seen() or mark_read says so.)
#
#   Did someone else open a waiting chat on this phone before its owner did?
#       if read_by_someone_else("emma", "tammy"):
#           # Tammy's messages show as read, but Emma never saw them...
#   It gives back who opened it (like "sam"), or None. It is cleared again
#   when the owner opens a new waiting chat from that person herself.
##############################################################################

# Who opened a waiting chat on someone else's phone: "owner|contact" -> who.
default read_by_other = {}

init 1 python:

    # Is this message read? A message with no "read" mark counts as read
    # (old chats, and everything from before read ticks existed).
    def msg_is_read(msg):
        return msg.get("read", True) is not False

    # Turns grey ticks blue in a chat.
    #   from_who   only the messages this person sent
    #   not_from   every message except the ones this person sent
    def chat_set_read(history, from_who=None, not_from=None):
        if not history:
            return
        changed = False
        for m in history:
            if not isinstance(m, dict) or m.get("kind") is not None:
                continue
            if m.get("read") is not False:
                continue
            sender = m.get("from")
            if from_who is not None and sender != from_who:
                continue
            if not_from is not None and sender == not_from:
                continue
            m["read"] = True
            changed = True
        if changed:
            renpy.restart_interaction()

    # The chat between a phone's owner and someone, as that phone has it
    # (None if there isn't one yet).
    def chat_history_on(owner, who):
        key = shared_chat_key(owner, who)
        if key and key in store.shared_chats:
            return store.shared_chats[key]
        if owner == store.phone_owner_now:
            return store.chat_history.get(who)
        if owner in phones:
            return phone_private_of(owner)["chat_history"].get(who)
        return None

    # STORY LINE:  $ mark_read("emma", "sam")
    # The first person has read everything the second one sent them.
    # Works whether or not the reader has a phone of their own.
    def mark_read(reader, sender):
        hist = None
        if reader in phones:
            hist = chat_history_on(reader, sender)
        if hist is None and sender in phones:
            hist = chat_history_on(sender, reader)
        if hist is None:
            raise Exception("mark_read(\"" + str(reader) + "\", \"" + str(sender) + "\"): there is no chat between them yet. The first name is the one who reads, the second the one who sent the messages.")
        chat_set_read(hist, not_from=reader)

    # The chat line seen(): the other person reads your messages but says nothing.
    def seen(**kw):
        d = {"kind": "read"}
        d.update(kw)
        return d

    # Does this message of yours turn blue by itself, because the contact is online?
    def chat_read_while_online(msg):
        if not read_ticks_while_online or store.chat_app != "whatshup":
            return False
        if msg.get("read") is False:
            return False
        return str(store.current_status).lower() in ("online", "typing")

    def chat_do_read(msg, history):
        renpy.pause(msg.get("delay", read_tick_delay))
        chat_set_read(history, from_who=phone_me())
        renpy.pause(msg.get("pause", read_tick_pause))

    # A phone opens a chat: everything sent TO its owner is now read.
    def chat_seen_on_phone(history):
        chat_set_read(history, not_from=store.phone_owner_now)

    # The old chat screen (Messages list) opened on the phone in hand.
    def chat_seen_history(cid):
        chat_seen_on_phone(store.chat_history.get(cid))

    # A waiting chat was opened. Remembers whether it was the owner or
    # someone else holding the phone.
    def chat_note_reader(chat_name):
        key = str(store.phone_owner_now) + "|" + str(chat_name)
        d = dict(store.read_by_other)
        if store.phone_owner_now != store.phone_pov:
            d[key] = store.phone_pov
        else:
            d.pop(key, None)
        store.read_by_other = d

    # STORY CHECK:  if read_by_someone_else("emma", "tammy"):
    def read_by_someone_else(owner, who):
        return store.read_by_other.get(str(owner) + "|" + str(who))


# The time under a bubble, with the ticks beside it on your own messages.
screen chat_time_row(msg, mine, bub_time, dm):
    if mine and read_ticks_show and not dm:
        $ tick_color = read_tick_read_color if msg_is_read(msg) else (read_tick_unread_color or bub_time)
        hbox:
            xalign 1.0
            spacing read_tick_gap
            text msg["time"] size chat_time_size color bub_time font font_chat_time yalign 0.5
            text read_tick_text size read_tick_size color tick_color font read_tick_font kerning read_tick_kerning yalign 0.5 yoffset read_tick_yoffset
    else:
        text msg["time"] size chat_time_size color bub_time font font_chat_time xalign 1.0
