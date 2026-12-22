##############################################################################
# phone_owner.rpy - MORE THAN ONE PHONE (engine)
#
# ENGINE FILE: don't edit. An engine update replaces the whole engine folder.
# Settings: writer/settings/ (yours) and engine/phone/settings/ (standard values).
#
# A writer never needs to open this file. Each phone is set up in its own file
# in game/writer/cast/<id>/, named after its owner (phone_sam.rpy, phone_emma.rpy).
# The game finds those files by itself: there is no list to update anywhere else.
#
# Every phone keeps its own private things (see phone_private below): chats,
# waiting messages, the names it shows for people, its home wallpaper, gallery,
# calls list and battery. It can also look different (frame, lock screen,
# bubbles, colours). A chat between two phone owners is shared (see below).
#
# In the story:
#     $ phone_owner("emma")     # from now on the phone on screen is Emma's
#     $ phone_owner("sam")      # and back to the player's
# (Simpler lines for picking up and putting down a phone come in a later step.)
##############################################################################

# ----- the list of phones, filled in by the files in game/writer/cast/<id>/ -----
init -1 python:
    phones = {}

    # Settings a phone file can use with an easy name, and the real setting
    # each one changes (core_phone.rpy and core_chats.rpy). Any other real
    # setting name can be used as it is, like  bubble_edge_strength = 0.5
    phone_look_names = {
        "text_color":       "wa_text_color",
        "time_color":       "wa_time_color",
        "chat_background":  "chat_background_image",
        "composer_bar":     "composer_bar_image",
        "scroll_handle":    "scrollbar_handle_image",
        "nav_color":        "nav_button_color",
        "nav_hover_color":  "nav_button_hover_color",
        "banner_color":     "new_banner_color",
    }

    # NEW PHONE: who owns it, and a few things about the phone itself.
    #   battery        its battery level when the story first picks it up
    #   lock_code      the code typed in by unlock_phone (None = no code)
    #   ringtone       its own sound for a call coming in (None = the standard one)
    #   message_sound  its own sound for a new message (None = the standard one)
    def new_phone(owner, battery=None, lock_code=None, ringtone=None, message_sound=None):
        if not owner or not isinstance(owner, str):
            raise Exception("new_phone: the first thing must be the owner's character id in quotes, like new_phone(\"emma\").")
        if owner in phones:
            raise Exception("new_phone: there are two phones for '" + owner + "'. Each person has one phone file in game/writer/cast/<id>/.")
        phones[owner] = {
            "frame": None,
            "lock": None,
            "home": None,
            "theme": {},
            "battery": battery,
            "lock_code": None if lock_code is None else str(lock_code),
            "ringtone": ringtone,
            "message_sound": message_sound,
            "contacts": None,      # None = the standard list (message_contacts)
            "gallery": [],
        }
        # Its own sounds work like its look: they change with the phone in hand.
        if ringtone:
            phones[owner]["theme"]["call_ring_in_sound"] = ringtone
        if message_sound:
            phones[owner]["theme"]["sound_notification"] = message_sound

    # CONTACTS: who is in this phone, and the name the owner saved each one as.
    #   phone_contacts("emma", [
    #       ("sam",   "<sam_nk>"),     # saved under his nickname
    #       ("tammy", None),           # None = the name the player chose
    #   ])
    # A phone with no phone_contacts line uses message_contacts
    # (writer_game_setup.rpy), like the player's phone does today.
    def phone_contacts(owner, contacts):
        if owner not in phones:
            raise Exception("phone_contacts(\"" + str(owner) + "\"): write new_phone(\"" + str(owner) + "\") above it first.")
        rows = []
        for c in contacts:
            if isinstance(c, str):
                c = (c, None)
            if not (isinstance(c, (list, tuple)) and len(c) == 2 and isinstance(c[0], str)):
                raise Exception("phone_contacts(\"" + owner + "\"): each line must look like (\"tammy\", None) or (\"sam\", \"<sam_nk>\").")
            if c[0] in [r[0] for r in rows]:
                raise Exception("phone_contacts(\"" + owner + "\"): '" + c[0] + "' is listed twice.")
            rows.append((c[0], c[1]))
        phones[owner]["contacts"] = rows

    # GALLERY: pictures or videos already on the phone, by their short names
    # (writer_pictures_and_videos.rpy). Pictures in its old chats are added by
    # themselves, so they don't need listing here.
    #   phone_gallery("emma", ["wife_1", "emma_goodnight"])
    def phone_gallery(owner, names):
        if owner not in phones:
            raise Exception("phone_gallery(\"" + str(owner) + "\"): write new_phone(\"" + str(owner) + "\") above it first.")
        phones[owner]["gallery"] = list(names)

    # PHONE LOOK: how this phone looks. Anything left out uses the standard
    # phone (core_phone.rpy and core_chats.rpy).
    def phone_look(owner, frame=None, lock_wallpaper=None, home_wallpaper=None, **settings):
        if owner not in phones:
            raise Exception("phone_look(\"" + str(owner) + "\"): write new_phone(\"" + str(owner) + "\") above it first.")
        ph = phones[owner]
        if frame:
            ph["frame"] = frame
        if lock_wallpaper:
            ph["lock"] = lock_wallpaper
        if home_wallpaper:
            ph["home"] = home_wallpaper
        for key, value in settings.items():
            real = phone_look_names.get(key, key)
            if real in ("sent_bubble", "received_bubble") and isinstance(value, str):
                value = Frame(value, bubble_corner, bubble_corner, bubble_corner, bubble_corner)
            ph["theme"][real] = value

# ----- checked once every phone file has loaded -----
init 5 python:
    def _phone_check_all():
        if player_id not in phones:
            raise Exception("There is no phone for the player ('" + str(player_id) + "'). Make game/writer/cast/" + str(player_id) + "/phone_" + str(player_id) + ".rpy (copy phone_template.rpy).")
        for owner, ph in phones.items():
            if find_cast(owner) is None:
                raise Exception("new_phone(\"" + owner + "\"): there is no character with that id. Use an id from CHARACTERS in writer_game_setup.rpy.")
            # Anything not set uses the standard phone.
            if not ph["frame"]:
                ph["frame"] = "engine/phone/images/phone_frame.png"
            if not ph["lock"]:
                ph["lock"] = lock_wallpaper
            for path in (ph["frame"], ph["lock"]):
                if not renpy.loadable(path):
                    raise Exception("The phone of '" + owner + "' uses the picture '" + path + "', but there is no such file. Check the spelling in game/writer/cast/" + owner + "/phone_" + owner + ".rpy.")

        # Contacts: each one a character, or given a saved name.
        ids = [cm.ident for cm in cast]
        for owner, ph in phones.items():
            for cid, saved in (ph.get("contacts") or []):
                if cid not in ids and not saved:
                    raise Exception("phone_contacts(\"" + owner + "\"): '" + cid + "' is not a character, so give it a saved name, like (\"" + cid + "\", \"Name\").")

    _phone_check_all()

    # The player's phone is the first phone.
    phone_first = player_id

default phone_owner_now = phone_first
default phone_stash = {}
default saved_pictures = []    # every "Save to my phone": see saved_picture_record below

# SHARED CHATS: a chat between two people who both have a phone (Sam and Emma)
# is kept here once, under both names joined with "+" ("emma+sam"). Each of
# their phones shows that same chat, from its own side.
default shared_chats = {}

# PICKING UP ANOTHER PHONE (borrow_phone, put_phone_down, become ...)
default phone_in_hand = phone_first     # the phone a chat comes back to when it ends
default phone_pov = phone_first         # whose eyes the player sees through: thoughts are theirs
default phone_unlocked = {}             # phones whose code has been typed in, this time
default phone_snooped_visit = False
default phone_browsing = False       # True while browse_phone gives the player free time on the phone     # the snooping point is given once per visit
default phone_frame_file = phones[phone_first]["frame"]

init python:
    # ----- what is already on each phone when a new game starts -----

    # While a phone's start contents are being filled in, this is its owner.
    # me(...) lines in an old chat belong to this person.
    phone_setting_up = None

    # This phone's private things, ready to add to: the live ones for the
    # phone in hand, or its put-away copy for any other phone.
    def phone_things(owner):
        if owner == store.phone_owner_now:
            return dict((key, getattr(store, key)) for key in phone_private)
        stash = dict(store.phone_stash)
        things = phone_private_of(owner)
        stash[owner] = things
        store.phone_stash = stash
        return things

    # Adds a picture or video to one phone's gallery (once only).
    def phone_gallery_add(owner, item):
        items = phone_things(owner)["gallery_items"]
        key = gallery_key(item)
        for old in items:
            try:
                if gallery_key(old) == key:
                    return
            except Exception:
                pass
        items.append(dict(item))

    # A short name from writer_pictures_and_videos.rpy, as a gallery item.
    def phone_gallery_item(name, who=None):
        if name in video_clips:
            file, thumb, length = video_clips[name]
            return {"image": None, "video": file, "thumb": thumb, "length": length, "who": who}
        if not renpy.has_image(name):
            raise Exception("phone_gallery: there is no picture or video called '" + str(name) + "'. Check writer_pictures_and_videos.rpy.")
        return {"image": name, "video": None, "thumb": None, "length": None, "who": who}

    # OLD CHAT: a conversation that happened before the story starts. It is
    # written inside a phone's start label (see phone_emma.rpy), so the names
    # the player chose are used. Write it like any chat: them(...) is the
    # other person and me(...) is the phone's owner.
    #   $ old_chat("tammy", when="Friday 19 December", at="21:40", lines=[
    #       them("You will NOT believe who I just met."),
    #       me("Tell me everything."),
    #   ])
    #   when=  the grey line above it, and on its "End of chat" line
    #   at=    the time on its messages (a line's own time="..." wins)
    # A chat with someone who also has a phone (Sam and Emma) is shared, so
    # it shows on both phones. Its pictures go into the gallery (both
    # galleries, for a shared chat).
    #   app="instagab"   an old InstaGab DM instead (in the phone's InstaGab
    #                    messages). The person needs an InstaGab page, not a
    #                    contact. Its pictures stay in the DM, not the gallery.
    def old_chat(who, lines, when=None, at=None, app="whatshup"):
        owner = store.phone_setting_up
        if not owner:
            raise Exception("old_chat(\"" + str(who) + "\"): an old chat is written inside a phone's start label, like  label emma_phone_start:  in phone_emma.rpy.")
        if app not in ("whatshup", "instagab"):
            raise Exception("old_chat(\"" + str(who) + "\"): app= must be \"whatshup\" or \"instagab\".")
        dm = (app == "instagab")
        if dm and who not in store.ig_people:
            raise Exception("old_chat(\"" + str(who) + "\", app=\"instagab\"): '" + str(who) + "' has no InstaGab page. Make game/writer/cast/" + str(who) + "/ig_" + str(who) + ".rpy.")
        if not dm and who not in phone_contact_ids(owner):
            raise Exception("old_chat(\"" + str(who) + "\") on " + owner + "'s phone: '" + str(who) + "' is not in this phone's contacts.")
        if not isinstance(lines, (list, tuple)):
            raise Exception("old_chat(\"" + str(who) + "\"): the lines must be a list inside [ ].")
        shared = None if dm else shared_chat_key(owner, who)
        # A shared chat needs writing on ONE phone only: it shows on both. The same
        # old chat written on both phones would show twice, so that is stopped here.
        if shared and when:
            for m in store.shared_chats.get(shared, []):
                if m.get("old_when") == when and m.get("by") != owner:
                    raise Exception("old_chat(\"" + str(who) + "\", when=\"" + str(when) + "\") on " + owner + "'s phone: this old chat is already written on " + str(m.get("by")) + "'s phone. A chat between two phone owners is shared, so write it on one phone only.")
        new = []
        if when:
            new.append({"kind": "system", "text": chat_clean(fill_names(when)), "old_when": when, "by": owner})
        for number, m in enumerate(lines, 1):
            kind = m.get("kind") if isinstance(m, dict) else "?"
            if kind == "system":
                new.append(dict(m))
                continue
            if kind is not None:
                raise Exception("old_chat(\"" + str(who) + "\"), line %d: an old chat can only have messages, pictures, videos and notice(...) lines." % number)
            d = dict(m)
            if d.get("from") == "them":
                d["from"] = who
            d.pop("name", None)
            d.pop("pause", None)
            d.pop("typing_pause", None)
            if not d.get("time"):
                d["time"] = at or "12:00"
            new.append(d)
            if not dm and (d.get("image") is not None or d.get("video")):
                item = {"image": d.get("image"), "video": d.get("video"), "thumb": d.get("thumb"),
                        "length": d.get("length"), "who": d.get("from")}
                phone_gallery_add(owner, item)
                if shared:
                    phone_gallery_add(who, item)
        end = end_of_chat_text + ("  ·  " + chat_clean(fill_names(when)) if when else "")
        new.append({"kind": "system", "text": end, "old": True})

        if shared:
            chats = dict(store.shared_chats)
            hist = chats.setdefault(shared, [])
            hist.extend(new)
            store.shared_chats = chats
            phone_things(owner)["chat_history"][who] = hist
            phone_things(who)["chat_history"][owner] = hist     # on the other phone too
        else:
            phone_things(owner)["chat_history"].setdefault(who + (":dm" if dm else ""), []).extend(new)

    # UNREAD INSTAGAB DM: one message waiting on the phone when the story starts.
    # Written in a phone's start label, after any old_chat with that person:
    #   $ unread_dm("clyde", them("Morning gorgeous."), at="09:12")
    # The bell and the paper plane show it waiting, and the inbox row shows its
    # words. Opening it (from the inbox, the bell or the Message button) marks it
    # read: if someone else is holding the phone, that counts as snooping, and
    # read_by_someone_else("emma", "clyde") is True afterwards.
    #   chat="label"   play that chat label when it is opened, instead of just
    #                  showing it (for a DM the player answers)
    def unread_dm(who, line, at=None, chat=None):
        owner = store.phone_setting_up
        if not owner:
            raise Exception("unread_dm(\"" + str(who) + "\"): it is written inside a phone's start label, like  label emma_phone_start:  in phone_emma.rpy.")
        if who not in store.ig_people:
            raise Exception("unread_dm(\"" + str(who) + "\"): '" + str(who) + "' has no InstaGab page. Make game/writer/cast/" + str(who) + "/ig_" + str(who) + ".rpy.")
        if chat and not renpy.has_label(chat):
            raise Exception("unread_dm(\"" + str(who) + "\"): there is no label called '" + str(chat) + "'.")
        d = dict(line)
        if d.get("from") == "them":
            d["from"] = who
        d.pop("name", None)
        if not d.get("time"):
            d["time"] = at or "12:00"
        things = phone_things(owner)
        things["chat_history"].setdefault(who + ":dm", []).append(d)
        waiting = dict(things["waiting_dms"])
        waiting[who] = chat or ""
        teaser = dict(things["ig_dm_teaser"])
        teaser[who] = d.get("text") or "Sent a photo"
        pending = list(things["ig_pending"]) + [{"kind": "dm", "who": who, "chat": chat or "", "text": teaser[who], "image": ""}]
        for key, value in (("waiting_dms", waiting), ("ig_dm_teaser", teaser), ("ig_unread", len(waiting)), ("ig_pending", pending)):
            if owner == store.phone_owner_now:
                setattr(store, key, value)
            else:
                things[key] = value

    # Fills in every phone's start contents: saved names, gallery, and the
    # old chats in its start label (<owner>_phone_start). Runs once, when a
    # new game starts (script.rpy), after the player has chosen the names.
    def phone_fill_start():
        owners = [phone_first] + sorted(o for o in phones if o != phone_first)
        for owner in owners:
            ph = phones[owner]
            store.phone_setting_up = owner
            things = phone_things(owner)
            for cid, saved in (ph.get("contacts") or []):
                if saved:
                    things["contact_alias"][cid] = fill_names(saved)
                    things["contact_choice"][cid] = "name"
            for name in ph.get("gallery") or []:
                phone_gallery_add(owner, phone_gallery_item(name))
            label = owner + "_phone_start"
            if renpy.has_label(label):
                renpy.call_in_new_context(label)
            store.phone_setting_up = None

    # PRIVATE THINGS: what each phone keeps for itself. When the story
    # switches phones, these are put away for the old phone and the new
    # phone's own ones come out.
    #   chat_history          its chats (and its calls list, kept as "call:" chats)
    #   waiting_chats         its unread chats
    #   contact_choice        first name or nickname, for each person
    #   contact_alias         a different name for a person (set_contact_alias)
    #   phone_messages        the chat on screen
    #   phone_home_wallpaper  its home screen wallpaper
    #   gallery_items         its gallery
    #   phone_battery         its battery level
    #   queued_calls          calls waiting to ring on it
    #   call_numbers          extra numbers in its calls list
    #   InstaGab (its own inbox, saved posts and notifications):
    #   waiting_dms           its unread DMs        ig_dm_teaser    their preview words
    #   ig_unread             the paper plane's red number
    #   ig_pending            the bell's list       ig_activity     the heart's number
    #   ig_saved              its saved posts       ig_dms_queued   DMs already sent to it
    #   ig_seen               pages looked at (their pictures go to its gallery)
    phone_private = [
        "chat_history", "waiting_chats", "contact_choice", "contact_alias",
        "phone_messages", "phone_home_wallpaper", "gallery_items",
        "phone_battery", "queued_calls", "call_numbers",
        "waiting_dms", "ig_dm_teaser", "ig_unread", "ig_pending",
        "ig_activity", "ig_saved", "ig_dms_queued", "ig_seen",
    ]

    # A phone picked up for the first time starts with these.
    def phone_fresh(who):
        battery = phones[who].get("battery")
        return {
            "chat_history": {},
            "waiting_chats": {},
            "contact_choice": {},
            "contact_alias": {},
            "phone_messages": [],
            "phone_home_wallpaper": phones[who].get("home"),
            "gallery_items": [],
            "phone_battery": battery_start_level if battery is None else battery,
            "queued_calls": {},
            "call_numbers": [],
            "waiting_dms": {},
            "ig_dm_teaser": {},
            "ig_unread": 0,
            "ig_pending": [],
            "ig_activity": 0,
            "ig_saved": {},
            "ig_dms_queued": [],
            "ig_seen": [],
        }

    # A phone's private things as they are now, including things added to it
    # while it was put away (a shared picture lands in both galleries).
    def phone_private_of(who):
        things = phone_fresh(who)
        kept = dict(store.phone_stash.get(who) or {})
        if "home" in kept and "phone_home_wallpaper" not in kept:
            kept["phone_home_wallpaper"] = kept["home"]    # saves from before step 4
        for key in phone_private:
            if key in kept:
                things[key] = kept[key]
        return things

    def phone_owner(who):
        if who not in phones:
            raise Exception("phone_owner: '" + str(who) + "' has no phone. Phones are made in game/writer/cast/<id>/.")
        if who == store.phone_owner_now:
            return
        stash = dict(store.phone_stash)
        stash[store.phone_owner_now] = dict((key, getattr(store, key)) for key in phone_private)
        store.phone_stash = stash
        nxt = phone_private_of(who)
        for key in phone_private:
            setattr(store, key, nxt[key])
        store.phone_owner_now = who
        store.phone_frame_file = phones[who]["frame"]
        # A pop-up banner belongs to the phone it came to: it goes when the phone changes.
        # (The message itself still waits in that phone's lists, with its red badge.)
        store.show_notification = False
        store.show_ig_notification = False
        renpy.hide_screen("ig_dm_flash")
        shared_chats_relink()     # the chats this owner shares, seen from this phone
        phone_theme_sync()    # colours change at once, before any screen is drawn

    # ----- picking up and putting down a phone -----
    # The story lines (see the cheat sheet in phone_unlock.rpy):
    #   $ borrow_phone("emma")     pick up her phone: her lock screen shows
    #   $ unlock_phone("emma")     her code is typed in, and the phone opens
    #   $ browse_phone("Put the phone down")   look around freely until the button
    #   $ put_phone_down()         back to the player's own phone
    #   $ become("emma")           the player sees through her eyes (her thoughts)

    # The phone screens that can be open, all closed together.
    phone_app_screens = ("phone_homescreen", "phone_lock", "phone_overlay", "message_list",
                         "message_history", "gallery", "wallpapers", "call_list", "call_dial",
                         "image_preview", "instagab_dm", "phone_keypad", "phone_browse_done")

    def phone_close_screens():
        for name in phone_app_screens:
            renpy.hide_screen(name)
        ig_close_all()

    # True if this phone has a code that hasn't been typed in this time.
    def phone_needs_code(owner=None):
        owner = owner or store.phone_owner_now
        return bool(phones[owner].get("lock_code")) and not store.phone_unlocked.get(owner)

    def borrow_phone(who):
        if who not in phones:
            raise Exception("borrow_phone: '" + str(who) + "' has no phone. Phones are made in game/writer/cast/<id>/.")
        insta_story_waits(tap=True)    # anything left to do on this phone's InstaGab comes first
        phone_close_screens()
        store.phone_in_hand = who
        unlocked = dict(store.phone_unlocked)
        unlocked[who] = False          # a phone that was put down has locked itself
        store.phone_unlocked = unlocked
        store.phone_snooped_visit = False
        phone_owner(who)
        renpy.show_screen("phone_lock")
        renpy.restart_interaction()

    def put_phone_down():
        insta_story_waits(tap=True)    # anything left to do on this phone's InstaGab comes first
        phone_close_screens()
        store.phone_in_hand = phone_first
        phone_owner(phone_first)
        renpy.show_screen("phone_lock")
        renpy.restart_interaction()

    def become(who):
        if find_cast(who) is None:
            raise Exception("become: '" + str(who) + "' is not a character id (CHARACTERS in writer_game_setup.rpy).")
        store.phone_pov = who

    # The code is typed in (shown digit by digit) and the phone opens.
    # A phone with no code just opens.
    def unlock_phone(who=None, auto=False):
        who = who or store.phone_owner_now
        if who != store.phone_owner_now:
            raise Exception("unlock_phone(\"" + str(who) + "\"): that phone isn't in hand. Use borrow_phone(\"" + str(who) + "\") first.")
        if not phone_needs_code(who):
            phone_unlock_done(who)
        elif auto:
            # The code types itself in, one digit at a time.
            renpy.call_screen("phone_keypad", who, True)
        else:
            # The player slides the lock screen and types the code in by hand
            # (the hint box shows it). The story waits until the phone is open.
            if not renpy.get_screen("phone_lock"):
                renpy.show_screen("phone_lock")
            renpy.call_screen("phone_unlock_wait", who)

    # The phone opens: home screen, unlock sound.
    def phone_unlock_done(who):
        unlocked = dict(store.phone_unlocked)
        unlocked[who] = True
        store.phone_unlocked = unlocked
        renpy.play(sound_unlock, channel="sound")
        store.phone_at_end = False
        renpy.hide_screen("phone_keypad")
        renpy.hide_screen("phone_lock")
        renpy.show_screen("phone_homescreen")
        renpy.restart_interaction()

    # The player looks around the phone in hand. A button with these words
    # ends it; the story then carries on (usually with put_phone_down()).
    # The hint box says what to do: hint="..." (names like <emma_nm> work), or
    # if left out, hint_browse_text from core_phone.rpy with the button's words.
    def browse_phone(button_text="Put the phone down", hint=None):
        renpy.hide_screen("phone_overlay")
        if not (renpy.get_screen("phone_homescreen") or renpy.get_screen("phone_lock")):
            renpy.show_screen("phone_lock" if phone_needs_code() else "phone_homescreen")
        old_hint = store.hint_free_roam
        old_step = store.hint_step_at
        press = store.hint_browse_text % fill_names(button_text)
        if isinstance(hint, (list, tuple)):
            # Step by step: the steps, then "press the button" at the end. A last
            # step with no screen can't tell when it is done, so the button goes
            # into its own words instead.
            steps = [hint_step(x) if isinstance(x, str) else x for x in hint]
            if steps and not steps[-1].get("screen"):
                last = dict(steps[-1])
                last["text"] = last["text"] + " Then press \"" + fill_names(button_text) + "\"."
                steps[-1] = last
                set_free_roam_hint(steps)
            else:
                set_free_roam_hint(steps + [hint_step(press)])
        else:
            store.hint_free_roam = hint if hint else press
            store.hint_step_at = 0
        store.phone_browsing = True
        try:
            renpy.call_screen("phone_browse_done", button_text)
        finally:
            store.hint_free_roam = old_hint
            store.hint_step_at = old_step
            store.phone_browsing = False
        for name in ("message_list", "message_history", "gallery", "wallpapers", "call_list", "image_preview", "phone_keypad"):
            renpy.hide_screen(name)
        ig_close_all()

    # SNOOPING: reading an unopened chat on someone else's phone gives the
    # person looking (phone_pov) one point on their "_snooping" counter
    # (sam_snooping in writer_counters.rpy), once per visit.
    def phone_snoop(chat_name):
        if store.phone_owner_now == store.phone_pov or store.phone_snooped_visit:
            return
        ident = str(store.phone_pov) + "_snooping"
        store.phone_snooped_visit = True
        if ident in counter_defs:
            change_counter(ident, 1, why="read an unopened chat on " + str(store.phone_owner_now) + "'s phone")

    # SAVE TO MY PHONE: a picture or video on someone else's phone is copied
    # into the gallery of the person looking (phone_pov). The original stays.
    def phone_viewer_item(img, video, length):
        key = video or img
        for item in store.gallery_items:
            try:
                if gallery_key(item) == key:
                    return dict(item)
            except Exception:
                pass
        return {"image": img, "video": video, "thumb": None, "length": length, "who": store.phone_owner_now}

    def phone_has_saved(img, video):
        key = video or img
        for item in phone_private_of(store.phone_pov)["gallery_items"] if store.phone_pov != store.phone_owner_now else store.gallery_items:
            try:
                if gallery_key(item) == key:
                    return True
            except Exception:
                pass
        return False

    def save_to_my_phone(img, video=None, length=None):
        who = saved_picture_sender(img, video)
        phone_gallery_add(store.phone_pov, phone_viewer_item(img, video, length))
        saved_picture_record(video or img, who)
        renpy.restart_interaction()

    # ----- remembering saved pictures -----
    # Every "Save to my phone" is remembered in saved_pictures: the picture,
    # who first sent or posted it, whose phone it came from, who saved it and
    # the day. What a save does to the counters, and whether the picture is
    # risky to keep, is set per sender in saved_picture_effects
    # (core_gallery_and_video.rpy).

    # Who first sent or posted the picture on screen: from the gallery of the
    # phone in hand, or the DM it is in, or the InstaGab post it belongs to.
    def saved_picture_sender(img, video=None):
        key = video or img
        for item in store.gallery_items:
            try:
                if gallery_key(item) == key and item.get("who"):
                    return item.get("who")
            except Exception:
                pass
        try:
            dm = viewer_dm_info(img)
            if dm:
                return dm["who"]
        except Exception:
            pass
        view = getattr(store, "ig_comments_view", None)
        if view:
            return view[0]
        return None

    def saved_picture_record(key, who):
        by = store.phone_pov
        for old in store.saved_pictures:
            if old.get("key") == key and old.get("by") == by:
                return      # each picture only counts once
        store.saved_pictures.append({"key": key, "who": who, "from_phone": store.phone_owner_now,
                                     "by": by, "day": counter_day()})
        renpy.write_log("SAVED picture %s (from %s, on %s's phone) by %s", key, who, store.phone_owner_now, by)
        effect = saved_picture_effects.get(who) if who else None
        if not effect:
            return
        family = effect.get("consent")
        if family and consent_state(family) == "no":
            return      # the player said "Not for me": the save works, the counters don't move
        changes = effect.get("change") or {}
        if changes:
            apply_counter_changes(changes, why="saved a picture from " + str(who))

    # For story files ------------------------------------------------------
    # saved_from("clyde")             how many of Clyde's pictures Sam has saved (0 if none)
    # saved_picture("clyde_dm_1")     True if Sam has saved that picture (its file
    #                                 name, with or without the folder and the .jpg)
    # risky_pictures()                how many risky pictures are on Sam's phone right now
    # risky_pictures("tammy")         ... only the ones that came from Tammy
    # "by" / "owner" pick someone other than Sam (the first phone).

    def _saved_name_matches(key, name):
        if not key or not name:
            return False
        if key == name:
            return True
        base = str(key).replace("\\", "/").split("/")[-1]
        return base == name or base.rsplit(".", 1)[0] == name

    def saved_from(who, by=None):
        by = by or phone_first
        return len([s for s in store.saved_pictures if s.get("who") == who and s.get("by") == by])

    def saved_picture(name, by=None):
        by = by or phone_first
        for s in store.saved_pictures:
            if s.get("by") == by and _saved_name_matches(s.get("key"), name):
                return True
        return False

    def risky_pictures(who=None, owner=None):
        owner = owner or phone_first
        if owner == store.phone_owner_now:
            items = store.gallery_items
        else:
            items = phone_private_of(owner)["gallery_items"]
        here = set()
        for item in items:
            try:
                here.add(gallery_key(item))
            except Exception:
                pass
        count = 0
        for s in store.saved_pictures:
            if s.get("by") != owner or s.get("key") not in here:
                continue
            if who and s.get("who") != who:
                continue
            effect = saved_picture_effects.get(s.get("who")) or {}
            if effect.get("risky"):
                count += 1
        return count

    # ----- shared chats -----

    # The name a shared chat is kept under, or None when it is not shared
    # (one of the two has no phone file, like Tammy or the office).
    def shared_chat_key(a, b):
        if a and b and a != b and a in phones and b in phones:
            return "+".join(sorted([str(a), str(b)]))
        return None

    # Lines kept as "them" (the other person) are given the other person's
    # real id, so the line reads right from either phone.
    def _shared_fix_them(hist, other):
        for m in hist:
            if isinstance(m, dict) and m.get("from") == "them":
                m["from"] = other
        return hist

    # The shared chat between the phone in hand and cid, made the first time
    # it is needed and put into this phone's chat list. None if not shared.
    def shared_chat_link(cid):
        me = store.phone_owner_now
        key = shared_chat_key(me, cid)
        if key is None:
            return None
        hist = store.shared_chats.get(key)
        if hist is None:
            # Anything either phone already had in this chat is kept.
            hist = _shared_fix_them(list(store.chat_history.get(cid) or []), cid)
            theirs = (store.phone_stash.get(cid) or {}).get("chat_history", {}).get(me)
            if theirs:
                hist.extend(_shared_fix_them(list(theirs), me))
            shared = dict(store.shared_chats)
            shared[key] = hist
            store.shared_chats = shared
        store.chat_history[cid] = hist
        return hist

    # After switching phones: this phone's chat list shows the shared chats
    # its owner is part of.
    def shared_chats_relink():
        me = store.phone_owner_now
        for key, hist in store.shared_chats.items():
            pair = key.split("+")
            if me in pair:
                other = pair[1] if pair[0] == me else pair[0]
                store.chat_history[other] = hist

    # SAVES FROM BEFORE THIS CHANGE called the phones "mc" and "wife". A save
    # like that is moved over to the new names when it loads.
    phone_old_names = {"mc": "the player", "wife": "emma"}

    def _phone_after_load():
        def rename(who):
            new = phone_old_names.get(who, who)
            if new == "the player":
                new = phone_first
            return new if new in phones else phone_first
        store.phone_owner_now = rename(store.phone_owner_now)
        stash = {}
        for who, data in store.phone_stash.items():
            stash[rename(who)] = data
        store.phone_stash = stash
        store.phone_frame_file = phones[store.phone_owner_now]["frame"]

    config.after_load_callbacks.append(_phone_after_load)

# THEMES. A phone can give any setting from core_phone.rpy or core_chats.rpy
# another value, with phone_look in its own file. The settings it does not list
# keep the standard values. The right set is put in place before every screen,
# so it also holds after a load or a roll back.
init 10 python:
    def _phone_theme_setup():
        keys = set()
        for ph in phones.values():
            keys.update(ph.get("theme", {}).keys())
        base = {}
        for k in keys:
            if not hasattr(store, k):
                raise Exception("phone_look: the setting '" + k + "' does not exist (check the spelling in game/writer/cast/<id>/).")
            base[k] = getattr(store, k)
            # Every setting is marked "fixed" (a define, or std()), and Ren'Py
            # draws a fixed setting once and never looks at it again. A setting a
            # phone changes must NOT be fixed, or that phone would keep showing
            # the standard one (like a black chat background on Emma's phone).
            # Settings no phone changes stay fixed.
            renpy.not_const(k)
        return keys, base

    phone_theme_keys, phone_theme_base = _phone_theme_setup()
    phone_theme_now = [None]    # nothing put in place yet: the first screen does it

    # It checks the real colours every time (not just whose phone it was last
    # time), so a load, a roll back or a reload can never leave one phone in
    # another phone's colours.
    def phone_theme_sync():
        who = store.phone_owner_now
        theme = phones[who].get("theme", {})
        for k in phone_theme_keys:
            want = theme.get(k, phone_theme_base[k])
            if getattr(store, k) is not want:
                setattr(store, k, want)
        phone_theme_now[0] = who

    config.interact_callbacks.append(phone_theme_sync)
