##############################################################################
# chat_helpers.rpy - THE LINES YOU WRITE IN A CHAT (engine)
#
# ENGINE FILE: don't edit. An engine update replaces the whole engine folder.
# Settings: writer/settings/ (yours) and engine/phone/settings/ (standard values).
#
# You never need to change this file, but the cheat sheet below is worth
# reading: it lists every kind of line a chat can have.
#
# CHEAT SHEET FOR WRITERS
# -----------------------
# Inside play_chat([ ... ]), write one line per message, each ending with a comma:
#
#   them("Hey honey!"),                       the other person sends a message
#   me("Hi babe."),                           the phone's owner sends a message (on Sam's
#                                             phone that is Sam; on Emma's phone, Emma)
#   person("alex", "Welcome Megan."),         a group chat: Alex's name shows above the bubble
#   person("sam", "Good evening all."),       the player in a group chat (green, on the right)
#   them_pic("emma_1", "Come and get me."),   the other person sends a picture (the words are optional)
#   them_pic_note("what the picture shows"),  a stand-in picture box with your description, for when the real image doesn't exist yet (me_pic_note for Sam)
#   me_pic("selfie_1"),                       the phone's owner sends a picture
#   person_pic("alex", "megan_1"),            someone in a group chat sends a picture
#   them_video("emma_goodnight"),             the other person sends a video
#   them_video("emma_goodnight", caption="Miss you xx"),   the same, with words under it
#   me_video("sam_clip"),                     the phone's owner sends a video
#   think("She's doing that thing again."),   a private thought on a card; waits for a click
#                                             (always the player's thought, whoever's phone it is)
#   think("...", name="alex"),                a thought labelled with someone else's name
#   notice("Megan has joined the chat"),      a grey line in the middle of the chat
#   seen(),                                   the other person reads your messages but doesn't
#                                             answer: your grey ticks turn blue (read_ticks.rpy)
#   add_mins(5),                              a grey "5 minutes later" line; the clock moves on 5 minutes
#   look_at("clyde_dm_1", "Jesus.", "Why am I still looking?"),
#                                             a picture opens big, with the player's thoughts
#                                             on it one click at a time, then closes
#   delete_mine(),                            the phone's owner deletes what they sent in THIS chat
#                                             (it vanishes from this phone only; the other person
#                                             already saw it). delete_mine(last=1): only the last one.
#                                             For a chat that lives on one phone: an InstaGab DM, or
#                                             someone with no phone of their own.
#   delete_chat(),                            the same, but BOTH sides: what the owner sent AND
#                                             the other person's replies since the chat opened.
#                                             Older messages (from before it opened) stay.
#   delete_theirs(),                          the OTHER person deletes what they sent in this chat.
#   marks=True                                on any of the three: each message turns into a grey
#                                             "This message was deleted" mark, seen by both sides,
#                                             instead of vanishing: delete_mine(marks=True)
#   choice([ option("..."), option("...") ]), reply buttons: the player picks what Sam sends
#                                             (the full guide is at the top of chat_choices.rpy)
#   if_counter("bethany_to_sam", at_least=4,  the chat looks at a counter at THIS moment and
#       then=[ them("...") ],                 plays one set of lines or the other. Use at_least=4
#       otherwise=[ them("...") ]),           (4 or more) or below=4 (under 4). otherwise= is optional.
#
# PICTURES AND VIDEOS are always written as their short name. The names and
# their files are in writer_pictures_and_videos.rpy. A video's file, thumbnail
# and length all come from its name there.
#
# NAMES. The player chooses everyone's names at the start. In any chat text
# (and in think and notice lines) write a token and the game fills it in:
#   <emma_nm>   first name       <emma_nk>    nickname (or first name)
#   <emma_sn>   surname          <emma_full>  first name and surname
#   Example:  them("Hey <sam_nk>, are you coming?")
# The word before the underscore is the character's id (writer_game_setup.rpy,
# section CHARACTERS). A token with an id that doesn't exist gives a clear
# error.
# In group chats, person("alex", ...) shows Alex's chosen first name above the
# bubble. A name that is not a character id (like "Boss") is shown as written.
#
# EMOJI. Write the emoji's name between colons anywhere in chat text:
#   them("Hey you :smile: :heart:")
# Every picture in game/engine/phone/emoji is an emoji, named after its file
# (smile.png is :smile:). To add a new one, put a PNG in that folder and use it.
# A name that doesn't exist gives a clear error listing the ones that do.
# The size is emoji_size in core_chats.rpy.
#
# You never write typing dots, pauses or times. The game works them out from
# the length of each message (core_chats.rpy, section SPEED).
#
# Optional extras on any line:
#   time="19:30"        sets the clock to this time on this message. Only for
#                       small corrections on the same day: moving to another
#                       time of day, or past midnight, is done in the day file.
#   pause=3.0           how long this message stays before the next one
#   typing_pause=5.0    how long the typing dots show before this message
#
# Square brackets [ ] and curly braces { } in your text are shown as written.
# Don't create a Ren'Py Character called me, them, person, think, notice or
# add_mins: it would replace the line of the same name.
##############################################################################

init python:

    # Stops [ and { in a writer's text from being read as Ren'Py code.
    def chat_clean(text):
        return str(text).replace("[", "[[").replace("{", "{{")

    # Chat text as the writer typed it: the name tokens are filled in, then
    # the text is made safe to show.
    def chat_text(text):
        text = str(text)
        if "{image=emoji_" in text:      # already done once, leave it alone
            return text
        if insta_starting():             # the cast files: names are filled in later, when shown
            return text
        return emoji_fill(chat_clean(fill_names(text)))

    # WHO "ME" IS: the owner of the phone on screen. On the player's own phone
    # that is the player; on Emma's phone it is Emma. "Me" sends the right-hand
    # bubbles, the me(...) lines and the reply buttons.
    # (While a phone's old chats are being filled in, it is that phone's owner.)
    def phone_me():
        return getattr(store, "phone_setting_up", None) or getattr(store, "phone_owner_now", None) or player_id

    # True if this sender is the phone's owner, so the bubble goes on the right.
    def is_player(sender):
        return str(sender).lower() == str(phone_me()).lower()

    # ----- the one message builder -----
    # Every message line the writer types is made here.
    #   sender       "them", the player's id, or a character id or name in a group
    #   group_name   if given, a name shows above the bubble (group chats)
    #   extra        the optional extras: time=, pause=, typing_pause= ...
    def chat_message(sender, text=None, image=None, video=None, thumb=None,
                     group_name=None, extra=None):
        d = {"from": sender}
        if group_name and not is_player(sender):
            d["name"] = chat_clean(speaker_name(group_name))
        if image:
            d["image"] = image
        if video:
            d["video"] = video
        if thumb:
            d["thumb"] = thumb
        if text:
            d["text"] = chat_text(text)
        if extra:
            d.update(extra)
        return d

    # Looks up a video's short name in video_clips (writer_pictures_and_videos.rpy)
    # and gives back (file, thumbnail, length). A name that isn't listed there
    # is used as a file path, with the thumbnail and length given in the line.
    def video_info(name, thumb, length):
        clip = video_clips.get(name)
        if clip is None:
            return name, thumb, length
        return clip[0], (thumb or clip[1]), (length if length is not None else clip[2])

    # ----- the lines the writer uses (see the cheat sheet) -----

    def them(text, **kw):
        return chat_message("them", text=text, extra=kw)

    def me(text, **kw):
        return chat_message(phone_me(), text=text, extra=kw)

    def person(who, text, **kw):
        return chat_message(who, text=text, group_name=who, extra=kw)

    def them_pic(image, caption=None, **kw):
        return chat_message("them", text=caption, image=image, extra=kw)

    def me_pic(image, caption=None, **kw):
        return chat_message(phone_me(), text=caption, image=image, extra=kw)

    # A STAND-IN PICTURE for when the real image doesn't exist yet. It shows a grey
    # picture-shaped box with your description written inside it. Tap it and it opens
    # big like any picture. Replace it with them_pic / me_pic when the image is ready.
    #   them_pic_note("Tammy in the kitchen, robe open, one hand low on her stomach")
    #   me_pic_note("Sam in the bathroom mirror, shirt off", "Your turn.")
    def pic_placeholder(description):
        return Fixed(Solid("#3b3b3f"),
                     Text(chat_clean(str(description)), size=chat_text_size - 2, color="#d8d8de",
                          italic=True, xalign=0.5, yalign=0.5, text_align=0.5, xmaximum=thumbnail_width - 40),
                     xysize=(thumbnail_width, 330))

    def them_pic_note(description, caption=None, **kw):
        return chat_message("them", text=caption, image=pic_placeholder(description), extra=kw)

    def me_pic_note(description, caption=None, **kw):
        return chat_message(phone_me(), text=caption, image=pic_placeholder(description), extra=kw)

    def person_pic(who, image, caption=None, **kw):
        return chat_message(who, text=caption, image=image, group_name=who, extra=kw)

    def them_video(video, thumb=None, caption=None, **kw):
        file, thumb, length = video_info(video, thumb, kw.pop("length", None))
        if length is not None:
            kw["length"] = length
        return chat_message("them", text=caption, video=file, thumb=thumb, extra=kw)

    def me_video(video, thumb=None, caption=None, **kw):
        file, thumb, length = video_info(video, thumb, kw.pop("length", None))
        if length is not None:
            kw["length"] = length
        return chat_message(phone_me(), text=caption, video=file, thumb=thumb, extra=kw)

    # With no name the thought is labelled with the player's own name, even
    # on someone else's phone (Sam snooping on Emma's phone thinks as Sam).
    # After become("emma") it is Emma's thought instead.
    # name="" gives a thought with no name, and name="alex" labels it with Alex.
    def think(text, name=None, **kw):
        who = (getattr(store, "phone_pov", None) or player_id) if name is None else name
        shown_name = chat_clean(speaker_name(who)) if who else None
        d = {"kind": "thought", "text": chat_text(text), "name": shown_name, "who": who}
        d.update(kw)
        return d

    def notice(text, **kw):
        d = {"kind": "system", "from": "system", "text": chat_text(text), "pause": system_line_pause}
        d.update(kw)
        return d

    # add_mins(5) shows "5 minutes later". add_mins(5, "Later that evening")
    # shows your own words instead.
    def add_mins(minutes, text=None, **kw):
        if text is None:
            if minutes == 1:
                text = "1 minute later"
            else:
                text = "%d minutes later" % minutes
        d = {"kind": "skip", "minutes": minutes, "text": chat_text(text)}
        d.update(kw)
        return d

    # A picture opens big, with thoughts on it (see the cheat sheet at the top).
    def look_at(image, *thoughts, **kw):
        d = {"kind": "look", "image": image, "thoughts": [chat_text(t) for t in thoughts]}
        d.update(kw)
        return d

    # The phone's owner deletes what they sent since this chat was opened (or only
    # the last few: last=1). See the cheat sheet at the top.
    def delete_mine(last=None, marks=False, **kw):
        d = {"kind": "delete", "last": last, "marks": marks}
        d.update(kw)
        return d

    # The OTHER person deletes what they sent since this chat was opened (or the last few).
    def delete_theirs(last=None, marks=False, **kw):
        d = {"kind": "delete", "last": last, "marks": marks, "theirs": True}
        d.update(kw)
        return d

    # The phone's owner wipes this chat back to how it was when it was opened: their
    # own messages AND the other person's replies go. Older messages stay.
    def delete_chat(marks=False, **kw):
        d = {"kind": "delete", "last": None, "everyone": True, "marks": marks}
        d.update(kw)
        return d

    # A check inside a chat. The counter is read when the chat reaches this line,
    # so it sees every change made earlier in the same chat.
    def if_counter(counter, at_least=None, below=None, then=None, otherwise=None):
        return {"kind": "if", "counter": counter, "at_least": at_least, "below": below,
                "then": then if then is not None else [],
                "otherwise": otherwise if otherwise is not None else []}

    # ----- timing (used by play_chat in phone.rpy) -----

    # How long the typing dots show before a message.
    def chat_typing_seconds(msg):
        if msg.get("typing_pause") is not None:
            return msg["typing_pause"]
        length = chat_len(msg.get("text") or "")
        return max(chat_typing_min, min(chat_typing_max, length * chat_typing_per_char))

    # How long a message stays before the next one.
    def chat_read_seconds(msg):
        if msg.get("pause") is not None:
            return msg["pause"]
        length = chat_len(msg.get("text") or "")
        return max(chat_read_min, min(chat_read_max, length * chat_read_per_char))

    # Moves the phone's clock on during a chat. The minute only changes once a
    # full game minute has built up.
    def chat_tick(state, seconds):
        state["left"] += seconds * chat_clock_speed
        whole = int(state["left"] // 60)
        if whole > 0:
            advance_phone_time(minutes=whole)
            state["left"] -= whole * 60

    # A writer set time="..." on this message: the clock jumps to it.
    def chat_snap(state, hhmm):
        h, m = [int(p) for p in str(hhmm).split(":")]
        passed = (h * 60 + m) - (store.game_hour * 60 + store.game_minute)
        set_phone_time(h, m, store.game_day, store.game_month, store.game_year)
        battery_pass(passed)
        state["left"] = 0.0

    # ----- the check, with plain-English errors -----
    # Runs before a chat plays. A mistake in a line stops the game with a
    # message saying which chat, which line, and what is wrong.

    def chat_check_if(msg, chat_name, path, number, where):
        if msg.get("counter") not in counter_defs:
            counter_unknown(msg.get("counter"), where + ", if_counter")
        if msg.get("at_least") is None and msg.get("below") is None:
            raise Exception(where + " is an if_counter with no test. Add at_least=4 (4 or more) or below=4 (under 4).")
        for key in ("at_least", "below"):
            v = msg.get(key)
            if v is not None and (isinstance(v, bool) or not isinstance(v, (int, float))):
                raise Exception(where + ": " + key + "= needs a number, like " + key + "=4.")
        for key in ("then", "otherwise"):
            lines = msg.get(key)
            if not isinstance(lines, list):
                raise Exception(where + " has " + key + "= but it is not a list. Write it as " + key + "=[ ... ] with each line ending in a comma.")
            chat_check(lines, chat_name, "%s, message %d, %s" % (path, number, key))

    def chat_check(messages, chat_name, path=""):
        if not isinstance(messages, (list, tuple)):
            raise Exception("Chat '%s'%s: the messages must be a list inside [ ]." % (chat_name, path))

        for number, msg in enumerate(messages, 1):
            where = "Chat '%s'%s, message %d" % (chat_name, path, number)

            if not isinstance(msg, dict):
                raise Exception(where + " is not a message. Each line must look like them(\"text\") or me(\"text\") and end with a comma.")

            kind = msg.get("kind")
            if kind in ("typing", "read"):
                continue

            if kind == "look":
                if not msg.get("image") or not renpy.has_image(msg["image"]):
                    raise Exception(where + ": look_at(\"" + str(msg.get("image")) + "\"): there is no picture with that name. Use a short name from writer_pictures_and_videos.rpy.")
                continue

            if kind == "delete":
                last = msg.get("last")
                if last is not None and (isinstance(last, bool) or not isinstance(last, int) or last < 1):
                    raise Exception(where + ": delete_mine(last=...) needs a whole number of 1 or more, like delete_mine(last=1).")
                continue

            if kind == "skip":
                if not isinstance(msg.get("minutes"), (int, float)):
                    raise Exception(where + " needs a number of minutes, like add_mins(5).")
                continue

            if kind in ("thought", "system"):
                if not msg.get("text"):
                    raise Exception(where + " has no text.")
                continue

            if kind == "choice":
                chat_check_choice(msg, chat_name, path, number, where)
                continue

            if kind == "if":
                chat_check_if(msg, chat_name, path, number, where)
                continue

            if not msg.get("from"):
                raise Exception(where + " has no sender.")

            if not (msg.get("text") or msg.get("image") or msg.get("video")):
                raise Exception(where + " has no text, picture or video.")

            if msg.get("change") is not None:
                if not isinstance(msg["change"], dict):
                    raise Exception(where + " has change= but it is not written as { }. Example: change={\"sam_horny\": 3}")
                counters_check_changes(msg["change"], where)

            time_text = msg.get("time")
            if time_text:
                ok = False
                try:
                    h, m = [int(p) for p in str(time_text).split(":")]
                    ok = (0 <= h < 24 and 0 <= m < 60)
                except Exception:
                    ok = False
                if not ok:
                    raise Exception(where + " has a time that is not like \"21:30\".")


##############################################################################
# EMOJI (engine)
# Every PNG in game/engine/phone/emoji is an emoji: smile.png is written :smile:
# in any chat text. Picked up when the game starts.
##############################################################################

init 1 python:
    import re

    emoji_names = []

    def emoji_load():
        folder = "engine/phone/emoji/"
        for f in renpy.list_files():
            if f.startswith(folder) and f.lower().endswith(".png") and "/" not in f[len(folder):]:
                name = f[len(folder):-4].lower()
                emoji_names.append(name)
                renpy.image("emoji_" + name, im.Scale(f, emoji_size, emoji_size))
        emoji_names.sort()

    # Swaps :name: for the picture. Runs after the text is made safe.
    def emoji_fill(text):
        if ":" not in text:
            return text
        def swap(m):
            name = m.group(1).lower()
            if name in emoji_names:
                return "{image=emoji_" + name + "}"
            if name[0].isalpha():
                raise Exception("The chat text has ':" + m.group(1) + ":' but there is no emoji with that name. The emoji are: " + ", ".join(emoji_names) + ".")
            return m.group(0)
        return re.sub(r":([A-Za-z0-9_]+):", swap, text)

    # Length of a message for typing and reading time: a picture counts as one letter.
    def chat_len(text):
        return len(re.sub(r"\{image=[^}]*\}", "x", str(text)))

    emoji_load()
