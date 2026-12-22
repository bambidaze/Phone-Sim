##############################################################################
# instagab.rpy - INSTAGAB, THE PICTURE-SHARING APP (engine)
#
# ENGINE FILE: don't edit. An engine update replaces the whole engine folder.
# Settings: writer/settings/ (yours) and engine/phone/settings/ (standard values).
#
# A writer never needs to open this file:
#   - the look, sizes, colours and wording are in core_instagab.rpy
#   - the people, their bios and the pictures they start with are in
#     writer/cast/<id>/ (one file per person)
#   - the lines a writer types (insta_...) are in insta_helpers.rpy, and the
#     guide to them is writer/cast/ig_template.rpy
#
# HOW A PLAYER MOVES AROUND
#   InstaGab icon (home screen) -> Sam's feed (the first page, like the real app)
#   On a post in the feed:
#       tap the picture         -> the big picture (tap again to close)
#       tap the name or avatar  -> that person's profile
#       tap the heart           -> likes it (turns red, +1 like). Tap again to unlike.
#       tap the ribbon          -> saves it (tap again to un-save)
#       tap the speech bubble, "View all comments" or "Add a comment..."
#                               -> the comments page opens (the « button closes it)
#                                  On the page: the caption is at the top, then the picture (tap it
#                                  to see it big, tap again to come back). The newest comment sits
#                                  between two gold lines, the older ones below it. Tap a name for
#                                  their profile (« comes back here).
#   tap Sam's avatar (bottom bar) -> Sam's profile
#   tap a picture on a profile    -> the big picture
#   tap the paper plane (top right of the feed) -> Sam's messages
#   tap the home icon           -> back to the feed
#   « button                    -> one step back (from the feed it leaves the app)
#   circle button               -> the phone's home screen
#   tap the bell (bottom bar)   -> the pending list: everything waiting for Sam (DMs,
#                                  friend requests, likes, comments, mentions), oldest first.
#                                  A DM opens its chat, a friend request opens its card.
#   tap Follow / Following      -> on someone's profile: follows or unfollows them. The game
#                                  remembers it (ig_follows("bethany") in the story), and
#                                  Sam's feed shows the posts of the people he follows.
# Only drawn for now (they do nothing when tapped): search, the plus, the
# menu, the paper plane on a post, the dots on a post, and the two buttons on
# Sam's own profile.
##############################################################################


##############################################################################
# WHAT IS SAVED WITH THE GAME (the story changes these with the insta_ lines)
##############################################################################

default ig_online = {}        # {character id: True or False}: the green or red circle
default ig_unread = 0         # the red number on the paper plane (0 = no badge, over 9 shows 9+)
default ig_activity = 0       # the red number on the heart in the bottom bar (clears when Sam leaves InstaGab)
default ig_activity_new = 0   # (no longer used by the game itself; kept so older saves still load)
default ig_scene_hint = ""    # the writer's own hint words for the scene the story is waiting in
default ig_comments_view = None   # (who, key) of the post whose comments page is open, or None (the hint box reads it)
default ig_pills_open = False     # True once Sam has tapped "Add a comment..." and the comment pills are showing
default ig_tap_wait = False       # True while the scene is over and the page waits for a tap to go on (the hint box reads it)
default ig_follow_changes = {}   # {character id: True or False}: the people Sam has followed or unfollowed since the game began. Anyone not here follows the starting list (follows= in that person's file, writer/cast/<id>/)
default ig_pending = []       # everything waiting for Sam, oldest first (the bell's list): [{"kind": "dm", "who": "tammy", "chat": "label", "text": "words", "image": ""}, ...]
default ig_liked = {}         # (from before likes were kept by name; moved into ig_likes when a save loads)
default insta_post_extra = {}   # what the story's insta_ lines added to a post: {picture: {"comment_thought": ..., "on_like": ...}} (insta_helpers.rpy)
default insta_todo = []         # what the story offered since the last insta_wait (insta_helpers.rpy)
default insta_return_dms = []   # DM labels from insta_dm / insta_reply_dm / insta_when_liked: their chat goes back to where the player was
default ig_comment_dms = {}     # {post key: [dm, ...]}: DMs set off by a comment, waiting for that comment's replies to land
default insta_called_dm = False  # True while a DM chat opened by ig_dm_go is playing (it returns when done)
default ig_likes = {}         # {"bethany:a0": ["clyde", "sam"]}: who likes each post now, oldest first (everyone sees it)
default ig_unlikes = {}       # {"bethany:a0": ["sam"]}: who liked a post and then took it back
default ig_like_done = []     # ["sam|bethany:a0"]: likes whose on_like reaction has happened (once each)
default ig_like_dm_queue = [] # [(time, (who, chat, words))]: DMs a like has set off, waiting to arrive
default ig_saved = {}         # the posts Sam has saved
default ig_added = {}         # {character id: [posts the story has added, oldest first]}
default ig_deltas = {}        # {character id: {"followers": +3, "following": +1}}: changes to the starting numbers
default ig_seen = []          # whose pages Sam has looked at since he last left InstaGab (their pictures reach the Gallery when he leaves)
default ig_seq = 0            # counts the posts the story adds, so the feed knows which is newest
default ig_added_comments = {}  # {"emma:s0": [("sam", "words"), ("tammy", "words")]}: comments made during the game, oldest first
default ig_comment_thoughts_seen = []   # ["sam|tammy:s0"]: whose "comment_thought" on which post has shown (ig_saw_comment_thought)
default ig_comment_offer = {}   # {"emma:s0": [options]}: the menu Sam has now, once he has started commenting on a post
default ig_dms_queued = []      # the DM chats already put in Sam's inbox by a comment (so the story does not send them twice)
default ig_scene_waiting = False  # True while the story waits for Sam to tap the InstaGab icon (the red circle)
default ig_browsing = False     # True while the day file is giving Sam time to browse (day_one.rpy, d1_emma_post)
default ig_end_pending = False  # a comment that ends the browsing is waiting for its replies to land
default ig_reply_ready_at = 0.0 # the clock time when the next queued reply may land
default ig_reply_last = ""      # the words of the last comment on screen (its reading time delays the next reply)
default ig_reply_queue = []     # replies waiting to drop in: [("emma:s0", "tammy", "words"), ...]
default ig_reply_then = {}      # {"emma:s0": [options]}: the menu to show once the queued replies are in
default chat_app = "whatshup" # which app the chat on screen belongs to: "whatshup" or "instagab" (a DM)
default waiting_dms = {}      # DMs waiting to be read: {contact id: label of the chat}
default ig_dm_teaser = {}     # the words shown for a waiting DM: {contact id: "Are you up?"}
default show_ig_notification = False   # the InstaGab banner is showing
default ig_banner = {}        # what that banner says


# comment_option(...) is made early, so profile files can use it when they load.
init -5 python:
    # One choice in the comment menu.
    #   text      the comment Sam posts (the whole sentence)
    #   label     the short word on the pill (leave it out to use the text)
    #   change    counters to move, like a chat reply: {"tammy_to_sam": 1}
    #   remember  a name to remember the choice by (see remembered_choice_is)
    #   value     what to remember it as (leave it out to use the label)
    #   replies   comments that drop in afterwards: [("tammy", "words"), ...]
    #   then      the menu Sam gets next, once the replies are in: [comment_option(...), ...]
    #   dm        a DM that lands in Sam's inbox as soon as he posts this, if the story has
    #             nothing left to play: dm=("tammy", "tammy_dm_night1", "words in the inbox")
    #   ends_browsing   True: when the replies have landed, the day file's browsing time ends at
    #             once (only while the day file is giving Sam time to browse)
    #   when      optional: the pill only shows once an earlier choice was this value, for
    #             example when=("emma_abs_comment", "racy"). Leave it out and it always shows.
    def comment_option(text, label=None, change=None, remember=None, value=None, replies=None, then=None, dm=None, ends_browsing=False, when=None):
        if not isinstance(text, str) or not text.strip():
            raise Exception("comment_option needs the comment's words first, in quotes, like comment_option(\"Lovely!\").")
        if replies is not None and not isinstance(replies, (list, tuple)):
            raise Exception("comment_option(\"" + text + "\"): replies= needs a list like [(\"tammy\", \"words\")].")
        if then is not None and not isinstance(then, (list, tuple)):
            raise Exception("comment_option(\"" + text + "\"): then= needs a list of comment_option(...) lines.")
        if when is not None and not (isinstance(when, (list, tuple)) and len(when) == 2):
            raise Exception("comment_option(\"" + text + "\"): when= needs two parts: the remembered name and its value, like when=(\"emma_abs_comment\", \"racy\").")
        return {"text": text, "label": label or text, "change": change, "remember": remember,
                "value": (label or text) if value is None else value,
                "replies": list(replies or []), "then": list(then or []), "dm": dm,
                "ends_browsing": ends_browsing, "when": tuple(when) if when else None}

    # WHAT A LIKE SETS OFF (a post's "on_like", one per person who might like it):
    #     "on_like": {"sam": like_reaction(change={"sam_to_bethany": 1},
    #                                      remember="sam_liked_glam",
    #                                      dm=("bethany", "bethany_dm_glam", "Oh, what did you like the most?"))},
    #   change    counters to move
    #   remember  a name to remember it by (its value is "liked"); or just ask liked("sam", "bethany_glam")
    #   dm        a DM that arrives dm_delay seconds later. Only while the player is free to
    #             look around (browse_phone, or once the written story is over), like a
    #             comment's dm=. Its chat label ends by jumping back to the browsing.
    #   dm_delay  seconds before it arrives (ig_like_dm_delay in core_instagab.rpy if left out)
    # It happens once: the first time that person likes the post.
    def like_reaction(change=None, remember=None, dm=None, dm_delay=None):
        if dm is not None and not (isinstance(dm, (list, tuple)) and len(dm) == 3):
            raise Exception("like_reaction: dm= needs three parts: (\"bethany\", \"chat_label\", \"the words in the inbox\").")
        return {"change": change, "remember": remember, "dm": tuple(dm) if dm else None, "dm_delay": dm_delay}

    # ------------------------------------------------------------------
    # THE PEOPLE ON INSTAGAB: one file each in game/writer/cast/<id>/ (ig_emma.rpy...).
    # Each file has one ig_page(...) line. See writer/cast/ig_template.rpy.
    # ------------------------------------------------------------------
    ig_people = {}          # character id -> their page (filled in by ig_page)
    ig_feed_from = {}       # character id -> whose posts are in their feed at the start
    ig_dm_items = []        # extra rows on the player's InstaGab messages page

    def ig_page(who, bio="", followers=0, following=0, posts=None, follows=None, inbox=None, name=None, handle=None):
        if not isinstance(who, str) or not who:
            raise Exception("ig_page needs the character's id first, in quotes, like ig_page(\"emma\", ...).")
        if who in ig_people:
            raise Exception("ig_page: there are two InstaGab pages for '" + who + "'. Each person has one file in game/writer/cast/<id>/.")
        if posts is not None and not isinstance(posts, (list, tuple)):
            raise Exception("ig_page(\"" + who + "\"): posts= needs a list, like posts=[{...}, 2, 3].")
        if follows is not None and not isinstance(follows, (list, tuple)):
            raise Exception("ig_page(\"" + who + "\"): follows= needs a list of ids, like follows=[\"emma\", \"tammy\"].")
        page = {"id": who, "bio": bio, "followers": followers, "following": following, "posts": list(posts or [])}
        if name:
            page["name"] = name
        if handle:
            page["handle"] = handle
        ig_people[who] = page
        if follows is not None:
            ig_feed_from[who] = list(follows)
        if inbox:
            ig_dm_items.extend(inbox)

init python:
    import re
    import time

    # ------------------------------------------------------------------
    # THE STORY'S LINES
    # ------------------------------------------------------------------

    def ig_set_online(cid, on):
        store.ig_online[cid] = bool(on)
        renpy.restart_interaction()

    def ig_set_unread(n):
        store.ig_unread = max(0, int(n))
        renpy.restart_interaction()

    def ig_set_activity(n):
        store.ig_activity = max(0, int(n))
        renpy.restart_interaction()

    # Adds a post to someone's page (and to Sam's feed, if Sam follows them).
    #     $ ig_add_post("emma", {"name": "emma_sunday", "image": "emma_2", "caption": "Sunday"})
    # "name" is the post's short name: the story uses it to find the post again.
    # Every phone whose owner follows the poster gets "posted a new picture" in its bell.
    # The phone in hand also gets the banner and the sound. The notice stays until that
    # post has been looked at (see ig_post_seen).
    #     $ ig_add_post("emma", {...}, quiet=True)    no notice at all (for a scene that
    #                                                  sends its own with ig_notify)
    def ig_add_post(cid, post, quiet=False):
        ig_person(cid)                      # a clear error if the id is not in ig_people
        name = post.get("name")
        if name is not None:
            found = ig_find(name, quiet=True)
            if found is not None:
                raise Exception("ig_add_post(\"" + str(cid) + "\"): there is already a post called \"" + str(name) + "\". Each post needs its own name.")
        store.ig_seq += 1
        new = {}
        new.update(post)
        new["seq"] = store.ig_seq
        lkey = cid + ":a" + str(len(store.ig_added.get(cid, [])))
        store.ig_added[cid] = store.ig_added.get(cid, []) + [new]
        if not quiet:
            ig_post_notice(cid, new, lkey)
        renpy.restart_interaction()

    # "posted a new picture" for every phone whose owner follows the poster.
    def ig_post_notice(cid, post, lkey):
        for owner in phones:
            me = ig_me_of(owner)
            if me == cid or (owner != me and owner != store.player_id):
                continue                    # the poster's own phone, or a phone with no InstaGab page
            if cid not in ig_followed_ids(me):
                continue
            entry = {"kind": "post", "who": cid, "chat": "", "text": store.ig_activity_texts["post"],
                     "image": post.get("image") or "", "post": lkey}
            ig_notice_to(owner, entry, banner=True)

    # Puts a notice in one phone's bell. On the phone in hand it can also pop up the
    # banner and play the sound (only the sound if no phone screen is up just now).
    def ig_notice_to(owner, entry, banner=False):
        if owner != store.phone_owner_now:
            things = phone_things(owner)
            things["ig_pending"] = list(things["ig_pending"]) + [entry]
            return
        ig_pending_add(entry)
        if not banner:
            return
        renpy.play(store.sound_ig_notification, channel="sound")
        if any(renpy.get_screen(n) for n in list(phone_app_screens) + list(ig_screen_names)):
            ask_contact_name(entry["who"])
            store.ig_banner = {"kind": entry["kind"], "who": entry["who"], "chat": "", "text": entry["text"], "image": entry.get("image", "")}
            store.show_ig_notification = True
            renpy.show_screen("ig_dm_flash")

    # A post has been looked at (its picture opened big, its comments opened, liked, or
    # its row in the bell tapped): any notice about it leaves the bell of the phone in hand.
    def ig_post_seen(lkey):
        rows = ig_pending_rows()
        keep = [p for p in rows if p.get("post") != lkey]
        if len(keep) != len(rows):
            store.ig_pending = keep
            renpy.restart_interaction()

    # ------------------------------------------------------------------
    # WHO SAM FOLLOWS
    # At the start, Sam follows the people in follows= in his file (writer/cast/sam/ig_sam.rpy).
    # The Follow button on a profile changes that, and so can the story:
    #     $ ig_follow("bethany")        $ ig_unfollow("bethany")
    #     $ ig_follow("bethany", by="emma")     on another phone (Emma follows Bethany)
    #     if ig_follows("bethany"):     in the story, to go one way or the other
    # ------------------------------------------------------------------

    # WHOSE INSTAGAB THIS IS. It follows the phone in use (phone_owner, phone_owner.rpy):
    # the first phone's owner is the player; another phone's owner is used when that
    # character has a page in ig_people. Each phone has its own feed and its own follows.
    def ig_me():
        return ig_me_of(store.phone_owner_now)

    # The InstaGab page of any phone's owner (the player's for a phone with no page).
    def ig_me_of(owner):
        return owner if owner in store.ig_people else store.player_id

    # The key a follow is stored under: the plain id on the first phone, "phone:id" on others.
    def ig_fk(cid, me=None):
        me = me or ig_me()
        return cid if me == store.player_id else me + ":" + cid

    # ig_feed_from is a list (the first phone's) or {"phone": [ids]} for several phones.
    def ig_start_list(me=None):
        me = me or ig_me()
        f = store.ig_feed_from
        if isinstance(f, dict):
            return list(f.get(me, []))
        return list(f) if me == store.player_id else []

    # The ids followed now, the starting list first. me= asks for another page than
    # the phone in hand's.
    def ig_followed_ids(me=None):
        ch = store.ig_follow_changes
        me = me or ig_me()
        ids = [c for c in ig_start_list(me) if ch.get(ig_fk(c, me), True)]
        for k, v in ch.items():
            if not v:
                continue
            if me == store.player_id:
                c = k if ":" not in k else None
            else:
                c = k[len(me) + 1:] if k.startswith(me + ":") else None
            if c and c not in ids and c != me:
                ids.append(c)
        return ids

    # by= is whose phone does the following (the phone in hand if left out):
    #     $ ig_follow("bethany", by="emma")      Emma follows Bethany, from her own phone
    def ig_follows(who, by=None):
        me = ig_me_of(by) if by else None
        return ig_person(who)["id"] in ig_followed_ids(me)

    def ig_follow(who, by=None):
        cid = ig_person(who)["id"]
        me = ig_me_of(by) if by else ig_me()
        if cid == me:
            return
        if not ig_follows(cid, by):
            ig_change(me, "following", 1, False)          # "following" goes up by one
            ig_change(cid, "followers", 1, False)         # and so do their "followers"
        store.ig_follow_changes[ig_fk(cid, me)] = True
        renpy.restart_interaction()

    def ig_unfollow(who, by=None):
        cid = ig_person(who)["id"]
        me = ig_me_of(by) if by else ig_me()
        if cid == me:
            return
        if ig_follows(cid, by):
            ig_change(me, "following", -1, False)
            ig_change(cid, "followers", -1, False)
        store.ig_follow_changes[ig_fk(cid, me)] = False
        renpy.restart_interaction()

    # What the Follow / Following button does. If Sam follows someone whose friend request
    # is waiting, that answers the request: the story gets "accept" (see ig_notify), but
    # Sam stays where he is in InstaGab. He leaves when he chooses.
    def ig_toggle_follow(who):
        cid = ig_person(who)["id"]
        if ig_follows(cid):
            ig_unfollow(cid)
            return None
        ig_follow(cid)
        for p in ig_pending_rows():
            if p["kind"] == "follow_request" and p["who"] == cid:
                return "followed"
        return None

    def ig_change(cid, field, amount, absolute):
        base = ig_person(cid)[field]
        now = store.ig_deltas.get(cid, {}).get(field, 0)
        new = (amount - base) if absolute else (now + amount)
        d = {"followers": 0, "following": 0}
        d.update(store.ig_deltas.get(cid, {}))
        d[field] = new
        store.ig_deltas[cid] = d
        renpy.restart_interaction()

    def ig_add_followers(cid, n=1):  ig_change(cid, "followers", n, False)
    def ig_add_following(cid, n=1):  ig_change(cid, "following", n, False)
    def ig_set_followers(cid, n):    ig_change(cid, "followers", n, True)
    def ig_set_following(cid, n):    ig_change(cid, "following", n, True)

    # ------------------------------------------------------------------
    # DMs AND THE INSTAGAB BANNER
    # ------------------------------------------------------------------

    # The banners that pop up and go away by themselves (nothing to tap).
    ig_passive_kinds = ("like", "accepted", "comment", "post", "mention")

    # ------------------------------------------------------------------
    # THE PENDING LIST (the bell in the bottom bar)
    # Everything waiting for Sam, oldest first: DMs, friend requests and the pop-up
    # kinds (like, comment, mention...). A DM leaves the list by itself once its chat
    # has been opened (waiting_dms), a friend request when Sam answers it, and the
    # pop-up kinds once he has looked at the list.
    # ------------------------------------------------------------------

    # The list as it stands now. A DM that has already been read is left out.
    def ig_pending_rows():
        rows = []
        for p in store.ig_pending:
            if p["kind"] == "dm" and store.waiting_dms.get(p["who"]) != p["chat"]:
                continue
            rows.append(p)
        return rows

    # The number on the bell and on the InstaGab icon of the home screen: everything in
    # the list, plus any number the story sets by hand ($ ig_set_activity(3)).
    def ig_pending_count():
        return len(ig_pending_rows()) + store.ig_activity

    # The red number on the InstaGab icon on the home screen.
    def ig_home_badge():
        return ig_pending_count()

    # Puts one thing on the list. A DM or a friend request from the same person is
    # never put there twice (so loading a save in the middle of one is safe).
    def ig_pending_add(entry):
        rows = ig_pending_rows()
        if entry["kind"] in ("dm", "follow_request"):
            for p in rows:
                if p["kind"] == entry["kind"] and p["who"] == entry["who"] and p.get("chat") == entry.get("chat"):
                    store.ig_pending = rows
                    return
        if entry.get("post"):
            for p in rows:
                if p["kind"] == entry["kind"] and p["who"] == entry["who"] and p.get("post") == entry["post"]:
                    store.ig_pending = rows
                    return
        store.ig_pending = rows + [entry]

    # Sam has looked at the list: the pop-up kinds (likes, comments...) are done with.
    # DMs and friend requests stay until they are dealt with, and so does a notice tied
    # to a post: it goes when that post has been looked at (ig_post_seen).
    def ig_pending_clear_passive():
        store.ig_pending = [p for p in ig_pending_rows() if p["kind"] not in ig_passive_kinds or p.get("post")]

    # What tapping a row does.
    def ig_pending_action(p):
        kind = p["kind"]
        if kind == "follow_request":
            return ig_go("instagab_profile", who=p["who"], request=True)
        if kind == "dm":
            if not p.get("chat"):
                return ig_open_dm_history(p["who"], ig_go("instagab_pending"))
            return [Function(ig_close_all), ig_dm_go(p["chat"])]
        if p.get("post"):
            who, key = p["post"].split(":", 1)
            return [Function(ig_post_seen, p["post"])] + ig_go("instagab_feed") + [Show("instagab_comments", who=who, key=key)]
        if p.get("image"):
            return Show("image_preview", img=p["image"], wallpaper_btn=False)
        return ig_go("instagab_profile", who=p["who"], back=ig_go("instagab_pending"))

    # Takes Sam to a friend request: the person's page with the request card on it.
    def ig_open_request(who):
        ig_close_all()
        renpy.show_screen("instagab_profile", who=who, request=True)

    # Sam opened InstaGab: the activity is no longer new (the heart in the bar still shows it).
    def ig_activity_seen():
        store.ig_activity_new = 0

    # Sam left InstaGab: the heart's number clears too.
    def ig_activity_clear():
        store.ig_activity = 0
        store.ig_activity_new = 0

    # Where a chat window starts: lower inside a DM, to make room for the
    # InstaGab strip and the name band.
    def chat_top():
        return ig_dm_chat_top if store.chat_app == "instagab" else chat_window_top

    # A picture of the typing bar, coloured for a DM (a colour of None leaves it
    # alone, and so does any WhatsHup chat).
    def chat_pic(img, color):
        if store.chat_app == "instagab" and color:
            return Transform(img, matrixcolor=TintMatrix(color))
        return img

    # One DM bubble: the banner's own pictures (new_banner_fill and new_banner_edge),
    # a see-through fill with a thin edge, in two colours: the player's and everyone else's.
    def ig_dm_bubble(mine):
        c = ig_dm_bubble_corner
        return Fixed(
            Transform(Frame("new_banner_fill", c, c, c, c), matrixcolor=TintMatrix(ig_dm_sent_color if mine else ig_dm_recv_color), alpha=ig_dm_fill_alpha),
            Transform(Frame("new_banner_edge", c, c, c, c), matrixcolor=TintMatrix(ig_dm_sent_edge_color if mine else ig_dm_recv_edge_color), alpha=ig_dm_edge_alpha))

    def ig_clip(text, limit):
        text = str(text)
        return text if len(text) <= limit else text[:limit - 1].rstrip() + "..."

    # THE INSTAGAB BANNER: the one line a day file uses to bring in a DM or a
    # friend request.
    #   $ ig_notify("dm", "bethany", chat="bethany_dm_night1", text="Thanks for accepting")
    #   $ answer = ig_notify("follow_request", "bethany", force=True)
    #   lock=True       on the lock screen    thought="..."  with a thought card (dm only)
    # THE POP-UP BANNERS: "like", "accepted", "comment", "post", "mention". They show
    # for ig_activity_seconds and go by themselves, and the story carries straight on.
    # Each one adds 1 to the red circle on the InstaGab icon (home screen) and to the
    # heart in InstaGab's bottom bar.
    #   $ ig_notify("like", "bethany", image="sam_1")
    #   image=   a small picture on the right (a short name from writer_pictures_and_videos.rpy)
    #   text=    your own words under the name (the standard ones are ig_activity_texts)
    # A DM: a short wait, then the banner, the sound and the red number on the
    # paper plane together; the banner stays for notify_time; the game waits until
    # the player taps the banner (or the row in Sam's messages), and the chat plays.
    # A FRIEND REQUEST: the same banner. Tapping it opens that person's page with the
    # request card on it (Accept, Decline, View profile), and the lines after ig_notify
    # carry on with the answer: "accept" or "decline". The story WAITS for the answer.
    # If the banner is missed, the request sits in the bell's pending list (and the hint
    # box tells the player) until Sam opens it from there. force=True takes the player
    # to the page even if they miss the banner.
    #   inside=True   for a pop-up banner while Sam is already inside InstaGab (it shows over the
    #                 comments, then goes by itself)
    #   post="emma_beach"  ties a pop-up notice to that post: it stays in the bell until the
    #                 post has been looked at
    def ig_notify(kind, who, chat=None, text=None, lock=False, thought=None, force=False, image=None, inside=False, post=None):
        if kind not in ("dm", "follow_request") + ig_passive_kinds:
            raise Exception("ig_notify: the kind '" + str(kind) + "' is not one of: \"dm\", \"follow_request\", \"like\", \"accepted\", \"comment\", \"post\", \"mention\".")
        if image and not renpy.has_image(image):
            raise Exception("ig_notify: there is no picture called '" + str(image) + "'. Use a short name from writer_pictures_and_videos.rpy.")
        if who not in [c.ident for c in cast]:
            raise Exception("ig_notify: '" + str(who) + "' is not a character. Add it to CHARACTERS in writer_game_setup.rpy.")
        if kind == "dm":
            if not chat or not renpy.has_label(chat):
                raise Exception("ig_notify: there is no label called '" + str(chat) + "'. Write it as chat=\"bethany_dm_night1\".")
        elif thought:
            raise Exception("ig_notify: thought= only works with \"dm\" banners.")
        lkey = None
        if post is not None:
            if kind not in ig_passive_kinds:
                raise Exception("ig_notify: post= only works with the pop-up kinds: like, accepted, comment, post, mention.")
            pw, pk = ig_where(post)
            lkey = pw + ":" + pk
        if text is None:
            if kind == "follow_request":
                text = store.ig_request_text
            elif kind in ig_passive_kinds:
                text = store.ig_activity_texts[kind]
            else:
                text = ""
        ask_contact_name(who)
        store.ig_banner = {"kind": kind, "who": who, "chat": chat or "", "text": text, "image": image or ""}
        if inside:
            if kind not in ig_passive_kinds:
                raise Exception("ig_notify: inside=True only works with the pop-up kinds: like, accepted, comment, post, mention.")
            store.show_ig_notification = True
            renpy.show_screen("ig_dm_flash")
            renpy.play(sound_ig_notification, channel="sound")
            renpy.pause(ig_activity_seconds, hard=True)
            store.show_ig_notification = False
            renpy.hide_screen("ig_dm_flash")
            return None
        store.show_ig_notification = False
        store.show_notification = False
        if lock:
            renpy.show_screen("phone_lock")
        else:
            renpy.show_screen("phone_homescreen")
        renpy.pause(notify_delay, hard=True)

        if kind == "follow_request":
            ig_pending_add({"kind": "follow_request", "who": who, "chat": "", "text": text, "image": ""})
            renpy.play(sound_ig_notification, channel="sound")
            tapped = renpy.call_screen("ig_request_banner")
            if tapped == "tap" or force:
                ig_open_request(who)
            # The story waits here. The card's Accept and Decline end the wait.
            answer = renpy.call_screen("ig_wait_answer")
            store.ig_pending = [p for p in store.ig_pending if not (p["kind"] == "follow_request" and p["who"] == who)]
            if answer == "followed":
                # Sam pressed Follow on the person's page: that is an accept, but he is
                # browsing, so InstaGab stays open. The page is shown again as a normal
                # profile (no request card, no Exit pill), so the buttons and arrows work.
                renpy.show_screen("instagab_profile", who=who, back=ig_go("instagab_feed"))
                return "accept"
            ig_close_all()
            ig_collect_seen()
            return answer

        # A like, a comment and the rest: the banner shows, the sound plays, and it
        # goes by itself. Nothing to tap, and the story carries straight on.
        if kind in ig_passive_kinds:
            entry = {"kind": kind, "who": who, "chat": "", "text": text, "image": image or ""}
            if lkey:
                entry["post"] = lkey
            ig_pending_add(entry)
            store.show_ig_notification = True
            renpy.play(sound_ig_notification, channel="sound")
            renpy.pause(ig_activity_seconds, hard=True)
            store.show_ig_notification = False
            return None

        store.waiting_dms[who] = chat
        store.ig_dm_teaser[who] = text
        store.ig_unread = len(store.waiting_dms)
        ig_pending_add({"kind": "dm", "who": who, "chat": chat, "text": text, "image": ""})
        renpy.write_log("IG notify dm banner showing: %s from %s", chat, who)
        store.show_ig_notification = True
        renpy.play(sound_ig_notification, channel="sound")
        if thought:
            phone_think(thought)
        renpy.pause(ig_dm_banner_seconds, hard=True)
        store.show_ig_notification = False
        renpy.pause(hard=True)

    # The rows of Sam's messages page: DMs waiting to be read first, then every
    # DM chat already played, then any extra rows from ig_dm_items.
    def ig_dm_rows():
        rows = []
        seen = []
        for cid, label in store.waiting_dms.items():
            rows.append({"id": cid, "text": store.ig_dm_teaser.get(cid, ""), "unread": True, "label": label})
            seen.append(cid)
        for key, hist in store.chat_history.items():
            if not key.endswith(":dm") or key[:-3] in seen:
                continue
            words = ""
            for item in reversed(hist):
                if item.get("kind") == "system":
                    continue
                words = item.get("text") or ("Sent a video" if item.get("video") else "Sent a photo")
                break
            rows.append({"id": key[:-3], "text": words})
            seen.append(key[:-3])
        for row in store.ig_dm_items:
            if row["id"] not in seen:
                rows.append(row)
        return rows

    # ------------------------------------------------------------------
    # WHO IS WHO
    # ------------------------------------------------------------------

    # A person's page data. "who" is an id like "emma" (nothing means Sam).
    def ig_person(who):
        if isinstance(who, dict):
            return who
        key = who or ig_me()
        if key not in store.ig_people:
            raise Exception("InstaGab: there is no person with the id '" + str(key) + "' on InstaGab. Make its page: game/writer/cast/" + str(key) + "/ig_" + str(key) + ".rpy (copy ig_template.rpy).")
        return store.ig_people[key]

    # The name to show: the player's own choice for that character.
    def ig_name(p):
        if p.get("name"):
            return chat_text(p["name"])
        full = getattr(store, p["id"] + "_full", None)
        return chat_clean(full) if full else p["id"].title()

    # The user name, like sam_sharpe, made from the character's name unless the profile gives one.
    def ig_handle(p):
        if p.get("handle"):
            return p["handle"]
        full = getattr(store, p["id"] + "_full", None) or p["id"]
        return re.sub(r"[^a-z0-9_]", "", full.lower().replace(" ", "_"))

    # The user name for a commenter's character id.
    def ig_handle_of(cid):
        return ig_handle(store.ig_people.get(cid) or {"id": cid})

    # The avatar file for a person, or None if the picture isn't there.
    def ig_avatar_file(cid):
        path = contact_avatar(cid)
        return path if (path and renpy.loadable(path)) else None

    def ig_is_online(cid):
        return store.ig_online.get(cid, cid == ig_me() or store.ig_dot_default_online)

    def ig_followers(p):
        return max(0, p["followers"] + store.ig_deltas.get(p["id"], {}).get("followers", 0))

    def ig_following(p):
        return max(0, p["following"] + store.ig_deltas.get(p["id"], {}).get("following", 0))

    # THE FOLLOWERS AND FOLLOWING LISTS (tap the numbers on a page). Only people with a
    # page are named; the rest of the number shows as "and 60 others".
    # Who someone follows is follows= in their file (writer/cast/<id>/), changed by
    # ig_follow / ig_unfollow (with by= for someone who is not holding the phone).
    def ig_following_ids(who):
        cid = ig_person(who)["id"]
        return [c for c in ig_followed_ids(cid) if c in store.ig_people]

    def ig_follower_ids(who):
        cid = ig_person(who)["id"]
        return [c for c in store.ig_people if c != cid and cid in ig_followed_ids(c)]

    # ------------------------------------------------------------------
    # POSTS. Inside the game a post is kept by its person and a key: "s0" is the
    # first picture of their starting list, "a0" the first one the story added.
    # Writers use the post's short name instead (see ig_find below).
    # ------------------------------------------------------------------

    # All of a person's posts, newest first: [(key, post), ...]
    def ig_posts(p):
        added = store.ig_added.get(p["id"], [])
        out = [("a" + str(i), added[i]) for i in range(len(added) - 1, -1, -1)]
        return out + [("s" + str(i), post) for i, post in enumerate(p["posts"])]

    # POST NAMES. A post can have a short name ("name": "emma_tagged"), so the story
    # finds it by name instead of by its place on the page:
    #     $ ig_open_comments("emma_tagged")        if ig_commented("tammy_club"):
    # Gives back (person id, key), or a clear error naming the posts that exist.
    def ig_find(name, quiet=False):
        for cid, p in store.ig_people.items():
            for i, post in enumerate(store.ig_added.get(cid, [])):
                if isinstance(post, dict) and post.get("name") == name:
                    return (cid, "a" + str(i))
            for i, post in enumerate(p.get("posts", [])):
                if isinstance(post, dict) and post.get("name") == name:
                    return (cid, "s" + str(i))
        if quiet:
            return None
        raise Exception("There is no InstaGab post called \"" + str(name) + "\". The posts with names so far: " + (", ".join(ig_post_names()) or "none") + ". (A post the story adds only exists once its ig_add_post line has run.)")

    def ig_post_names():
        names = []
        for cid, p in store.ig_people.items():
            for post in list(store.ig_added.get(cid, [])) + list(p.get("posts", [])):
                if isinstance(post, dict) and post.get("name"):
                    names.append(post["name"])
        return names

    # (who, key) from either a post name ("emma_tagged") or the old two parts ("emma", "a0").
    def ig_where(who, key=None):
        if key is None:
            return ig_find(who)
        return (who, key)

    def ig_post(who, key=None):
        who, key = ig_where(who, key)
        p = ig_person(who)
        if key[0] == "a":
            return store.ig_added[p["id"]][int(key[1:])]
        return p["posts"][int(key[1:])]

    # How old a starting post is, in days (days= on its insta_post line). One with no
    # days= counts as older than all the dated ones.
    def ig_post_days(post):
        days = post.get("days") if isinstance(post, dict) else None
        return 1000000 if days is None else days

    # Sam's feed: [(person id, key), ...], newest first: the posts the story added
    # (the last one added at the top), then the starting posts by their age in days.
    def ig_feed():
        items = []
        for cid in ig_followed_ids():
            for key, post in ig_posts(ig_person(cid)):
                if isinstance(post, dict) and post.get("image"):
                    items.append((-post.get("seq", 0), ig_post_days(post), cid, key))
        items.sort(key=lambda t: t[:2])
        return [(cid, key) for seq, days, cid, key in items]

    def ig_comment_list(post):
        return post.get("comment_list", [])

    def ig_comment_count(post, lkey=None):
        extra = len(store.ig_added_comments.get(lkey, [])) if lkey else 0
        return max(post.get("comments", 0), len(ig_comment_list(post))) + extra

    # ------------------------------------------------------------------
    # COMMENTS. A post can have a "comment_menu" (see the cheat sheet in
    # writer/cast/ig_template.rpy). Whoever holds the phone taps "Add a comment...",
    # picks one, and it goes to the top of the comments under THEIR name.
    #   a list                   the player's buttons (on their own phone)
    #   {"sam": [...], "emma": [...]}   each person's own buttons: on Emma's
    #                            phone, her buttons, and her name on the comment
    # ------------------------------------------------------------------

    # A post's starting buttons for the person whose phone this is.
    def ig_menu_of(post, me=None):
        menu = post.get("comment_menu") or []
        me = me or ig_me()
        if isinstance(menu, dict):
            return list(menu.get(me, []))
        return list(menu) if me == store.player_id else []

    # Where a person's menu for a post is kept while they comment: "emma|tammy:a0".
    # (The player's is kept under the plain "tammy:a0", as before.)
    def ig_offer_key(lkey, me=None):
        me = me or ig_me()
        return lkey if me == store.player_id else me + "|" + lkey

    # The menu the phone's owner has right now on a post: [] when there is none, or done.
    def ig_comment_now(who, key):
        ok = ig_offer_key(who + ":" + key)
        if ok in store.ig_comment_offer:
            menu = store.ig_comment_offer[ok]
        else:
            menu = ig_menu_of(ig_post(who, key))
        return [o for o in menu if ig_when_ok(o)]

    # A pill with when=("name", "value") shows only once that choice was remembered as that value.
    def ig_when_ok(o):
        w = o.get("when")
        return not w or remembered_choice_is(w[0], w[1])

    # A post's "comment_thought": what the phone's owner thinks when they tap "Add a comment..."
    # and have no comment buttons for it (they decide not to comment). In ig_<id>.rpy:
    #     "comment_thought": {"sam": "Better not. That's a bit too hot to comment on."}
    # Gives "" when there is none for whoever holds the phone.
    def ig_comment_thought(post):
        t = ig_extra(post, "comment_thought")
        if isinstance(t, dict):
            return t.get(ig_me(), "")
        return t or ""

    # Shows that thought as the phone owner's thought card, and notes that it was seen.
    def ig_show_comment_thought(lkey, text):
        tag = ig_me() + "|" + lkey
        if tag not in store.ig_comment_thoughts_seen:
            store.ig_comment_thoughts_seen = store.ig_comment_thoughts_seen + [tag]
        # Shown on top of the page the player is on (a button press can't wait for a click,
        # so the card closes itself when clicked instead of ending a story step).
        renpy.show_screen("phone_thought", chat_text(text), chat_clean(speaker_name(store.phone_owner_now)),
                          store.phone_owner_now, done=Hide("phone_thought"))

    # In the story: has this person (the player if left out) seen their comment_thought on
    # this post?     if ig_saw_comment_thought("tammy_sofa"):
    def ig_saw_comment_thought(post_name, by=None):
        found = ig_find(post_name, quiet=True)
        if found is None:
            return False
        return ((by or store.player_id) + "|" + found[0] + ":" + found[1]) in store.ig_comment_thoughts_seen

    # Number i was picked from the menu.
    def ig_pick_comment(who, key, i):
        lkey = who + ":" + key
        ok = ig_offer_key(lkey)
        o = ig_comment_now(who, key)[i]
        renpy.write_log("IG comment picked on %s: '%s' ends_browsing=%s browsing=%s story_over=%s replies=%d", lkey, o["label"], o.get("ends_browsing"), store.ig_browsing, store.story_over, len(o["replies"]))
        if o.get("change"):
            counters_check_changes(o["change"], "comment_option(\"" + o["text"] + "\")")
            apply_counter_changes(o["change"], why="comment on " + lkey)
        if o.get("remember"):
            remember_choice(o["remember"], o["value"])
        for cid, words in o["replies"]:
            ig_person(cid)                  # a clear error if the id is not in ig_people
        # A comment's DM comes after its replies have landed, then ig_like_dm_delay seconds
        # (the same wait as a like's DM), not the moment the button is tapped.
        if o.get("dm") and (store.story_over or o.get("dm_now")):
            if o["replies"]:
                waiting = dict(store.ig_comment_dms)
                waiting[lkey] = list(waiting.get(lkey, [])) + [tuple(o["dm"])]
                store.ig_comment_dms = waiting
            else:
                store.ig_like_dm_queue = store.ig_like_dm_queue + [(time.time() + store.ig_like_dm_delay, tuple(o["dm"]))]
        store.ig_added_comments[lkey] = store.ig_added_comments.get(lkey, []) + [(ig_me(), o["text"])]
        ig_comment_notice(who, ig_me(), ig_post(who, key), lkey)
        store.ig_comment_offer[ok] = []     # no menu while the replies come in
        if o["replies"]:
            store.ig_reply_queue = store.ig_reply_queue + [(lkey, cid, words) for cid, words in o["replies"]]
            store.ig_reply_then[ok] = o["then"]
            store.ig_reply_last = o["text"]
            store.ig_reply_ready_at = time.time() + ig_reply_wait(o["replies"][0][1], o["text"])
        else:
            store.ig_comment_offer[ok] = o["then"]
        if (o.get("ends_browsing") or not o["then"]) and store.ig_browsing:
            if o["replies"]:
                store.ig_end_pending = True     # ig_release_reply ends the browsing after the last reply
            else:
                renpy.end_interaction(True)
                return
        renpy.restart_interaction()

    # Puts a DM straight into Sam's inbox (a red number on the InstaGab icon), with the
    # DM banner popping up wherever he is in InstaGab. Tapping the banner opens the chat;
    # if he ignores it, the DM waits in Messages.
    def ig_queue_dm(who, chat, text):
        if not chat or not renpy.has_label(chat):
            raise Exception("comment_option dm=: there is no label called '" + str(chat) + "'.")
        renpy.write_log("IG queue_dm %s already_queued=%s", chat, chat in store.ig_dms_queued)
        if chat in store.ig_dms_queued:
            return
        # (Tammy's "which name?" question is asked earlier, in her afternoon message, day_one.rpy.)
        ask_contact_name(who)
        store.ig_dms_queued = store.ig_dms_queued + [chat]
        store.waiting_dms[who] = chat
        store.ig_dm_teaser[who] = text
        store.ig_unread = len(store.waiting_dms)
        ig_pending_add({"kind": "dm", "who": who, "chat": chat, "text": text, "image": ""})
        store.ig_banner = {"kind": "dm", "who": who, "chat": chat, "text": text, "image": ""}
        store.show_ig_notification = True
        renpy.show_screen("ig_dm_flash")
        renpy.play(store.sound_ig_notification, channel="sound")

    # How long before a reply lands: the typing time for its words plus the reading time
    # of the comment above it. The same numbers a WhatsHup chat uses (core_chats.rpy, SPEED).
    def ig_reply_wait(words, previous):
        return chat_typing_seconds({"text": words}) + chat_read_seconds({"text": previous}) + store.ig_reply_extra_seconds

    # Checked ten times a second while replies are waiting: lands the next one when its time is up.
    def ig_reply_tick():
        if store.ig_reply_queue and time.time() >= store.ig_reply_ready_at:
            ig_release_reply()

    # The next queued reply drops in, with the same sound as a message arriving in a chat.
    def ig_release_reply():
        if not store.ig_reply_queue:
            return
        lkey, cid, words = store.ig_reply_queue[0]
        store.ig_reply_queue = store.ig_reply_queue[1:]
        store.ig_added_comments[lkey] = store.ig_added_comments.get(lkey, []) + [(cid, words)]
        poster, pkey = lkey.split(":", 1)
        ig_comment_notice(poster, cid, ig_post(poster, pkey), lkey)
        renpy.play(store.sound_typing, channel="sound")
        store.ig_reply_last = words
        if store.ig_reply_queue:
            store.ig_reply_ready_at = time.time() + ig_reply_wait(store.ig_reply_queue[0][2], words)
        if not [q for q in store.ig_reply_queue if q[0] == lkey]:
            # The replies are in: whoever was waiting on this post gets their next menu.
            for ok in list(store.ig_reply_then):
                if ok == lkey or ok.endswith("|" + lkey):
                    store.ig_comment_offer[ok] = store.ig_reply_then.pop(ok)
            # A DM this comment set off starts its wait now.
            if lkey in store.ig_comment_dms:
                waiting = dict(store.ig_comment_dms)
                for dm in waiting.pop(lkey):
                    store.ig_like_dm_queue = store.ig_like_dm_queue + [(time.time() + store.ig_like_dm_delay, dm)]
                store.ig_comment_dms = waiting
            renpy.write_log("IG last reply landed on %s: end_pending=%s browsing=%s", lkey, store.ig_end_pending, store.ig_browsing)
            if store.ig_end_pending and store.ig_browsing:
                store.ig_end_pending = False
                renpy.end_interaction(True)   # the day file's browsing time is over
                return
        renpy.restart_interaction()

    # THE SCRIPTED INSTAGAB SCENE (day_one.rpy, d1_emma_post). Like a chat, the story runs
    # it and waits for it to finish.
    #   ig_wait_for_open()   waits until Sam taps the InstaGab icon (the red circle on it)
    #   ig_open_comments()   opens a post's comments, with its menu ready
    #   ig_run_scene()       waits while Sam comments. It ends when he picks a comment that
    #                        has no follow-up menu, or one with ends_browsing=True
    #   ig_leave_now()       out of InstaGab, back to the home screen
    def ig_wait_for_open(hint=None):
        store.ig_scene_hint = hint or ""
        store.ig_scene_waiting = True
        renpy.pause(hard=True)
        store.ig_scene_waiting = False
        store.ig_scene_hint = ""
        ig_pending_clear_passive()      # the pop-up that sent him here is seen now
        renpy.hide_screen("phone_homescreen")

    def ig_scene_go():
        renpy.end_interaction(True)

    def ig_run_scene(hint=None):
        store.ig_scene_hint = hint or ""
        store.ig_browsing = True
        renpy.write_log("IG scene started: replies waiting=%d", len(store.ig_reply_queue))
        renpy.pause(hard=True)
        store.ig_browsing = False
        store.ig_scene_hint = ""
        renpy.write_log("IG scene ended: replies waiting=%d", len(store.ig_reply_queue))
        # The page stays up until the player taps, so the last reply can be read
        # (ig_end_waits_for_click in core_instagab.rpy).
        if getattr(store, "ig_end_waits_for_click", True):
            store.ig_tap_wait = True
            try:
                renpy.call_screen("ig_tap_continue")
            finally:
                store.ig_tap_wait = False

    def ig_leave_now():
        ig_collect_seen()
        ig_activity_clear()
        ig_close_all()
        renpy.show_screen("phone_homescreen")

    # Opens a post's comments over the feed (the day file uses this to take Sam to a picture).
    #     $ ig_open_comments("emma_tagged")      (or the old way: "emma", "a0")
    def ig_open_comments(who, key=None):
        who, key = ig_where(who, key)
        ig_post(who, key)               # a clear error if there is no such post
        renpy.show_screen("instagab_feed")
        renpy.show_screen("instagab_comments", who=who, key=key)

    # True once Sam has commented on that post (for the day file: if ig_commented("tammy_club"):).
    def ig_commented(who, key=None):
        who, key = ig_where(who, key)
        return any(c[0] == ig_me() for c in store.ig_added_comments.get(who + ":" + key, []))

    # The look of the comment pills (the same cream and gold as the DM reply buttons).
    def ig_comment_look():
        return {"text": store.ig_dm_reply_text_color, "hover_text": store.ig_dm_reply_hover_text_color,
                "body": store.ig_dm_reply_body_color, "body_alpha": store.ig_dm_reply_body_alpha,
                "border": store.ig_dm_reply_border_color, "border_alpha": store.ig_dm_reply_border_alpha,
                "hbody": store.ig_dm_reply_hover_body_color, "hbody_alpha": store.ig_dm_reply_hover_body_alpha,
                "hborder": store.ig_dm_reply_hover_border_color, "hborder_alpha": store.ig_dm_reply_hover_border_alpha}

    def ig_comments_text(n):
        return store.ig_comment_word if n == 1 else store.ig_comments_word % n

    def ig_likes_text(post, lkey):
        n = ig_like_count(post, lkey)
        return ig_count(n) + " " + (store.ig_like_word if n == 1 else store.ig_likes_word)

    # ------------------------------------------------------------------
    # LIKES, BY NAME. Every like is kept as who liked which post, so the story
    # can ask about it, the likes count opens a list of who liked it, and the
    # poster's own phone gets "liked your picture" in its bell.
    # A post can start with likers:  "liked_by": ["clyde", "tammy"]  (they are
    # part of its "likes" number). In the story:
    #     $ ig_like("clyde", "emma_beach")        $ ig_unlike("clyde", "emma_beach")
    #     if liked("sam", "bethany_glam"):        does he like it now?
    #     if ever_liked("sam", "bethany_glam"):   did he like it at any point (even if he took it back)?
    # ------------------------------------------------------------------

    # Who likes a post now, oldest first.
    def ig_like_list(lkey, post):
        if lkey in store.ig_likes:
            return list(store.ig_likes[lkey])
        return list(post.get("liked_by", []))

    # The number under a post: its starting likes, plus or minus the game's likes.
    def ig_like_count(post, lkey):
        start = list(post.get("liked_by", []))
        base = max(post.get("likes", 0), len(start))
        return max(0, base + len(ig_like_list(lkey, post)) - len(start))

    def ig_likes_of(who, key=None):
        who, key = ig_where(who, key)
        return ig_like_list(who + ":" + key, ig_post(who, key))

    def liked(liker, who, key=None):
        return liker in ig_likes_of(who, key)

    def ever_liked(liker, who, key=None):
        who, key = ig_where(who, key)
        return liked(liker, who, key) or liker in store.ig_unlikes.get(who + ":" + key, [])

    # The heart under a post: the phone's owner likes it, or takes the like back.
    def ig_heart(who, key):
        me = ig_me()
        ig_post_seen(who + ":" + key)
        ig_set_like(me, who, key, not liked(me, who, key))

    def ig_like(liker, who, key=None, notify=True):
        who, key = ig_where(who, key)
        ig_person(liker)                    # a clear error if the id is not in ig_people
        ig_set_like(liker, who, key, True, notify)

    def ig_unlike(liker, who, key=None):
        who, key = ig_where(who, key)
        ig_set_like(liker, who, key, False)

    def ig_set_like(liker, who, key, on, notify=True):
        post = ig_post(who, key)
        lkey = who + ":" + key
        now = ig_like_list(lkey, post)
        if on and liker not in now:
            store.ig_likes[lkey] = now + [liker]
            if notify:
                ig_like_notice(who, liker, post, lkey)
            ig_like_reaction(liker, lkey, post)
        elif not on and liker in now:
            store.ig_likes[lkey] = [c for c in now if c != liker]
            gone = store.ig_unlikes.get(lkey, [])
            if liker not in gone:
                store.ig_unlikes[lkey] = gone + [liker]
            # (Any "liked your picture" notice has already gone out. Too late.)
        renpy.restart_interaction()

    # "liked your picture" in the bell of the poster's own phone (if they have one).
    def ig_like_notice(poster, liker, post, lkey):
        if poster == liker or poster not in phones:
            return
        entry = {"kind": "like", "who": liker, "chat": "", "text": store.ig_activity_texts["like"], "image": post.get("image") or "", "post": lkey}
        ig_notice_to(poster, entry, banner=True)   # banner and sound if that phone is in hand

    # "commented on your post" in the bell of the poster's own phone (if they have one),
    # the same way as a like. Tapping it opens that post's comments. Nobody gets a
    # notice for their own comment, or while that post's comments are open in their hand.
    def ig_comment_notice(poster, commenter, post, lkey):
        if poster == commenter or poster not in phones:
            return
        if poster == store.phone_owner_now and store.ig_comments_view == tuple(lkey.split(":", 1)):
            return
        entry = {"kind": "comment", "who": commenter, "chat": "", "text": store.ig_activity_texts["comment"], "image": post.get("image") or "", "post": lkey}
        ig_notice_to(poster, entry, banner=True)   # banner and sound if that phone is in hand

    # The post's on_like for this person, the first time they like it.
    def ig_like_reaction(liker, lkey, post):
        r = (ig_extra(post, "on_like") or {}).get(liker)
        tag = liker + "|" + lkey
        if not r or tag in store.ig_like_done:
            return
        store.ig_like_done = store.ig_like_done + [tag]
        if r.get("change"):
            counters_check_changes(r["change"], "like_reaction on " + lkey)
            apply_counter_changes(r["change"], why="liked " + lkey)
        if r.get("remember"):
            remember_choice(r["remember"], "liked")
        if r.get("dm") and (store.story_over or store.phone_browsing or r.get("dm_now")):
            delay = r.get("dm_delay")
            if delay is None:
                delay = store.ig_like_dm_delay
            store.ig_like_dm_queue = store.ig_like_dm_queue + [(time.time() + delay, r["dm"])]

    # A DM set off by a like arrives once its time has come (ig_reply_clock).
    def ig_like_dm_tick():
        if not store.ig_like_dm_queue:
            return
        ready = [q for q in store.ig_like_dm_queue if time.time() >= q[0]]
        if ready:
            store.ig_like_dm_queue = [q for q in store.ig_like_dm_queue if q not in ready]
            for when, dm in ready:
                # "Which name for her?" may need asking first. This runs from a timer
                # (in the middle of the screen's moment), so the question gets its own.
                renpy.invoke_in_new_context(ask_contact_name, dm[0])
                ig_queue_dm(*dm)
            renpy.restart_interaction()

    # Saves from before likes were kept by name: the player's old likes move across.
    def _ig_likes_after_load():
        old = getattr(store, "ig_liked", None) or {}
        if not old:
            return
        for lkey, on in list(old.items()):
            if on:
                cur = list(store.ig_likes.get(lkey, []))
                if store.player_id not in cur:
                    store.ig_likes[lkey] = cur + [store.player_id]
        store.ig_liked = {}
    config.after_load_callbacks.append(_ig_likes_after_load)

    def ig_toggle(table, lkey):
        table[lkey] = not table.get(lkey, False)

    # The caption line: the poster's name in bold, then the words.
    def ig_caption_markup(handle, text):
        return "{font=" + store.ig_font_bold + "}" + handle + "{/font}  " + chat_text(text)

    # A caption cut to at most `lines` lines at a width of w, with "..." if it is longer.
    # The comments page gives every post the same caption area, so a longer one is cut.
    def ig_clip_caption(caption, font, size, w, lines):
        text = chat_text(caption)
        limit = w * lines * 0.9
        def wide(t):
            return measure_text(t, font, size)[0]
        if wide(text) > limit:
            words = text.split(" ")
            while len(words) > 1 and wide(" ".join(words) + "...") > limit:
                words.pop()
            text = " ".join(words) + "..."
        return text

    # THE CAPTION PILL on a feed picture: the caption (the name is in the row above), cut to
    # ig_post_pill_lines lines with "..." if it is longer. Returns (words, how many lines it takes).
    def ig_pill_caption(handle, caption):
        sz = store.ig_post_pill_text_size
        avail = store.ig_page_w - 2 * store.ig_post_pad - 2 * store.ig_post_pill_pad
        limit = avail * store.ig_post_pill_lines * 0.9
        def wide(t):
            return measure_text(t, store.ig_font, sz)[0]
        text = chat_text(caption)
        if wide(text) > limit:
            words = text.split(" ")
            while len(words) > 1 and wide(" ".join(words) + "...") > limit:
                words.pop()
            text = " ".join(words) + "..."
        lines = min(store.ig_post_pill_lines, int(wide(text) / float(avail)) + 1)
        return text, lines

    # How tall one post is, roughly (to know if the scroll handle is needed).
    def ig_post_height(post):
        pad = 2 * store.ig_post_row_pad
        text_h = int(store.ig_post_text_size * 1.3) + pad
        h = store.ig_post_header_h + int(store.ig_page_w * post.get("ratio", store.ig_post_ratio)) + store.ig_post_icons_h + text_h
        if ig_comment_count(post) > 0 or ig_menu_of(post):
            h += int(store.ig_post_small_size * 1.3) + pad
        h += store.ig_post_comment_h + 4
        if post.get("time"):
            h += int(store.ig_post_time_size * 1.3) + pad
        return h

    def ig_feed_total():
        return sum([ig_post_height(ig_post(cid, key)) for cid, key in ig_feed()])

    # ------------------------------------------------------------------
    # SMALL HELPERS FOR THE SCREENS
    # ------------------------------------------------------------------

    # A number for the page: 248 stays 248, 1204 becomes 1,204, 12500 becomes 12.5K.
    def ig_count(n):
        return "%.1fK" % (n / 1000.0) if n >= 10000 else "{:,}".format(n)

    # A badge number: 3 stays 3, anything over 9 shows 9+.
    def ig_badge_text(n):
        return "9+" if n > 9 else str(n)

    # A text size that shrinks for a long name so it still fits.
    def ig_fit_size(s, base, width):
        need = len(s) * 0.58 * base
        return base if need <= width else max(14, int(width / (len(s) * 0.58)))

    # The width of each of the three number groups on a profile (the wider of the
    # number and the word under it).
    def ig_group_widths(counts):
        out = []
        for n, w in counts:
            a = measure_text(ig_count(n), store.ig_font_bold, store.ig_number_size)
            b = measure_text(w, store.ig_font, store.ig_label_size)
            out.append(max(a[0] if a else len(str(n)) * 12, b[0] if b else len(w) * 8))
        return out

    # How tall the top part of a profile is (down to the picture tab).
    def ig_header_h():
        bio_y = store.ig_pad + store.ig_avatar_size + 2 * store.ig_ring_width + 10
        return bio_y + 52 + store.ig_pill_h + 14 + 40

    # A round shape in a colour: used for every ring, glow, dot and avatar background.
    def ig_disc(d, color, alpha=1.0):
        return Transform(im.Scale(store.ig_avatar_mask, d, d), matrixcolor=TintMatrix(color), alpha=alpha)

    # One icon picture, coloured and made the right size.
    def ig_icon(name, size, color):
        return Transform("engine/phone/images/ig_" + name + ".png", size=(size, size), matrixcolor=TintMatrix(color))

    # The dark layer behind the friend request card: phone_dim_color at ig_request_dim_percent.
    def ig_request_dim_color():
        pct = max(0, min(100, store.ig_request_dim_percent))
        return store.phone_dim_color[:7] + ("%02x" % int(round(pct * 255 / 100.0)))

    # A pill with a thin gold ring: a gold pill with the coloured pill, a little smaller, on
    # top of it. w and h are the size of the button it is the background of.
    def ig_edged_pill(w, h, color):
        e = store.ig_comments_image_edge_w
        ring = Transform(Frame(store.wallpaper_pill_image, 17, 17, 17, 17), matrixcolor=TintMatrix(store.ig_comments_newest_line_color))
        fill = Transform(Frame(store.wallpaper_pill_image, 17, 17, 17, 17), matrixcolor=TintMatrix(color))
        return Fixed(ring, Fixed(fill, xysize=(w - 2 * e, h - 2 * e), pos=(e, e)), xysize=(w, h))

    # The size a picture comes out when it is fitted inside w by h with nothing cut off
    # (the same as fit="contain"). Used to draw a gold edge round the picture itself.
    def ig_contain_size(img, w, h):
        sw, sh = renpy.render(renpy.displayable(img), 4096, 4096, 0, 0).get_size()
        if sw <= 0 or sh <= 0:
            return (w, h)
        k = min(w / float(sw), h / float(sh))
        return (max(1, int(sw * k)), max(1, int(sh * k)))

    # An icon centred in a box. With glow=True the soft gold circle sits behind it
    # (the look of a button the mouse is over).
    def ig_slot_icon(name, size, color, w, h, glow=False, pad=None):
        icon = Transform(ig_icon(name, size, color), align=(0.5, 0.5))
        if glow:
            d = size + 2 * (store.ig_hover_glow_pad if pad is None else pad)
            return Fixed(Transform(ig_disc(d, store.ig_hover_glow_color, store.ig_hover_glow_alpha), align=(0.5, 0.5)), icon, xysize=(w, h))
        return Fixed(icon, xysize=(w, h))

    # ONE ROUND BAR BUTTON: an icon on a coloured disc, in a box of w by h so every
    # button is the same size. hover=True is the mouse-over look: the colours swap, a
    # thin edge keeps the disc visible on the cream, and the disc grows a little.
    # lit=True is the bell while something is pending (yellow, in both looks).
    # The colours and sizes are the ig_bar_ settings in core_instagab.rpy.
    def ig_circle_pic(name, w, h, hover=False, lit=False):
        d = store.ig_bar_circle_size
        if lit:
            disc, icon = store.ig_bar_pending_color, store.ig_bar_pending_icon_color
        elif hover:
            disc, icon = store.ig_bar_hover_circle_color, store.ig_bar_hover_icon_color
        else:
            disc, icon = store.ig_bar_circle_color, store.ig_bar_icon_color
        glyph = Transform(ig_icon(name, store.ig_bar_icon_in_circle, icon), align=(0.5, 0.5))
        if hover:
            e = store.ig_bar_hover_edge_width
            body = Fixed(ig_disc(d, store.ig_bar_hover_edge_color),
                         Transform(ig_disc(d - 2 * e, disc), pos=(e, e)),
                         glyph, xysize=(d, d))
            body = Transform(body, zoom=store.ig_bar_hover_zoom)
        else:
            body = Fixed(ig_disc(d, disc), glyph, xysize=(d, d))
        return Fixed(Transform(body, align=(0.5, 0.5)), xysize=(w, h))

    # ------------------------------------------------------------------
    # MOVING BETWEEN PAGES
    # ------------------------------------------------------------------

    # Remembers that Sam looked at someone's page ("emma") or at his feed ("feed").
    def ig_mark_seen(cid):
        if cid not in store.ig_seen:
            store.ig_seen.append(cid)

    # Puts the pictures Sam has seen into the Gallery: everything in his feed, and
    # every post on each page he opened. Nothing is added twice (gallery_add).
    # It runs when he leaves InstaGab, and after a friend request is answered.
    def ig_collect_seen():
        for cid in store.ig_seen:
            if cid == "feed":
                pairs = ig_feed()
            else:
                pairs = [(cid, key) for key, post in ig_posts(ig_person(cid))]
            for who, key in pairs:
                post = ig_post(who, key)
                if isinstance(post, dict) and post.get("image"):
                    gallery_add({"image": post["image"], "from": ig_person(who)["id"]})
        store.ig_seen = []

    ig_screen_names = ["instagab_feed", "instagab_comments", "instagab_profile", "instagab_messages", "instagab_pending", "instagab_dm_history", "instagab_likes", "instagab_follows"]

    def ig_close_all():
        # An old DM on screen borrowed the InstaGab chat look: give it back.
        if renpy.get_screen("instagab_dm_history"):
            store.chat_app = "whatshup"
        for n in ig_screen_names:
            renpy.hide_screen(n)

    # The actions that open an OLD DM chat (read only) with someone. "back" is where the
    # back arrow goes.
    def ig_open_dm_history(who, back):
        return [Function(ig_close_all), Function(ig_dm_seen, who), SetVariable("chat_app", "instagab"), Show("instagab_dm_history", who=who, back=back)]

    # An unread DM whose message is already there (unread_dm in a phone's start label)
    # has been opened: it is read now. Someone else holding the phone is snooping.
    def ig_dm_seen(who):
        if store.waiting_dms.get(who) != "":
            return
        waiting = dict(store.waiting_dms)
        waiting.pop(who, None)
        store.waiting_dms = waiting
        store.ig_unread = len(waiting)
        chat_note_reader(who)
        phone_snoop(who + ":dm")
        renpy.restart_interaction()

    # The Message button on someone's profile. A DM waiting for Sam starts its scripted chat
    # (the same as tapping its row on the messages page); otherwise the old messages show.
    def ig_message_action(who, back):
        label = store.waiting_dms.get(who)
        if label:
            return [Function(ig_close_all), ig_dm_go(label)]
        return ig_open_dm_history(who, ig_go("instagab_profile", who=who, back=back))

    # The actions that open an InstaGab page (and close the one you are on).
    #     action ig_go("instagab_profile", who="emma")
    def ig_go(name, **kw):
        return [Function(ig_close_all), Show(name, **kw)]

    # What opening a waiting DM does. A DM from the insta_ lines (insta_helpers.rpy) is
    # CALLED: when its chat ends, the line the story was waiting on carries on. Any
    # other DM is jumped to, as before (its label says where the story goes next).
    def ig_dm_go(label):
        if label in store.insta_return_dms:
            return [SetVariable("insta_called_dm", True), Call(label, from_current=True)]
        return Jump(label)

    # One short line of a message for a list row (Messages, the bell): cut with "..." after
    # ig_dm_preview_chars letters. An emoji counts as two letters and is never cut in half;
    # other text tags (bold and so on) are left out.
    def ig_preview(text):
        full = chat_text(text)
        limit = store.ig_dm_preview_chars
        out, n = [], 0
        for part in re.split(r"(\{[^}]*\})", full):
            if not part:
                continue
            if part.startswith("{"):
                if part.startswith("{image="):
                    if n + 2 > limit:
                        return "".join(out).rstrip() + "..."
                    out.append(part)
                    n += 2
                continue
            for ch in part:
                if n + 1 > limit:
                    return "".join(out).rstrip() + "..."
                out.append(ch)
                n += 1
        return "".join(out)

    # A post's field, with what the story's insta_ lines added to it on top.
    def ig_extra(post, field):
        ex = store.insta_post_extra.get(post.get("name")) if post.get("name") else None
        if ex and field in ex:
            return ex[field]
        return post.get(field)

    # Is there anything in InstaGab yet? The icon on the home screen only works once there is
    # (ig_lock_enabled in core_phone.rpy turns this off). Something is in InstaGab when the
    # story is waiting for Sam to open it, something is waiting for him (a DM, a friend request,
    # a notification), he has any messages, or his feed has a post.
    def ig_app_unlocked():
        if not store.ig_lock_enabled:
            return True
        if store.ig_scene_waiting or store.ig_unread > 0 or ig_pending_count() > 0:
            return True
        if ig_dm_rows():
            return True
        return len(ig_feed()) > 0

    # True if this id has a profile page (a commenter with no entry in ig_people is shown as plain words).
    def ig_has_profile(cid):
        return cid in store.ig_people

    # Opens someone's profile from the comments page. Its back button comes back to the
    # same post's comments.
    def ig_profile_from_comments(cid, who, key):
        return [Function(ig_close_all), Show("instagab_profile", who=cid, back=[Function(ig_close_all), Function(ig_open_comments, who, key)])]

    # The actions that leave InstaGab for the phone's home screen.
    def ig_leave():
        return [Function(ig_collect_seen), Function(ig_activity_clear), Function(ig_close_all), Show("phone_homescreen")]


##############################################################################
# FADES AND SLIDES
##############################################################################

# Something that fades in while the mouse is over the button it sits in, and
# fades out again when the mouse leaves. Used for the glow behind icons and the
# dimming of pictures.
transform ig_glow_on_hover(a):
    alpha 0.0
    on hover:
        linear 0.08 alpha a
    on idle:
        linear 0.08 alpha 0.0


##############################################################################
# SMALL PIECES USED BY THE PAGES
##############################################################################

# The background of every InstaGab screen (the room shows around the phone): the
# cream screen, the gold drawings, the status pills, the phone frame and the
# status bar. (The shared phone_pills, phone_frame and phone_statusbar come from
# phone_screens.rpy.)
screen instagab_backdrop():
    add Transform(ig_bg_shape, matrixcolor=TintMatrix(ig_bg_color)) xalign 1.0 ypos 50
    add Transform(ig_pattern, matrixcolor=TintMatrix(ig_pattern_color), alpha=ig_pattern_alpha) xalign 1.0 ypos 50
    use phone_pills
    add "phone_frame" xalign 1.0 ypos 50
    use phone_statusbar


# Stops the mouse wheel from rolling the game back while a page is open.
screen ig_keys():
    key "mousedown_4" action NullAction()
    key "mousedown_5" action NullAction()


# A flat band across the page, with a thin line on its top or bottom edge.
# Whatever is written under "use ig_band(...):" goes inside it.
screen ig_band(top, h, line="bottom"):
    fixed:
        xalign 1.0
        xoffset chat_xoffset
        ypos top
        xysize (ig_page_w, h)
        add Solid(ig_panel_color) alpha ig_panel_alpha
        if line == "bottom":
            add Solid(ig_line_color) ypos (h - 1) xysize (ig_page_w, 1)
        elif line == "top":
            add Solid(ig_line_color) xysize (ig_page_w, 1)
        transclude


# A scrolling window the width of the page, with its scroll handle. Whatever is
# written under "use ig_scroll(...):" scrolls inside it.
screen ig_scroll(vp_id, top, h, needed):
    viewport:
        id vp_id
        xalign 1.0
        xoffset chat_xoffset
        ypos top
        xysize (ig_page_w, h)
        mousewheel True
        vbox:
            xsize ig_page_w
            transclude
    use scroll_handle(vp_id, needed, top, h, ig_scroll_handle_color, ig_scroll_handle_hover_color, ig_scroll_handle_alpha)


# A thin gold edge round the inside of a box of w by h.
screen ig_gold_edge(w, h):
    $ e = ig_comments_image_edge_w
    add Solid(ig_comments_newest_line_color) xysize (w, e)
    add Solid(ig_comments_newest_line_color) xysize (w, e) ypos (h - e)
    add Solid(ig_comments_newest_line_color) xysize (e, h)
    add Solid(ig_comments_newest_line_color) xysize (e, h) xpos (w - e)


# THE HEART under a post (the feed and the comments page). A filled heart that always sits
# on the soft gold circle, so a white heart still shows on the cream. White until liked,
# then red. The circle reaches ig_heart_disc_pad beyond the heart.
screen ig_heart_btn(who, key, liked):
    $ box = ig_heart_size + 2 * ig_heart_disc_pad
    imagebutton:
        idle ig_slot_icon("heart_filled", ig_heart_size, (ig_like_color if liked else ig_heart_color), box, box, True, ig_heart_disc_pad)
        hover ig_slot_icon("heart_filled", ig_heart_size, (ig_like_color if liked else ig_icon_hover_color), box, box, True, ig_heart_disc_pad)
        action Function(ig_heart, who, key)


# THE OTHER ICONS under a post (comment, send, ribbon): the same look as the heart. A white
# icon on the soft gold circle, the hover colour with the mouse over it. act=None is
# visual only (no hover).
screen ig_round_btn(name, act=None):
    $ box = ig_heart_size + 2 * ig_heart_disc_pad
    if act is None:
        add ig_slot_icon(name, ig_heart_size, ig_heart_color, box, box, True, ig_heart_disc_pad)
    else:
        imagebutton:
            idle ig_slot_icon(name, ig_heart_size, ig_heart_color, box, box, True, ig_heart_disc_pad)
            hover ig_slot_icon(name, ig_heart_size, ig_icon_hover_color, box, box, True, ig_heart_disc_pad)
            action act


# An icon you can press. The icon sits in a box of w by h; with the mouse over it
# the gold circle shows behind it and it takes the hover colour.
screen ig_icon_btn(name, size, color, hover_color, w, h, act):
    imagebutton:
        idle ig_slot_icon(name, size, color, w, h)
        hover ig_slot_icon(name, size, hover_color, w, h, True)
        action act


# A BUTTON OF THE BOTTOM BAR: a round icon (ig_circle_pic). With the mouse over it the
# colours swap and it grows a little. "lit" is the bell while something is pending.
# enabled=False makes it a plain picture (on a friend request page the bar does nothing).
screen ig_circle_btn(name, w, h, act, lit=False, enabled=True):
    imagebutton:
        idle ig_circle_pic(name, w, h, False, lit)
        hover ig_circle_pic(name, w, h, True, lit)
        action act
        sensitive enabled


# A small round avatar. If the person has no avatar picture yet, a circle with
# their first letter shows instead.
screen ig_small_avatar(cid, size):
    $ av = ig_avatar_file(cid)
    if av:
        add AlphaMask(Transform(av, fit="cover", xysize=(size, size)), im.Scale(ig_avatar_mask, size, size))
    else:
        fixed:
            xysize (size, size)
            add ig_disc(size, ig_avatar_fallback_color)
            text cid[0].upper():
                align (0.5, 0.5)
                size int(size * 0.45)
                color ig_text_color
                font ig_font_bold


# An avatar with a ring round it. "ring" is how thick the ring is, "gap" the
# small space between the ring and the picture, and edge_color (if given) draws
# a hairline round the outside.
screen ig_ring_avatar(cid, size, ring, gap, ring_color, edge_color=None):
    $ outer = size + 2 * (ring + gap)
    fixed:
        xysize (outer, outer)
        if edge_color:
            add ig_disc(outer, edge_color)
            add ig_disc(outer - 2, ring_color) pos (1, 1)
        else:
            add ig_disc(outer, ring_color)
        if gap > 0:
            add ig_disc(size + 2 * gap, ig_panel_color) pos (ring, ring)
        fixed:
            pos (ring + gap, ring + gap)
            xysize (size, size)
            use ig_small_avatar(cid, size)


# The red badge with a number in it.
screen ig_badge(n, x, y):
    fixed:
        xpos x
        ypos y
        xysize (26, 26)
        add "badge"
        text ig_badge_text(n) size badge_size color "#ffffff" font font_badge align (0.5, 0.5)


# A line of words under a post (likes, caption, time), with a little space above and below.
screen ig_text_row(t, sz, color, fnt):
    vbox:
        xsize ig_page_w
        null height ig_post_row_pad
        text t:
            xpos ig_post_pad
            xsize (ig_page_w - 2 * ig_post_pad)
            size sz
            color color
            font fnt
        null height ig_post_row_pad


# The strip along the top of every page.
#   kind "feed"     camera, the InstaGab word, and the paper plane with its badge
#   kind "profile"  the user name, and a plus and a menu icon (Sam's own profile)
#   kind "back"     a back arrow and a title
screen ig_strip(kind, title="", back=None):
    $ plane_w = ig_strip_icon + 18
    use ig_band(ig_top, ig_strip_h):
        if kind == "feed":
            # The InstaGab logo (the DM screens' picture and colour; its size is ig_feed_logo_w/h).
            add Transform(ig_logo_text_image, fit="contain", xysize=(ig_feed_logo_w, ig_feed_logo_h), matrixcolor=TintMatrix(ig_dm_logo_color)) align (0.5, 0.5)
            fixed:
                xalign 1.0
                xoffset -9
                xysize (plane_w, ig_strip_h)
                use ig_icon_btn("dm", ig_strip_icon, ig_icon_color, ig_icon_hover_color, plane_w, ig_strip_h, ig_go("instagab_messages", back=ig_go("instagab_feed")))
            if ig_unread > 0:
                use ig_badge(ig_unread, ig_page_w - 18 - ig_strip_icon // 2 - 2, 2)

        elif kind == "profile":
            text title:
                xpos 18
                yalign 0.5
                size ig_strip_handle_size
                color ig_text_color
                font ig_font_bold
            hbox:
                xalign 1.0
                xoffset -18
                yalign 0.5
                spacing 22
                # VISUAL ONLY: the plus and the menu do nothing.
                add ig_icon("plus", ig_strip_icon - 2, ig_icon_color)
                add ig_icon("menu", ig_strip_icon - 2, ig_icon_color)

        else:
            $ glow_d = ig_strip_icon + 2 * ig_hover_glow_pad
            button:
                xpos 4
                yalign 0.5
                xysize (48, ig_strip_h)
                padding (0, 0)
                background None
                action (back or ig_go("instagab_feed"))
                fixed:
                    align (0.5, 0.5)
                    xysize (glow_d, glow_d)
                    add ig_disc(glow_d, ig_hover_glow_color) at ig_glow_on_hover(ig_hover_glow_alpha)
                    add ig_icon("back", ig_strip_icon - 4, ig_icon_color) align (0.5, 0.5)
            text title:
                xalign 0.5
                yalign 0.5
                size ig_strip_title_size
                color ig_text_color
                font ig_font_semi


# The bar along the bottom: home, search, plus and the bell (with its number). Each icon is a white picture on a round black disc (the ig_bar_ settings
# in core_instagab.rpy); with the mouse over it the colours swap. "page" is the page
# you are on:
#   "feed"      the home button does nothing on the feed itself
#   "pending"   the bell does nothing on the pending list itself
#   "profile"   Sam's profile page
#   "other"     any other page
# Search and plus are only drawn: they react to the mouse but do nothing yet.
# The bell opens the pending list. It turns yellow while something is pending.
screen ig_bar(page, enabled=True):
    $ slot_w = ig_page_w // 4
    use ig_band(ig_bar_top, ig_bar_height, "top"):

        # Home
        fixed:
            xysize (slot_w, ig_bar_height)
            use ig_circle_btn("home", slot_w, ig_bar_height, (NullAction() if page == "feed" else ig_go("instagab_feed")), False, enabled)

        # Search and plus (drawn only).
        # VISUAL ONLY: search does nothing for now (it is planned as a scripted event, where
        # Sam finds the profiles of new people). The plus does nothing (a post is scripted by hand).
        fixed:
            xpos slot_w
            xysize (slot_w, ig_bar_height)
            use ig_circle_btn("search", slot_w, ig_bar_height, NullAction(), False, enabled)
        fixed:
            xpos (2 * slot_w)
            xysize (slot_w, ig_bar_height)
            use ig_circle_btn("plus", slot_w, ig_bar_height, NullAction(), False, enabled)

        # The bell: opens the pending list. Yellow while anything is waiting.
        $ pending_n = ig_pending_count()
        fixed:
            xpos (3 * slot_w)
            xysize (slot_w, ig_bar_height)
            use ig_circle_btn("bell", slot_w, ig_bar_height, (NullAction() if page == "pending" else ig_go("instagab_pending")), pending_n > 0, enabled)
        if pending_n > 0:
            use ig_badge(pending_n, 3 * slot_w + slot_w // 2 + 8, 2)


##############################################################################
# THE FEED
##############################################################################

# Sam's avatar (with the plain or coloured ring) and "<name>'s Feed".
screen ig_feed_header():
    $ outer = ig_feed_avatar + 2 * ig_feed_ring
    $ title = chat_text(ig_feed_title)
    $ free_left = ig_pad + outer
    use ig_band(ig_top + ig_strip_h, ig_feed_band_h):
        # Tap the big avatar to open Sam's profile (the back arrow brings him here again)
        $ feed_glow_d = outer + 2 * ig_hover_glow_pad
        button:
            xpos ig_pad
            yalign 0.5
            xysize (outer, outer)
            padding (0, 0)
            background None
            action ig_go("instagab_profile", back=ig_go("instagab_feed"))
            fixed:
                align (0.5, 0.5)
                xysize (feed_glow_d, feed_glow_d)
                add ig_disc(feed_glow_d, ig_hover_glow_color) at ig_glow_on_hover(ig_hover_glow_alpha)
                fixed:
                    align (0.5, 0.5)
                    xysize (outer, outer)
                    if ig_unread > 0:
                        use ig_ring_avatar(ig_me(), ig_feed_avatar, ig_feed_ring, 0, ig_ring_color)
                    else:
                        use ig_ring_avatar(ig_me(), ig_feed_avatar, ig_feed_ring, 0, ig_ring_none_color, ig_ring_edge_color)
        text title:
            xpos ((free_left + ig_page_w) // 2 - ig_feed_title_shift)
            xanchor 0.5
            yalign 0.5
            size ig_fit_size(title, ig_feed_title_size, ig_page_w - free_left - 20)
            color ig_text_color
            font ig_font_bold
        add Solid(ig_comments_newest_line_color) xysize (ig_page_w, ig_comments_image_edge_w) ypos (ig_feed_band_h - ig_comments_image_edge_w)


# The poster at the top of a post: the ringed avatar and the user name.
screen ig_post_who(p):
    $ ring_box = ig_post_avatar + 2 * (ig_post_avatar_ring + 1)
    fixed:
        xysize (ig_page_w - 70, ig_post_header_h)
        fixed:
            xpos ig_post_pad
            yalign 0.5
            xysize (ring_box, ring_box)
            use ig_ring_avatar(p["id"], ig_post_avatar, ig_post_avatar_ring, 1, ig_ring_color)
        text ig_handle(p):
            xpos (ig_post_pad + ring_box + 10)
            yalign 0.5
            size ig_post_name_size
            color ig_text_color
            font ig_font_bold
            hover_color ig_hover_text_color
            hover_underline True


# ONE POST in the feed. The poster's name and avatar open that person's profile,
# the picture opens big, the heart likes (and un-likes), the ribbon saves, and
# the speech bubble, "View all comments" and "Add a comment..." open the
# comments page.
screen ig_post_body(who, key):
    $ p = ig_person(who)
    $ post = ig_post(who, key)
    $ lkey = p["id"] + ":" + key
    $ handle = ig_handle(p)
    $ n_comments = ig_comment_count(post, lkey)
    $ pic_h = int(ig_page_w * post.get("ratio", ig_post_ratio))
    $ liked = (ig_me() in ig_like_list(lkey, post))
    $ saved = ig_saved.get(lkey, False)
    $ box = ig_post_icon_size + ig_hover_glow_pad
    $ open_comments = Show("instagab_comments", who=p["id"], key=key)

    vbox:
        xsize ig_page_w

        # Who posted it, and the post menu dots.
        fixed:
            xysize (ig_page_w, ig_post_header_h)
            button:
                xysize (ig_page_w - 70, ig_post_header_h)
                padding (0, 0)
                background None
                action ig_go("instagab_profile", who=p["id"], back=ig_go("instagab_feed"))
                use ig_post_who(p)
            add ig_icon("dots_down", 22, ig_icon_color) xalign 1.0 xoffset -14 yalign 0.5

        # The picture, in a box of the same width as the page. Tap it to open the post's page.
        fixed:
            xysize (ig_page_w, pic_h)
            clipping True
            add Solid(ig_tile_colors[0])
            add post["image"]:
                xysize (ig_page_w, pic_h)
                fit ig_post_fit
                align (0.5, 0.5)
            button:
                xysize (ig_page_w, pic_h)
                padding (0, 0)
                background None
                # (Tapping the picture opens the post's page, with its likes and comments.
                # Tapping the picture there opens it full screen.)
                action [Function(ig_post_seen, lkey), open_comments]
                add Solid(ig_hover_dim_color) xysize (ig_page_w, pic_h) at ig_glow_on_hover(ig_hover_dim)
            # The caption, on a see-through pill at the bottom of the picture. No caption, no pill.
            if post.get("caption"):
                $ pill_text, pill_lines = ig_pill_caption(handle, post["caption"])
                $ pill_w = ig_page_w - 2 * ig_post_pad
                $ pill_h = int(ig_post_pill_text_size * 1.3) * pill_lines + 2 * ig_post_pill_vpad
                button:
                    xysize (pill_w, pill_h)
                    pos (ig_post_pad, pic_h - pill_h - ig_post_pill_margin)
                    padding (0, 0)
                    background None
                    action [Function(ig_post_seen, lkey), open_comments]
                    add Transform(Frame(wallpaper_pill_image, 17, 17, 17, 17), matrixcolor=TintMatrix(ig_post_pill_color), alpha=ig_post_pill_alpha) xysize (pill_w, pill_h)
                    text pill_text:
                        pos (ig_post_pill_pad, ig_post_pill_vpad)
                        xsize (pill_w - 2 * ig_post_pill_pad)
                        size ig_post_pill_text_size
                        color ig_post_pill_text_color
                        font ig_font

        # The heart, comment and send icons, and the ribbon on the right.
        fixed:
            xysize (ig_page_w, ig_post_icons_h)
            hbox:
                xpos (ig_post_pad - ig_heart_disc_pad)
                yalign 0.5
                spacing (ig_post_icon_gap - 2 * ig_heart_disc_pad)
                use ig_heart_btn(p["id"], key, liked)
                use ig_round_btn("comment", open_comments)
                # VISUAL ONLY: the share plane does nothing (a post shared with someone is scripted by hand).
                use ig_round_btn("share")
            fixed:
                xalign 1.0
                xoffset -(ig_post_pad - ig_heart_disc_pad)
                yalign 0.5
                xysize (ig_heart_size + 2 * ig_heart_disc_pad, ig_heart_size + 2 * ig_heart_disc_pad)
                use ig_round_btn(("bookmark_filled" if saved else "bookmark"), Function(ig_toggle, ig_saved, lkey))

        # The likes count: tap it to see who liked the post.
        button:
            padding (0, 0)
            background None
            action ig_go("instagab_likes", who=p["id"], key=key)
            use ig_text_row(ig_likes_text(post, lkey), ig_post_text_size, ig_text_color, ig_font_bold)

        # "View all 5 comments".
        if n_comments > 0:
            vbox:
                xsize ig_page_w
                null height ig_post_row_pad
                button:
                    xpos ig_post_pad
                    padding (0, 0)
                    background None
                    action open_comments
                    text ig_comments_text(n_comments) size ig_post_small_size color ig_muted_color font ig_font hover_color ig_hover_text_color hover_underline True
                null height ig_post_row_pad

        # "Add a comment..."
        fixed:
            xsize ig_page_w
            ysize ig_post_comment_h
            button:
                xpos ig_post_pad
                yalign 0.5
                padding (0, 0)
                background None
                action open_comments
                text ig_add_comment_word size ig_post_small_size color ig_muted_color font ig_font yalign 0.5 hover_color ig_hover_text_color hover_underline True

        if post.get("time"):
            use ig_text_row(chat_clean(post["time"]), ig_post_time_size, ig_muted_color, ig_font)

        null height 4


# SAM'S FEED: the first page of InstaGab. The posts of everyone in ig_feed_from,
# newest first, in a scrolling window.
screen instagab_feed():
    modal True
    zorder 10
    use instagab_backdrop
    use ig_keys
    on "show" action [Function(ig_mark_seen, "feed"), Function(ig_activity_seen)]

    $ feed_top = ig_top + ig_strip_h + ig_feed_band_h
    $ feed_h = ig_bar_top - feed_top

    use ig_strip("feed")
    use ig_feed_header
    use ig_scroll("ig_feed_vp", feed_top, feed_h, False):  # False: the feed has no scroll handle (the mouse wheel still scrolls it)
        for who, key in ig_feed():
            use ig_post_body(who, key)
    use ig_bar("feed")

    # « leaves InstaGab, and so does the circle button.
    use phone_nav(ig_leave(), ig_leave())


# A person's name on the comments page. If they have a profile, tapping it opens it
# (and its back button returns here). If not, it is just words.
screen ig_name_link(cid, name, who, key):
    if ig_has_profile(cid):
        button:
            padding (0, 0)
            background None
            action ig_profile_from_comments(cid, who, key)
            text name size ig_comment_text_size color ig_comment_text_color font ig_font_bold hover_color ig_hover_text_color hover_underline True
    else:
        text name size ig_comment_text_size color ig_comment_text_color font ig_font_bold


# THE COMMENTS PAGE. It fills the phone like a chat does. At the top: the poster's
# name and caption, then a larger version of the picture (tap it to see it big, tap
# again to come back). Under that, the comments, newest first. The newest one sits
# between two gold lines; a new comment takes its place and pushes the one before it
# down into the older ones. A drawn "Add a comment..." box sits at the bottom.
# Its settings are in core_instagab.rpy (section THE COMMENTS PAGE).
# The « button closes it.
screen instagab_comments(who, key):
    modal True
    zorder 20
    use instagab_backdrop
    use ig_keys
    on "show" action Function(ig_post_seen, who + ":" + key)

    $ p = ig_person(who)
    $ post = ig_post(who, key)
    $ lkey = who + ":" + key
    $ input_top = viewer_top + viewer_height - ig_sheet_bottom_gap - ig_sheet_input_h
    $ text_w = ig_page_w - 2 * ig_post_pad
    $ cap_w = ig_page_w - 2 * ig_post_pad
    $ cap_text = ig_clip_caption(post["caption"], ig_comment_font, ig_comment_text_size, cap_w, ig_comments_caption_lines) if post.get("caption") else ""
    $ line_h = int(ig_comment_text_size * 1.3)
    $ cap_h = 2 * ig_comments_caption_pad + line_h * (1 + ig_comments_caption_lines)
    $ cap_top = ig_top + ig_strip_h
    $ img_top = cap_top + cap_h
    $ img_h = ig_comments_image_h + 2 * ig_comments_image_pad
    $ list_top = img_top + img_h + ig_comments_image_gap
    $ liked = (ig_me() in ig_like_list(lkey, post))
    $ list_h = input_top - list_top
    $ lines = [(cid, ig_handle_of(cid), words) for cid, words in reversed(ig_comment_list(post) + ig_added_comments.get(lkey, []))]
    $ offer = ig_comment_now(who, key)

    # The hint box (hints.rpy) needs to know which post is open, and whether the pills are.
    on "show" action SetVariable("ig_comments_view", (who, key))
    on "hide" action [SetVariable("ig_comments_view", None), SetVariable("ig_pills_open", False)]

    use ig_strip("back", ig_comments_title, [Hide("instagab_comments")])

    # The poster's name and the caption.
    fixed:
        xalign 1.0
        xoffset chat_xoffset
        ypos cap_top
        xysize (ig_page_w, cap_h)
        add Solid(ig_caption_bg_color)
        add Solid(ig_line_color) ypos (cap_h - 1) xysize (ig_page_w, 1)
        vbox:
            xpos ig_post_pad
            ypos ig_comments_caption_pad
            xsize cap_w
            use ig_name_link(p["id"], ig_handle(p), who, key)
            if cap_text:
                text cap_text:
                    xsize cap_w
                    size ig_comment_text_size
                    color ig_comment_text_color
                    font ig_comment_font

    # The larger picture. Tap it to see it big.
    fixed:
        xalign 1.0
        xoffset chat_xoffset
        ypos img_top
        xysize (ig_page_w, img_h)
        add Solid(ig_comments_image_bg)
        if post.get("image"):
            # The picture, fitted, with a thin gold edge round it.
            $ edge = ig_comments_image_edge_w
            $ pic_w, pic_h = ig_contain_size(post["image"], ig_page_w - ig_comments_side_w - ig_comments_side_gap - 2 * ig_post_pad - 2 * edge, ig_comments_image_h - 2 * edge)
            # The picture, a small gap, then the heart and the likes count: one group, centred in the box.
            hbox:
                align (0.5, 0.5)
                spacing ig_comments_side_gap
                fixed:
                    xysize (pic_w + 2 * edge, pic_h + 2 * edge)
                    yalign 0.5
                    add Solid(ig_comments_newest_line_color)
                    add Transform(post["image"], xysize=(pic_w, pic_h)) pos (edge, edge)
                    button:
                        xysize (pic_w + 2 * edge, pic_h + 2 * edge)
                        padding (0, 0)
                        background None
                        action Show("image_preview", img=post["image"], wallpaper_btn=False)
                        add Solid(ig_hover_dim_color) xysize (pic_w + 2 * edge, pic_h + 2 * edge) at ig_glow_on_hover(ig_hover_dim)
                # The heart and the likes count on one line, level with the bottom of the
                # picture (tap the count to see who liked the post).
                hbox:
                    yalign 1.0
                    spacing 6
                    use ig_heart_btn(who, key, liked)
                    button:
                        yalign 0.5
                        padding (0, 0)
                        background None
                        action ig_go("instagab_likes", who=p["id"], key=key)
                        text ig_likes_text(post, lkey) size ig_post_text_size color ig_text_color font ig_font_bold

    # A thin gold edge round the whole post: the name and caption and the picture together.
    fixed:
        xalign 1.0
        xoffset chat_xoffset
        ypos cap_top
        xysize (ig_page_w, cap_h + img_h)
        use ig_gold_edge(ig_page_w, cap_h + img_h)

    # The comments, newest first. The newest sits between two gold lines.
    use ig_scroll("ig_comments_vp", list_top, list_h, len(lines) * (2 * line_h + ig_comment_gap) + 40 > list_h):
        if lines:
            add Solid(ig_comments_newest_line_color) xysize (ig_page_w, ig_comments_newest_line_w)
            frame:
                xsize ig_page_w
                padding (ig_post_pad, 10, ig_post_pad, 10)
                background Solid(ig_comments_newest_color)
                vbox:
                    spacing 6
                    text ig_comments_latest_word size ig_comments_latest_size color ig_comments_latest_color font ig_font_semi
                    use ig_comment_row(lines[0][0], lines[0][1], lines[0][2], who, key, text_w)
            add Solid(ig_comments_newest_line_color) xysize (ig_page_w, ig_comments_newest_line_w)
            null height ig_comment_gap
            vbox:
                xsize ig_page_w
                spacing ig_comment_gap
                for cid, name, words in lines[1:]:
                    frame:
                        xsize ig_page_w
                        padding (ig_post_pad, 0, ig_post_pad, 0)
                        background None
                        use ig_comment_row(cid, name, words, who, key, text_w)
            null height 8
        else:
            # No comments yet: the gold line under the picture and the word "Comments",
            # so the eye sees where they will go.
            add Solid(ig_comments_newest_line_color) xysize (ig_page_w, ig_comments_newest_line_w)
            null height 10
            text ig_comments_empty_word xpos ig_post_pad size ig_comments_latest_size color ig_comments_latest_color font ig_font_semi

    # The "Add a comment..." box. When the story gives Sam a menu for this post,
    # tapping it opens the pills. With no menu but a "comment_thought", it shows that thought.
    $ c_thought = "" if offer else ig_comment_thought(post)
    use ig_band(input_top, ig_sheet_input_h, "top"):
        add Transform(composer_bar_image, matrixcolor=TintMatrix(ig_dm_bar_color)) align (0.5, 0.5)
        add Transform(composer_emoji_image, matrixcolor=TintMatrix(ig_dm_icon_color)) xalign 1.0 xoffset -34 yalign 0.5
        button:
            xysize (ig_page_w, ig_sheet_input_h)
            padding (0, 0)
            background None
            if offer:
                action ToggleVariable("ig_pills_open")
            elif c_thought:
                action Function(ig_show_comment_thought, lkey, c_thought)
            else:
                action NullAction()
            # Pink and underlined under the mouse, like every word you can press, but only
            # when tapping it does something (comment buttons, or a comment_thought).
            if offer or c_thought:
                text ig_add_comment_word xpos 34 yalign 0.5 size ig_post_small_size color ig_muted_color font ig_font hover_color ig_hover_text_color hover_underline True
            else:
                text ig_add_comment_word xpos 34 yalign 0.5 size ig_post_small_size color ig_muted_color font ig_font

    # The menu pills, just above the box.
    if offer and ig_pills_open:
        $ look = ig_comment_look()
        fixed:
            xalign 1.0
            xoffset chat_xoffset
            xysize (ig_page_w, input_top - 8)
            vbox:
                xalign 0.5
                yalign 1.0
                spacing ig_comment_pill_gap
                for i, o in enumerate(offer):
                    button:
                        xalign 0.5
                        xsize ig_comment_pill_width
                        padding (reply_border_width, reply_border_width)
                        background reply_pill(look["border"], look["border_alpha"])
                        hover_background reply_pill(look["hborder"], look["hborder_alpha"])
                        action [Function(ig_pick_comment, who, key, i), SetVariable("ig_pills_open", False)]
                        frame:
                            xfill True
                            padding (reply_button_pad_x - reply_border_width, ig_comment_pill_pad_y)
                            background reply_pill(look["body"], look["body_alpha"])
                            hover_background reply_pill(look["hbody"], look["hbody_alpha"])
                            text chat_text(o["label"]):
                                xalign 0.5
                                text_align 0.5
                                size reply_text_size
                                color look["text"]
                                hover_color look["hover_text"]
                                font font_reply

    # (The timer that lands the replies is ig_reply_clock, below. It is always on, so closing
    # this page can't stop it.)

    # « closes the page, and the circle button leaves InstaGab.
    use phone_nav([Hide("instagab_comments")], ig_leave())


# A tap anywhere (or the space bar, or Enter) lets the story go on after a scripted
# InstaGab scene. It is drawn above the comments page, which would otherwise take the click.
# The hint box on the left says "Tap to continue." while it waits.
screen ig_tap_continue():
    zorder 30
    key "K_SPACE" action Return(True)
    key "K_RETURN" action Return(True)
    key "K_KP_ENTER" action Return(True)
    button:
        xfill True
        yfill True
        background None
        action Return(True)


# One comment on the comments page: the small avatar, the name (tap it for their
# profile) and the words.
screen ig_comment_row(cid, name, words, who, key, text_w):
    vbox:
        use ig_name_link(cid, name, who, key)
        text chat_text(words):
            xsize text_w
            size ig_comment_text_size
            color ig_comment_text_color
            font ig_comment_font


##############################################################################
# PROFILES
##############################################################################

# The top part of a profile: the avatar with its ring and online circle, the
# name and the three numbers beside it, the bio, the two buttons and the picture tab.
screen ig_profile_header(p, own, request=False, can_follow=True, back=None):
    $ outer = ig_avatar_size + 2 * ig_ring_width
    $ name = ig_name(p)
    $ dot_full = ig_dot_size + 2 * ig_dot_ring
    $ dot_edge = int((outer / 2.0) * 0.7071)
    $ dot_x = ig_pad + outer // 2 + dot_edge - dot_full // 2 + ig_dot_nudge[0]
    $ dot_y = ig_pad + outer // 2 + dot_edge - dot_full // 2 + ig_dot_nudge[1]
    $ free_left = ig_pad + outer
    $ mid_x = (free_left + ig_page_w) // 2 - ig_name_shift
    $ cy = ig_pad + outer // 2
    # Only real pictures are counted (placeholder numbers and blank tiles are not).
    $ counts = [(len([1 for k, q in ig_posts(p) if isinstance(q, dict) and q.get("image")]), ig_posts_label), (ig_followers(p), ig_followers_label), (ig_following(p), ig_following_label)]
    $ group_w = ig_group_widths(counts)
    $ total_w = sum(group_w) + ig_number_gap * (len(counts) - 1)
    $ bio_y = ig_pad + outer + 10
    $ buttons_y = bio_y + 52
    $ tab_y = buttons_y + ig_pill_h + 14
    $ btn_w = ig_pill_w
    $ row_x = (ig_page_w - (2 * btn_w + ig_pill_gap)) // 2
    $ follows = (not own) and ig_follows(p["id"])
    $ btn_labels = [ig_own_button_1, ig_own_button_2] if own else [(ig_other_button_1 if follows else ig_other_button_follow), ig_other_button_2]

    fixed:
        xysize (ig_page_w, tab_y + 40)
        add Solid(ig_panel_color) alpha ig_panel_alpha

        # The avatar with its ring, and the online / offline circle on its edge.
        fixed:
            pos (ig_pad, ig_pad)
            xysize (outer, outer)
            use ig_ring_avatar(p["id"], ig_avatar_size, ig_ring_width, 0, ig_ring_color)
        if ig_dot_show:
            add ig_disc(dot_full, ig_dot_ring_color) pos (dot_x, dot_y)
            add ig_disc(ig_dot_size, (ig_dot_online_color if ig_is_online(p["id"]) else ig_dot_offline_color)) pos (dot_x + ig_dot_ring, dot_y + ig_dot_ring)

        # The name, centred in the space to the right of the avatar.
        text name:
            xpos mid_x
            xanchor 0.5
            ypos (cy - 16)
            yanchor 0.5
            size ig_fit_size(name, ig_name_size, ig_page_w - free_left - 20)
            color ig_text_color
            font ig_font_bold

        # Posts, followers, following: a tight group under the name.
        hbox:
            xpos (mid_x - total_w // 2)
            ypos (cy + 6)
            spacing ig_number_gap
            for i in range(len(counts)):
                # Followers and Following can be tapped: the list of those people
                # (not while a friend request card covers the page).
                if i > 0 and can_follow:
                    button:
                        xsize group_w[i]
                        padding (0, 0)
                        background None
                        action ig_go("instagab_follows", who=p["id"], which=("followers" if i == 1 else "following"), back=ig_go("instagab_profile", who=p["id"], back=back))
                        vbox:
                            xsize group_w[i]
                            text ig_count(counts[i][0]) xalign 0.5 size ig_number_size color ig_text_color hover_color ig_hover_text_color font ig_font_bold
                            text counts[i][1] xalign 0.5 size ig_label_size color ig_label_color hover_color ig_hover_text_color font ig_font
                else:
                    vbox:
                        xsize group_w[i]
                        text ig_count(counts[i][0]) xalign 0.5 size ig_number_size color ig_text_color font ig_font_bold
                        text counts[i][1] xalign 0.5 size ig_label_size color ig_label_color font ig_font

        # The bio.
        text chat_text(p["bio"]):
            pos (ig_pad, bio_y)
            xsize (ig_page_w - 2 * ig_pad)
            size ig_bio_size
            color ig_text_color
            font ig_font

        # The two buttons. On someone else's page the first one is Follow / Following and
        # really works (but not while a friend request card is covering the page). The
        # other is the Message button: it starts the DM waiting for Sam, or shows the old messages
        # (not while a friend request card covers the page). On Sam's own page both are only
        # drawn. (On a friend request the real Accept and Decline are on
        # the card, ig_request_card.)
        for i in range(2):
            if i == 0 and not own and can_follow:
                button:
                    pos (row_x, buttons_y)
                    xysize (btn_w, ig_pill_h)
                    padding (0, 0)
                    background ig_edged_pill(btn_w, ig_pill_h, (ig_button_color if follows else ig_follow_button_color))
                    hover_background ig_edged_pill(btn_w, ig_pill_h, ig_follow_hover_color)
                    action Function(ig_toggle_follow, p["id"])
                    text btn_labels[0] align (0.5, 0.5) size ig_button_text_size color ig_text_color font ig_font_semi
            elif i == 1 and not own and can_follow:
                button:
                    pos (row_x + btn_w + ig_pill_gap, buttons_y)
                    xysize (btn_w, ig_pill_h)
                    padding (0, 0)
                    background ig_edged_pill(btn_w, ig_pill_h, ig_button_color)
                    hover_background ig_edged_pill(btn_w, ig_pill_h, ig_follow_hover_color)
                    action ig_message_action(p["id"], back)
                    text btn_labels[1] align (0.5, 0.5) size ig_button_text_size color ig_text_color font ig_font_semi
            else:
                fixed:
                    pos (row_x + i * (btn_w + ig_pill_gap), buttons_y)
                    xysize (btn_w, ig_pill_h)
                    add ig_edged_pill(btn_w, ig_pill_h, ig_button_color)
                    text btn_labels[i] align (0.5, 0.5) size ig_button_text_size color ig_text_color font ig_font_semi

        # The picture tab: a thin line, the grid icon and a darker line under it.
        add Solid(ig_line_color) ypos (tab_y - 1) xysize (ig_page_w, 1)
        add ig_icon("grid", 22, ig_icon_color) xalign 0.5 ypos (tab_y + 8)
        add Solid(ig_text_color) ypos (tab_y + 38) xysize (ig_page_w, 2)


# THE FRIEND REQUEST CARD. It sits over the person's page, so the player can see
# their name and pictures. The phone behind it is shaded, like the thought card
# (phone_dim_percent). The card has the InstaGab logo, the title, Accept and Decline
# (they end the story's wait with "accept" or "decline") and View profile, which takes
# the card away so Sam can look at the page (ig_review_exit brings it back).
# view_action is what View profile does; the profile screen gives it.
# Its words and place are in core_instagab.rpy (section the friend request card).
screen ig_request_card(view_action):
    $ card_pad = 20
    $ pill_w = ig_pill_w
    $ pill_h = ig_pill_h
    $ row_x = (new_banner_width - (2 * pill_w + ig_pill_gap)) // 2
    $ row_y = ig_request_card_h - 2 * pill_h - ig_pill_gap - 20

    add AlphaMask(Solid(ig_request_dim_color(), xysize=(471, 945)), phone_screen_mask):
        at thought_fade
        xalign 1.0
        ypos 50

    fixed:
        at thought_fade
        xalign 1.0
        xoffset banner_x
        ypos ig_request_card_y
        yanchor 0.5
        xsize new_banner_width
        ysize ig_request_card_h

        add Frame("new_banner_fill", 20, 20, 20, 20) xsize new_banner_width ysize ig_request_card_h matrixcolor TintMatrix(ig_panel_color) alpha ig_notice_alpha
        add Frame("new_banner_edge", 20, 20, 20, 20) xsize new_banner_width ysize ig_request_card_h matrixcolor TintMatrix(ig_notice_border_color) alpha ig_notice_border_alpha

        add Transform(ig_logo_icon_image, fit="contain", xysize=(ig_request_logo_size, ig_request_logo_size)) xalign 0.5 ypos 16

        text ig_request_title:
            xalign 0.5
            ypos (16 + ig_request_logo_size + 8)
            size ig_strip_title_size
            color ig_text_color
            font ig_font_bold

        for i in range(2):
            button:
                pos (row_x + i * (pill_w + ig_pill_gap), row_y)
                xysize (pill_w, pill_h)
                padding (0, 0)
                background ig_edged_pill(pill_w, pill_h, (ig_request_accept_color if i == 0 else ig_button_color))
                hover_background ig_edged_pill(pill_w, pill_h, ig_request_hover_color)
                action Return("accept" if i == 0 else "decline")
                text (ig_request_accept_text if i == 0 else ig_request_decline_text) align (0.5, 0.5) size ig_button_text_size color ig_text_color font ig_font_semi

        button:
            pos ((new_banner_width - pill_w) // 2, row_y + pill_h + ig_pill_gap)
            xysize (pill_w, pill_h)
            padding (0, 0)
            background ig_edged_pill(pill_w, pill_h, ig_button_color)
            hover_background ig_edged_pill(pill_w, pill_h, ig_request_hover_color)
            action view_action
            text ig_request_view_text align (0.5, 0.5) size ig_button_text_size color ig_text_color font ig_font_semi


# THE EXIT BUTTON while Sam looks at a friend request's page (View profile on the card).
# Tapping it brings the card back. exit_action is what it does; the profile screen gives it.
screen ig_review_exit(exit_action):
    button:
        xalign 1.0
        xoffset (banner_x - (new_banner_width - ig_pill_w) // 2)
        ypos ig_request_exit_y
        xysize (ig_pill_w, ig_pill_h)
        padding (0, 0)
        background ig_edged_pill(ig_pill_w, ig_pill_h, ig_request_accept_color)
        hover_background ig_edged_pill(ig_pill_w, ig_pill_h, ig_request_hover_color)
        action exit_action
        text ig_request_exit_text align (0.5, 0.5) size ig_button_text_size color ig_text_color font ig_font_semi


# Someone's profile page. It shows Sam's unless a person is given:
#     Show("instagab_profile", who="megan")
# The scroll window and the scroll handle are the same shared pieces the
# Gallery uses (gallery.rpy and phone_screens.rpy).
screen instagab_profile(who=None, back=None, request=False):
    modal True
    zorder 10
    default reviewing = False       # a friend request page: True while Sam looks at the page without the card
    use instagab_backdrop
    use ig_keys
    on "show" action Function(ig_mark_seen, ig_person(who)["id"])

    $ p = ig_person(who)
    $ own = (p["id"] == ig_me())
    $ p_top = ig_top + ig_strip_h
    $ p_h = ig_bar_top - p_top
    $ cols = ig_grid_columns
    $ tile = (ig_page_w - 2 * ig_grid_indent - ig_grid_gap * (cols - 1)) // cols
    # The game fills the grid with blank tiles up to ig_grid_min_tiles, so a page never looks empty.
    $ posts = ig_posts(p)
    $ posts = posts + [("blank", 0)] * max(0, ig_grid_min_tiles - len(posts))
    $ inner = tile - 2 * ig_tile_edge_width
    $ grid_h = grid_content_height(len(posts), cols, tile, ig_grid_gap)

    if own:
        use ig_strip("profile", ig_handle(p))
    elif request:
        use ig_strip("back", ig_handle(p), [NullAction()])
    else:
        use ig_strip("back", ig_handle(p), back)

    use ig_scroll("ig_profile_vp", p_top, p_h, (ig_header_h() + ig_grid_gap + grid_h) > p_h):
        use ig_profile_header(p, own, request, (not request) or reviewing, back)
        null height ig_grid_gap
        vbox:
            xoffset ig_grid_indent
            spacing ig_grid_gap
            for start in range(0, len(posts), cols):
                hbox:
                    spacing ig_grid_gap
                    for i in range(start, min(start + cols, len(posts))):
                        $ post = posts[i][1]
                        fixed:
                            xysize (tile, tile)
                            clipping True
                            if isinstance(post, dict) and post.get("image"):
                                # A real post: the picture, cropped square to fill the tile. Tap it to open
                                # the post's page (likes and comments); tap the picture there to see it big.
                                add Transform(post["image"], fit="cover", xysize=(tile, tile))
                                button:
                                    xysize (tile, tile)
                                    padding (0, 0)
                                    background None
                                    action [Function(ig_post_seen, p["id"] + ":" + posts[i][0]), Show("instagab_comments", who=p["id"], key=posts[i][0])]
                                    add Solid(ig_hover_dim_color) xysize (tile, tile) at ig_glow_on_hover(ig_hover_dim)
                            else:
                                add Solid(ig_tile_edge_color)
                                add Solid(ig_tile_colors[i % len(ig_tile_colors)]) pos (ig_tile_edge_width, ig_tile_edge_width) xysize (inner, inner)

    use ig_bar(("profile" if own else "other"), not request)

    # « goes back one step, and the circle button goes to the phone's home screen.
    # On a friend request they are only pictures: the player must answer.
    if request:
        use phone_nav
    else:
        use phone_nav((back or ig_go("instagab_feed")), ig_leave())

    # A friend request: the card goes on top of everything, with the phone shaded behind it.
    # View profile takes the card away (reviewing) and the Exit button brings it back.
    if request and not reviewing:
        use ig_request_card(SetScreenVariable("reviewing", True))
    if request and reviewing:
        use ig_review_exit(SetScreenVariable("reviewing", False))


##############################################################################
# MESSAGES
##############################################################################

# SAM'S MESSAGES. The list in ig_dm_items. The red badge goes down as each waiting
# DM is opened, not when this page opens.
screen instagab_messages(back=None):
    modal True
    zorder 10
    use instagab_backdrop
    use ig_keys

    # The red number keeps counting the DMs still waiting to be opened. (A number the
    # story set by hand, with nothing waiting behind it, clears here.)
    on "show" action Function(ig_set_unread, len(waiting_dms))

    $ m_top = ig_top + ig_strip_h
    $ m_h = ig_bar_top - m_top
    $ rows = ig_dm_rows()

    use ig_strip("back", ig_messages_title, back)
    use ig_scroll("ig_messages_vp", m_top, m_h, len(rows) * ig_dm_row_h > m_h):
        if not rows:
            null height 40
            text ig_dm_empty_text xalign 0.5 size 17 color ig_muted_color font ig_font
        for row in rows:
            $ unread = row.get("unread")
            # A waiting DM opens its chat when tapped. Other rows are only shown.
            $ row_action = ([Function(ig_close_all), ig_dm_go(row["label"])] if row.get("label") else (ig_open_dm_history(row["id"], ig_go("instagab_messages", back=back)) if (row["id"] + ":dm") in chat_history else NullAction()))
            $ can_open = (bool(row.get("label")) or (row["id"] + ":dm") in chat_history)
            fixed:
                xysize (ig_page_w, ig_dm_row_h)
                button:
                    pos (ig_dm_pill_side, ig_dm_pill_gap // 2)
                    xysize (ig_page_w - 2 * ig_dm_pill_side, ig_dm_row_h - ig_dm_pill_gap)
                    padding (0, 0)
                    background ig_edged_pill(ig_page_w - 2 * ig_dm_pill_side, ig_dm_row_h - ig_dm_pill_gap, ig_button_color)
                    hover_background ig_edged_pill(ig_page_w - 2 * ig_dm_pill_side, ig_dm_row_h - ig_dm_pill_gap, (ig_follow_hover_color if can_open else ig_button_color))
                    action row_action
                    fixed:
                        xysize (ig_page_w - 2 * ig_dm_pill_side, ig_dm_row_h - ig_dm_pill_gap)
                        fixed:
                            xpos ig_post_pad
                            yalign 0.5
                            xysize (ig_dm_avatar, ig_dm_avatar)
                            use ig_small_avatar(row["id"], ig_dm_avatar)
                        vbox:
                            xpos (ig_post_pad + ig_dm_avatar + 12)
                            yalign 0.5
                            spacing 2
                            text ig_name(ig_person(row["id"])) size ig_dm_name_size color ig_text_color font (ig_font_bold if unread else ig_font_semi)
                            text ig_preview(row.get("text", "")) size ig_dm_text_size color ig_text_color font (ig_font_semi if unread else ig_font)
                        if unread:
                            add ig_disc(10, ig_ring_color) xalign 1.0 xoffset -18 yalign 0.5
    use ig_bar("other")

    use phone_nav((back or ig_go("instagab_feed")), ig_leave())


##############################################################################
# THE PENDING LIST
# The bell in the bottom bar. Everything waiting for Sam, oldest first: DMs, friend
# requests and the pop-up kinds (likes, comments, mentions). Tapping a row does the
# obvious thing (ig_pending_action). The pop-up kinds leave the list once Sam has
# looked at it; a DM and a friend request stay until he deals with them.
##############################################################################

screen instagab_pending(back=None):
    modal True
    zorder 10
    use instagab_backdrop
    use ig_keys

    on "hide" action Function(ig_pending_clear_passive)

    $ m_top = ig_top + ig_strip_h
    $ m_h = ig_bar_top - m_top
    $ rows = ig_pending_rows()
    # The gold line between the rows (ig_pending_line_show in core_instagab.rpy).
    $ line_h = ig_pending_line_w if (ig_pending_line_show and rows) else 0

    use ig_strip("back", ig_pending_title, back)
    use ig_scroll("ig_pending_vp", m_top, m_h, len(rows) * (ig_dm_row_h + line_h) + line_h > m_h):
        if not rows:
            null height 40
            text ig_pending_empty_text xalign 0.5 size 17 color ig_muted_color font ig_font
        if line_h:
            add Solid(ig_pending_line_color) xysize (ig_page_w, line_h)
        for row in rows:
            $ needs_you = row["kind"] in ("dm", "follow_request")
            button:
                xysize (ig_page_w, ig_dm_row_h)
                padding (0, 0)
                background None
                action ig_pending_action(row)
                fixed:
                    xysize (ig_page_w, ig_dm_row_h)
                    fixed:
                        xpos ig_post_pad
                        yalign 0.5
                        xysize (ig_dm_avatar, ig_dm_avatar)
                        use ig_small_avatar(row["who"], ig_dm_avatar)
                    vbox:
                        xpos (ig_post_pad + ig_dm_avatar + 12)
                        yalign 0.5
                        spacing 2
                        text contact_display(row["who"]) size ig_dm_name_size color ig_text_color font (ig_font_bold if needs_you else ig_font_semi)
                        text ig_preview(row.get("text", "")) size ig_dm_text_size color (ig_text_color if needs_you else ig_muted_color) font (ig_font_semi if needs_you else ig_font)
                    if row.get("image"):
                        add Transform(row["image"], fit="cover", xysize=(ig_notice_thumb, ig_notice_thumb)) xalign 1.0 xoffset -18 yalign 0.5
                    elif needs_you:
                        add ig_disc(10, ig_ring_color) xalign 1.0 xoffset -18 yalign 0.5
            if line_h:
                add Solid(ig_pending_line_color) xysize (ig_page_w, line_h)
    use ig_bar("pending")

    use phone_nav((back or ig_go("instagab_feed")), ig_leave())


# WHO LIKED A POST: opened by tapping the likes count under it. Newest first.
# If the post's number is bigger than the names known, the last row says
# "and 240 others".
screen instagab_likes(who, key, back=None):
    modal True
    zorder 10
    use instagab_backdrop
    use ig_keys

    $ post = ig_post(who, key)
    $ lkey = who + ":" + key
    $ names = list(reversed(ig_like_list(lkey, post)))
    $ others = ig_like_count(post, lkey) - len(names)
    $ m_top = ig_top + ig_strip_h
    $ m_h = ig_bar_top - m_top
    $ n_rows = len(names) + (1 if others > 0 else 0)

    use ig_strip("back", ig_likes_title, (back or ig_go("instagab_feed")))
    use ig_scroll("ig_likes_vp", m_top, m_h, n_rows * ig_dm_row_h > m_h):
        if not n_rows:
            null height 40
            text ig_likes_empty_text xalign 0.5 size 17 color ig_muted_color font ig_font
        for cid in names:
            $ can_open = ig_has_profile(cid)
            fixed:
                xysize (ig_page_w, ig_dm_row_h)
                button:
                    pos (ig_dm_pill_side, ig_dm_pill_gap // 2)
                    xysize (ig_page_w - 2 * ig_dm_pill_side, ig_dm_row_h - ig_dm_pill_gap)
                    padding (0, 0)
                    background ig_edged_pill(ig_page_w - 2 * ig_dm_pill_side, ig_dm_row_h - ig_dm_pill_gap, ig_button_color)
                    hover_background ig_edged_pill(ig_page_w - 2 * ig_dm_pill_side, ig_dm_row_h - ig_dm_pill_gap, (ig_follow_hover_color if can_open else ig_button_color))
                    action (ig_go("instagab_profile", who=cid, back=ig_go("instagab_likes", who=who, key=key, back=back)) if ig_has_profile(cid) else NullAction())
                    fixed:
                        xysize (ig_page_w - 2 * ig_dm_pill_side, ig_dm_row_h - ig_dm_pill_gap)
                        fixed:
                            xpos ig_post_pad
                            yalign 0.5
                            xysize (ig_dm_avatar, ig_dm_avatar)
                            use ig_small_avatar(cid, ig_dm_avatar)
                        vbox:
                            xpos (ig_post_pad + ig_dm_avatar + 12)
                            yalign 0.5
                            spacing 2
                            text ig_handle_of(cid) size ig_dm_name_size color ig_text_color font ig_font_bold
                            text contact_display(cid) size ig_dm_text_size color ig_text_color font ig_font
                        add ig_icon("heart_filled", 22, ig_like_color) xalign 1.0 xoffset -18 yalign 0.5
        if others > 0:
            null height 10
            text (ig_likes_others_text % ig_count(others)) xpos ig_post_pad size ig_dm_text_size color ig_muted_color font ig_font
    use ig_bar("feed")

    use phone_nav((back or ig_go("instagab_feed")), ig_leave())


# FOLLOWERS / FOLLOWING: opened by tapping those numbers on a page. which is
# "followers" or "following". Tap a name to open that person's page. If the
# number is bigger than the people named, the last row says "and 60 others".
screen instagab_follows(who, which, back=None):
    modal True
    zorder 10
    use instagab_backdrop
    use ig_keys

    $ p = ig_person(who)
    $ names = ig_follower_ids(who) if which == "followers" else ig_following_ids(who)
    $ others = (ig_followers(p) if which == "followers" else ig_following(p)) - len(names)
    $ title = ig_follows_followers_title if which == "followers" else ig_follows_following_title
    $ m_top = ig_top + ig_strip_h
    $ m_h = ig_bar_top - m_top
    $ line_h = ig_pending_line_w if (ig_pending_line_show and names) else 0
    $ n_rows = len(names) + (1 if others > 0 else 0)
    $ me_back = ig_go("instagab_follows", who=who, which=which, back=back)

    use ig_strip("back", title, (back or ig_go("instagab_profile", who=who)))
    use ig_scroll("ig_follows_vp", m_top, m_h, len(names) * (ig_dm_row_h + line_h) + line_h + (40 if others > 0 else 0) > m_h):
        if not n_rows:
            null height 40
            text ig_follows_empty_text xalign 0.5 size 17 color ig_muted_color font ig_font
        if line_h:
            add Solid(ig_pending_line_color) xysize (ig_page_w, line_h)
        for cid in names:
            fixed:
                xysize (ig_page_w, ig_dm_row_h)
                button:
                    pos (ig_dm_pill_side, ig_dm_pill_gap // 2)
                    xysize (ig_page_w - 2 * ig_dm_pill_side, ig_dm_row_h - ig_dm_pill_gap)
                    padding (0, 0)
                    background ig_edged_pill(ig_page_w - 2 * ig_dm_pill_side, ig_dm_row_h - ig_dm_pill_gap, ig_button_color)
                    hover_background ig_edged_pill(ig_page_w - 2 * ig_dm_pill_side, ig_dm_row_h - ig_dm_pill_gap, ig_follow_hover_color)
                    action ig_go("instagab_profile", who=cid, back=me_back)
                    fixed:
                        xysize (ig_page_w - 2 * ig_dm_pill_side, ig_dm_row_h - ig_dm_pill_gap)
                        fixed:
                            xpos ig_post_pad
                            yalign 0.5
                            xysize (ig_dm_avatar, ig_dm_avatar)
                            use ig_small_avatar(cid, ig_dm_avatar)
                        vbox:
                            xpos (ig_post_pad + ig_dm_avatar + 12)
                            yalign 0.5
                            spacing 2
                            text ig_handle_of(cid) size ig_dm_name_size color ig_text_color hover_color ig_hover_text_color font ig_font_bold
                            text contact_display(cid) size ig_dm_text_size color ig_text_color font ig_font
            if line_h:
                add Solid(ig_pending_line_color) xysize (ig_page_w, line_h)
        if others > 0:
            null height 10
            text (ig_follows_others_text % ig_count(others)) xpos ig_post_pad size ig_dm_text_size color ig_muted_color font ig_font
    use ig_bar("follows")

    use phone_nav((back or ig_go("instagab_profile", who=who)), ig_leave())


##############################################################################
# DIRECT MESSAGES
# A DM is the same chat as a WhatsHup chat (same timing, same clock, same lines),
# drawn in InstaGab's colours. The chat itself is chat_view (phone_screens.rpy).
##############################################################################

# The top of a DM: the InstaGab word with a back arrow, and under it a slim
# band with the person's ringed avatar, their user name, and ONLINE / OFFLINE /
# typing... (the status the chat sets, like a WhatsHup header).
screen ig_dm_top():
    $ head_words, head_dot = banner_status(current_status)
    $ typing_now = (str(current_status).lower() == "typing")
    $ ring_box = ig_dm_avatar_size + 2 * (ig_dm_avatar_ring + 1)
    use ig_band(ig_top, ig_strip_h):
        add ig_icon("back", ig_strip_icon - 4, ig_icon_color) xpos 18 yalign 0.5
        add Transform(ig_logo_text_image, fit="contain", xysize=(ig_dm_logo_w, ig_dm_logo_h), matrixcolor=TintMatrix(ig_dm_logo_color)) align (0.5, 0.5)
    use ig_band(ig_top + ig_strip_h, ig_dm_band_h):
        fixed:
            xpos ig_post_pad
            yalign 0.5
            xysize (ring_box, ring_box)
            use ig_ring_avatar(current_contact, ig_dm_avatar_size, ig_dm_avatar_ring, 1, ig_ring_color)
        vbox:
            xpos (ig_post_pad + ring_box + 12)
            yalign 0.5
            spacing 2
            text ig_handle_of(current_contact) size ig_dm_head_name_size color ig_text_color font ig_font_bold
            hbox:
                spacing 6
                text "\u25CF" size 12 color head_dot font "DejaVuSans.ttf" yalign 0.5
                text head_words size ig_dm_status_size color (ig_ring_color if typing_now else ig_muted_color) font (font_banner_typing if typing_now else ig_font) yalign 0.5


# THE LIVE DM. Plays exactly like the live WhatsHup chat (phone_overlay), and
# the navigation buttons are only pictures, so a chat can't be left half way.
screen instagab_dm():
    zorder 10
    use instagab_backdrop
    use ig_keys

    use ig_dm_top
    use chat_view("chat_vp", chat_yadj, phone_messages, ig_dm_live_height)
    use phone_nav


# AN OLD DM, to read only. The same top and bubbles as a live DM, but it always says
# OFFLINE and the chat can't be answered. "back" is where the back arrow goes.
screen ig_dm_history_top(who, back):
    $ head_words, head_dot = banner_status("offline")
    $ ring_box = ig_dm_avatar_size + 2 * (ig_dm_avatar_ring + 1)
    $ glow_d = ig_strip_icon + 2 * ig_hover_glow_pad
    use ig_band(ig_top, ig_strip_h):
        add Transform(ig_logo_text_image, fit="contain", xysize=(ig_dm_logo_w, ig_dm_logo_h), matrixcolor=TintMatrix(ig_dm_logo_color)) align (0.5, 0.5)
        # The back arrow works here (an old chat can be left): one step back, the same as the « button.
        button:
            xpos 4
            yalign 0.5
            xysize (48, ig_strip_h)
            padding (0, 0)
            background None
            action back
            fixed:
                align (0.5, 0.5)
                xysize (glow_d, glow_d)
                add ig_disc(glow_d, ig_hover_glow_color) at ig_glow_on_hover(ig_hover_glow_alpha)
                add ig_icon("back", ig_strip_icon - 4, ig_icon_color) align (0.5, 0.5)
    use ig_band(ig_top + ig_strip_h, ig_dm_band_h):
        fixed:
            xpos ig_post_pad
            yalign 0.5
            xysize (ring_box, ring_box)
            use ig_ring_avatar(who, ig_dm_avatar_size, ig_dm_avatar_ring, 1, ig_ring_color)
        vbox:
            xpos (ig_post_pad + ring_box + 12)
            yalign 0.5
            spacing 2
            text ig_handle_of(who) size ig_dm_head_name_size color ig_text_color font ig_font_bold
            hbox:
                spacing 6
                text "\u25CF" size 12 color head_dot font "DejaVuSans.ttf" yalign 0.5
                text head_words size ig_dm_status_size color ig_muted_color font ig_font yalign 0.5

screen instagab_dm_history(who, back=None):
    modal True
    zorder 10
    default hist_adj = ui.adjustment()
    use instagab_backdrop
    use ig_keys

    # Stops the mouse wheel from rolling the game back while this is open.
    key "mousedown_4" action NullAction()
    key "mousedown_5" action NullAction()

    use ig_dm_history_top(who, (back or ig_go("instagab_messages")))
    use chat_view("ig_dm_history_vp", hist_adj, chat_history.get(who + ":dm", []), ig_dm_live_height)
    # An empty chat (the Message button on someone this phone has never messaged):
    # a grey line, so it doesn't look broken. The words are in core_instagab.rpy.
    if not chat_history.get(who + ":dm"):
        fixed:
            xalign 1.0
            xoffset chat_xoffset
            ypos (ig_top + ig_strip_h + ig_dm_band_h + ig_dm_history_empty_gap)
            xysize (ig_page_w, 60)
            text (ig_dm_history_empty_text % ig_handle_of(who)):
                align (0.5, 0.5)
                xmaximum (ig_page_w - 2 * ig_post_pad)
                text_align 0.5
                size ig_dm_history_empty_size
                color ig_muted_color
                font ig_font
    use phone_nav((back or ig_go("instagab_messages")), ig_leave())


# THE DM BANNER on the lock screen or the home screen: cream, with a gold border.
# Tapping it opens the chat (not while a thought card shows).
screen ig_notice(tap=None):
    $ b = ig_banner
    $ who = b.get("who", "")
    fixed:
        xalign 1.0
        xoffset banner_x
        ypos banner_top
        xsize new_banner_width
        ysize ig_notice_h

        add Frame("new_banner_fill", 20, 20, 20, 20) xsize new_banner_width ysize ig_notice_h matrixcolor TintMatrix(ig_panel_color) alpha ig_notice_alpha
        add Frame("new_banner_edge", 20, 20, 20, 20) xsize new_banner_width ysize ig_notice_h matrixcolor TintMatrix(ig_notice_border_color) alpha ig_notice_border_alpha

        add Transform(ig_logo_icon_image, fit="contain", xysize=(18, 18)) pos (18, 11)
        text ig_notice_label size 13 color ig_muted_color font ig_font pos (42, 10)

        fixed:
            pos (16, 36)
            xysize (ig_notice_avatar, ig_notice_avatar)
            use ig_small_avatar(who, ig_notice_avatar)
        vbox:
            pos (16 + ig_notice_avatar + 12, 36)
            spacing 0
            text contact_display(who) size 18 color ig_text_color font ig_font_bold
            text chat_text(ig_clip(b.get("text", ""), ig_notice_chars - (8 if b.get("image") else 0))) size 15 color ig_muted_color font ig_font

        # A small picture on the right (like, comment...), and the kind's own icon above it.
        if b.get("image"):
            add Transform(b["image"], fit="cover", xysize=(ig_notice_thumb, ig_notice_thumb)) xalign 1.0 xoffset -16 ypos 30
        $ kind_icon = ig_notice_icons.get(b.get("kind"))
        if kind_icon:
            add ig_icon(kind_icon, 18, (ig_like_color if kind_icon == "heart_filled" else ig_icon_color)) xalign 1.0 xoffset -16 ypos 8

        # Only a DM and a friend request can be tapped. The pop-up banners are just shown.
        if b.get("kind", "dm") not in ig_passive_kinds:
            button:
                xysize (new_banner_width, ig_notice_h)
                padding (0, 0)
                background None
                action (NullAction() if phone_thinking else (tap if tap else [
                    SetVariable("show_ig_notification", False),
                    Hide("phone_lock"),
                    ig_dm_go(b.get("chat", ""))
                ]))


# The DM banner that pops up over InstaGab itself (a DM sent by a comment: ig_queue_dm).
# It goes away after notify_time, or when tapped (which opens the chat).
screen ig_dm_flash():
    zorder 40
    if show_ig_notification:
        use ig_notice
        timer ig_dm_banner_seconds action [SetVariable("show_ig_notification", False), Hide("ig_dm_flash")]
    else:
        timer 0.01 action Hide("ig_dm_flash")


# Where the story waits for Sam to answer a friend request (ig_notify). It draws nothing:
# the Accept and Decline buttons on the request card end the wait with "accept" or "decline".
screen ig_wait_answer():
    zorder -1
    null


# The friend request banner: the same banner, shown for notify_time. Tapping it
# ends the wait with "tap"; if the time runs out first the wait ends with "timeout".
screen ig_request_banner():
    use ig_notice(Return("tap"))
    timer notify_time action Return("timeout")


# Lands the queued replies (Tammy's "Check your DMs" and the rest) even if the comments
# sheet has been closed, so the scripted scene can never get stuck waiting for one.
screen ig_reply_clock():
    zorder 1
    if ig_reply_queue:
        timer 0.1 repeat True action Function(ig_reply_tick)
    # A DM that a like has set off arrives when its time comes.
    if ig_like_dm_queue:
        timer 0.25 repeat True action Function(ig_like_dm_tick)

init python:
    config.overlay_screens.append("ig_reply_clock")



# Checked once at the start: no two starting posts share a short name.
init 5 python:
    def _ig_check_post_names():
        seen = {}
        for cid, p in ig_people.items():
            for post in p.get("posts", []):
                if isinstance(post, dict) and post.get("name"):
                    n = post["name"]
                    if n in seen:
                        raise Exception("InstaGab: two posts are called \"" + n + "\" (on " + seen[n] + "'s page and " + cid + "'s). Each post needs its own name.")
                    seen[n] = cid
    _ig_check_post_names()

    # Checked once at the start: everyone in a follows= list has a page, and only the
    # player's page has an inbox.
    def _ig_check_pages():
        if not isinstance(ig_feed_from, dict):
            return
        for cid, ids in ig_feed_from.items():
            for f in ids:
                if f not in ig_people:
                    raise Exception("InstaGab: " + cid + "'s follows= list has '" + str(f) + "', who has no page. Make game/writer/cast/" + str(f) + "/ig_" + str(f) + ".rpy, or take the id out.")
    _ig_check_pages()
