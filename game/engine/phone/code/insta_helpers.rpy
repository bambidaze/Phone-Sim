##############################################################################
# insta_helpers.rpy - THE WRITER'S INSTAGAB LINES (engine)
#
# ENGINE FILE: don't edit. The writer's guide to these lines, with an example to
# copy, is writer/cast/ig_template.rpy. A scene to play is writer/story/test.rpy.
#
# How it works inside: each line a writer types (insta_...) sets up the InstaGab
# app (instagab.rpy). insta_todo lists what the player still has to do, and
# insta_unfinished() says what is left of it. The story waits for it by itself:
#   insta_before_story()   before something outside InstaGab (a message, a call, a clock
#                          change, a day card): then the player goes to the home screen
#   insta_story_waits()    before something inside InstaGab: the player stays where they are
##############################################################################

default insta_last_button = None     # the button insta_reply answers: the last insta_button written
default insta_captions = []          # the captions waiting for the next insta_my_post: [(label, words), ...]
default insta_hinting = False        # True while the lines below are choosing the hint (hints.rpy)
default insta_button_words = {}      # {(who, picture, label): the comment}: every button written (insta_picked)

# Made early, because chat_text (chat_helpers.rpy) asks it too.
init -10 python:
    # True while the game is starting up (the cast files), False in the story.
    def insta_starting():
        f = getattr(renpy, "is_init_phase", None)
        if f is not None:
            return f()
        return getattr(renpy.game.context(), "init_phase", False)

init python:

    # ----- checks shared by the lines below -----

    # The line as the writer typed it, for error messages.
    def insta_line(name, *parts):
        return name + "(" + ", ".join("\"" + str(p) + "\"" for p in parts) + ")"

    def insta_check_person(cid, where):
        if cid not in ig_people:
            raise Exception(where + ": \"" + str(cid) + "\" has no InstaGab page. Check the spelling of the id, or give them an insta_profile line. The ids with a page: " + ", ".join(sorted(ig_people)) + ".")

    def insta_check_label(label, where):
        if not renpy.has_label(label):
            raise Exception(where + ": there is no label called \"" + str(label) + "\".")

    def insta_check_story(where):
        if insta_starting():
            raise Exception(where + ": this line belongs in a story file, not in a person's page file.")

    # A starting post by its picture, while the game starts up.
    def insta_start_post(picture, where):
        for cid, page in ig_people.items():
            for post in page.get("posts", []):
                if isinstance(post, dict) and post.get("name") == picture:
                    return post
        raise Exception(where + ": there is no post with the picture \"" + str(picture) + "\" yet. Write its insta_post line above this one.")

    # A post by its picture, in the story: (person id, key, the post).
    def insta_find(picture, where):
        found = ig_find(picture, quiet=True)
        if found is None:
            raise Exception(where + ": there is no post with the picture \"" + str(picture) + "\". Posts so far: " + (", ".join(ig_post_names()) or "none") + ".")
        who, key = found
        return who, key, ig_post(who, key)

    # What the story adds to a post (a thought, a like's DM), one entry for each person.
    def insta_extra_add(post, field, who, value):
        everyone = dict(ig_extra(post, field) or {})
        everyone[who] = value
        extras = dict(store.insta_post_extra)
        extras[post["name"]] = dict(extras.get(post["name"], {}))
        extras[post["name"]][field] = everyone
        store.insta_post_extra = extras

    def insta_todo_add(kind, who, what):
        entry = {"kind": kind, "me": who, "what": what}
        if entry not in store.insta_todo:
            store.insta_todo = store.insta_todo + [entry]

    # A DM label from these lines goes back to where the player was when its chat ends.
    def insta_mark_dm(label):
        if label not in store.insta_return_dms:
            store.insta_return_dms = store.insta_return_dms + [label]

    # ----- A PERSON'S PAGE -----

    def insta_profile(who, bio="", followers=0, following=0, name=None, handle=None):
        ig_page(who, bio=bio, followers=followers, following=following, posts=[], name=name, handle=handle)

    def insta_followers(who, more):
        where = insta_line("insta_followers", who, more)
        insta_check_story(where)
        insta_check_person(who, where)
        ig_add_followers(who, more)

    def insta_online(who, on):
        where = insta_line("insta_online", who, on)
        insta_check_story(where)
        insta_check_person(who, where)
        ig_set_online(who, on)

    # ----- POSTS, LIKES, COMMENTS AND FOLLOWS -----

    # The words for a post's age: 0 "today", 1 "yesterday", 5 "5 days ago", 14 "2 weeks ago".
    def insta_age_text(days):
        if days < 2:
            return (store.insta_today_text, store.insta_yesterday_text)[days]
        for size, one, many in ((365, store.insta_year_text, store.insta_years_text),
                                (30, store.insta_month_text, store.insta_months_text),
                                (7, store.insta_week_text, store.insta_weeks_text)):
            if days >= size:
                n = days // size
                return one if n == 1 else many % n
        return store.insta_days_text % days

    # days= (page files only) is how many days before the story starts it was posted. It
    # sets the post's place in the feed and its words; time= is the writer's own words.
    def insta_post(who, picture, caption="", likes=0, time=None, days=None, **more):
        where = insta_line("insta_post", who, picture)
        insta_check_person(who, where)
        if days is not None:
            if not insta_starting():
                raise Exception(where + ": days= is only for the posts in a person's page file (ig_" + str(who) + ".rpy). A post the story adds is always the newest.")
            if not isinstance(days, int) or days < 0:
                raise Exception(where + ": days= must be a whole number, like days=5 (5 days before the story starts).")
        # (While the game starts up the pictures are not listed yet, so the check is in the story only.)
        if not insta_starting() and not renpy.has_image(picture):
            raise Exception(where + ": there is no picture called \"" + str(picture) + "\". Use a short name from writer_pictures_and_videos.rpy.")
        post = {"name": picture, "image": picture, "caption": caption, "likes": likes}
        post.update(more)
        if insta_starting():
            post["time"] = time or (insta_age_text(days) if days is not None else "")
            post["days"] = days
            # Newest first. With the same age, the last one written is the newest.
            posts = ig_people[who]["posts"]
            at = 0
            while at < len(posts) and ig_post_days(posts[at]) < ig_post_days(post):
                at += 1
            posts.insert(at, post)
        else:
            post["time"] = time or store.insta_just_now
            ig_add_post(who, post)

    def insta_like(who, picture):
        where = insta_line("insta_like", who, picture)
        if insta_starting():
            post = insta_start_post(picture, where)
            post["liked_by"] = list(post.get("liked_by", [])) + [who]
        else:
            insta_check_person(who, where)
            insta_find(picture, where)
            ig_like(who, picture)

    def insta_comment(who, picture, text):
        where = insta_line("insta_comment", who, picture)
        if insta_starting():
            post = insta_start_post(picture, where)
            post["comment_list"] = list(post.get("comment_list", [])) + [(who, text)]
        else:
            insta_check_person(who, where)
            poster, key, post = insta_find(picture, where)
            lkey = poster + ":" + key
            store.ig_added_comments[lkey] = store.ig_added_comments.get(lkey, []) + [(who, text)]
            ig_comment_notice(poster, who, post, lkey)
            renpy.restart_interaction()

    # "tagged you in a post", for whoever holds the phone.
    def insta_tag(who, picture):
        where = insta_line("insta_tag", who, picture)
        insta_check_story(where)
        insta_check_person(who, where)
        poster, key, post = insta_find(picture, where)
        entry = {"kind": "mention", "who": who, "chat": "", "text": store.insta_tag_text, "image": picture, "post": poster + ":" + key}
        ig_notice_to(store.phone_owner_now, entry, banner=True)

    def insta_follow(who, whom):
        where = insta_line("insta_follow", who, whom)
        insta_check_person(who, where)
        if insta_starting():
            # (The other person's file may load later. instagab.rpy checks them all at the end.)
            follows = ig_feed_from.get(who, [])
            if whom not in follows:
                ig_feed_from[who] = list(follows) + [whom]
            return
        insta_check_person(whom, where)
        ig_follow(whom, by=who)
        if whom == store.player_id and who != store.player_id:
            entry = {"kind": "accepted", "who": who, "chat": "", "text": store.insta_followed_text, "image": ""}
            ig_notice_to(store.player_id, entry, banner=True)

    def insta_unfollow(who, whom):
        where = insta_line("insta_unfollow", who, whom)
        insta_check_story(where)
        insta_check_person(who, where)
        insta_check_person(whom, where)
        ig_unfollow(whom, by=who)

    # The player accepts or declines. (insta_follows says which, afterwards.)
    def insta_follow_request(who):
        where = insta_line("insta_follow_request", who)
        insta_check_person(who, where)
        insta_before_story()
        if ig_notify("follow_request", who, force=True) == "accept":
            ig_follow(who)

    # ----- WHAT THE PLAYER CAN DO -----

    # One comment button. The insta_reply lines under it are its answers.
    def insta_button(who, picture, label, text, after=None, optional=False, change=None):
        where = insta_line("insta_button", who, picture, label)
        insta_check_story(where)
        insta_check_person(who, where)
        poster, key, post = insta_find(picture, where)
        if change:
            counters_check_changes(change, where)
        made = comment_option(text, label=label, change=change)
        made["optional"] = bool(optional)
        ok = ig_offer_key(poster + ":" + key, me=who)
        # The buttons this person has on the post now (or gets once the replies are in).
        if ok in store.ig_reply_then:
            menu = store.ig_reply_then[ok]
        else:
            if ok not in store.ig_comment_offer:
                store.ig_comment_offer[ok] = ig_menu_of(post, who)
            menu = store.ig_comment_offer[ok]
        if after is not None:
            parent = insta_find_button(menu, after)
            if parent is None:
                raise Exception(where + ": after=\"" + str(after) + "\": there is no button called \"" + str(after) + "\" on this picture. Write that button's line above this one.")
            menu = parent["then"]
        menu.append(made)
        store.insta_last_button = made
        store.insta_button_words[(who, picture, label)] = text
        if not optional:
            insta_todo_add("comment", who, picture)
        renpy.restart_interaction()

    # A button by its label, follow-ups included. The one written last wins.
    def insta_find_button(menu, label):
        found = None
        for o in menu:
            if o["label"] == label:
                found = o
            found = insta_find_button(o["then"], label) or found
        return found

    # The button these lines answer: the insta_button written just above.
    def insta_answered_button(where):
        if store.insta_last_button is None:
            raise Exception(where + ": write this line straight under the insta_button line it answers.")
        return store.insta_last_button

    def insta_reply(who, text):
        where = insta_line("insta_reply", who, text)
        insta_check_person(who, where)
        insta_answered_button(where)["replies"].append((who, text))

    # The answer is a private message, once the replies are in.
    def insta_reply_dm(who, label, text=None):
        where = insta_line("insta_reply_dm", who, label)
        insta_check_person(who, where)
        insta_check_label(label, where)
        button = insta_answered_button(where)
        button["dm"] = (who, label, text or store.insta_dm_text)
        button["dm_now"] = True
        insta_mark_dm(label)

    # Tapping "Add a comment..." shows a thought instead of buttons.
    def insta_thought(who, picture, text):
        where = insta_line("insta_thought", who, picture)
        insta_check_story(where)
        insta_check_person(who, where)
        poster, key, post = insta_find(picture, where)
        insta_extra_add(post, "comment_thought", who, text)
        insta_todo_add("thought", who, picture)

    # When that person likes the picture, its poster sends them a private message.
    def insta_when_liked(who, picture, label, text=None, change=None):
        where = insta_line("insta_when_liked", who, picture, label)
        insta_check_story(where)
        insta_check_person(who, where)
        insta_check_label(label, where)
        poster, key, post = insta_find(picture, where)
        reaction = like_reaction(change=change, dm=(poster, label, text or store.insta_dm_text))
        reaction["dm_now"] = True
        insta_mark_dm(label)
        insta_extra_add(post, "on_like", who, reaction)

    # One caption the player can choose for the next insta_my_post.
    def insta_caption(label, text):
        insta_check_story(insta_line("insta_caption", label))
        store.insta_captions = store.insta_captions + [(label, text)]

    # The player posts a picture: their page opens, they pick a caption, it goes up.
    def insta_my_post(who, picture):
        where = insta_line("insta_my_post", who, picture)
        insta_check_story(where)
        insta_check_person(who, where)
        if who != ig_me():
            raise Exception(where + ": the phone in hand is " + ig_me() + "'s. For anyone else use insta_post.")
        captions = store.insta_captions
        if not captions:
            raise Exception(where + ": write at least one insta_caption line above this one.")
        insta_open(who)
        n = 0
        if len(captions) > 1:
            n = phone_choice([(label, i) for i, (label, text) in enumerate(captions)])
        phone_wait(store.insta_upload_seconds)
        insta_post(who, picture, captions[n][1], picked=captions[n][0])
        store.insta_captions = []

    # ----- PRIVATE MESSAGES (DMs) -----

    def insta_dm(who, label, text=None):
        where = insta_line("insta_dm", who, label)
        insta_check_person(who, where)
        insta_check_label(label, where)
        insta_story_waits()
        insta_phone_out()
        insta_mark_dm(label)
        ig_queue_dm(who, label, text or store.insta_dm_text)

    def insta_chat(who, lines):
        store.current_contact = who
        store.current_status = "online"
        play_chat(lines, app="instagab")
        renpy.hide_screen("instagab_dm")
        renpy.show_screen("instagab_messages")
        # Back to where the player was (the line that was waiting carries on).
        if store.insta_called_dm:
            store.insta_called_dm = False
            renpy.return_statement()

    # ----- MOVING AROUND -----

    def insta_open(page):
        insta_story_waits(tap=True)
        ig_close_all()
        renpy.hide_screen("phone_homescreen")
        if page == "feed":
            renpy.show_screen("instagab_feed")
        elif page == "messages":
            renpy.show_screen("instagab_messages")
        elif page in ig_people:
            renpy.show_screen("instagab_profile", who=(None if page == ig_me() else page), back=ig_go("instagab_feed"))
        elif ig_find(page, quiet=True) is not None:
            ig_open_comments(page)
        else:
            raise Exception(insta_line("insta_open", page) + ": use \"feed\", \"messages\", a person's id or a picture that has been posted.")
        renpy.restart_interaction()

    def insta_close():
        insta_story_waits(tap=True)
        ig_leave_now()

    # The player looks around as long as they like. Nothing from before is waited for after it.
    def insta_browse(button="Done", hint=None):
        browse_phone(button, hint=hint)
        me = ig_me()
        store.insta_todo = [t for t in store.insta_todo if t["me"] != me]

    # A pause that also works over InstaGab.
    def wait(seconds):
        phone_wait(seconds)

    # ----- WHAT HAPPENED (for an if line) -----

    def insta_liked(who, picture):
        where = insta_line("insta_liked", who, picture)
        insta_check_person(who, where)
        insta_find(picture, where)
        return liked(who, picture)

    def insta_commented(who, picture):
        where = insta_line("insta_commented", who, picture)
        insta_check_person(who, where)
        poster, key, post = insta_find(picture, where)
        return any(c[0] == who for c in store.ig_added_comments.get(poster + ":" + key, []))

    # Did they pick that button (or that caption, on a picture they posted)?
    def insta_picked(who, picture, label):
        where = insta_line("insta_picked", who, picture, label)
        insta_check_person(who, where)
        poster, key, post = insta_find(picture, where)
        if poster == who and post.get("picked") == label:
            return True
        words = store.insta_button_words.get((who, picture, label))
        return words is not None and (who, words) in store.ig_added_comments.get(poster + ":" + key, [])

    def insta_follows(who, whom):
        where = insta_line("insta_follows", who, whom)
        insta_check_person(who, where)
        insta_check_person(whom, where)
        return ig_follows(whom, by=who)

    # ----- WAITING -----

    # Is this thing the story offered finished?
    def insta_done(t):
        me = t["me"]
        if t["kind"] == "follow":
            return ig_follows(t["what"], by=me)
        if t["kind"] == "like":
            return liked(me, t["what"])
        if t["kind"] == "thought":
            return ig_saw_comment_thought(t["what"], by=me)
        # A comment: made, its replies in, and no button left that the story waits for.
        who, key = ig_find(t["what"])
        lkey = who + ":" + key
        if not any(c[0] == me for c in store.ig_added_comments.get(lkey, [])):
            return False
        ok = ig_offer_key(lkey, me=me)
        if ok in store.ig_reply_then or any(q[0] == lkey for q in store.ig_reply_queue):
            return False
        left = store.ig_comment_offer.get(ok, [])
        return not [o for o in left if not o.get("optional")]

    # What the hint box says about one thing that is left: only the player's NEXT action.
    def insta_hint_text(t):
        if not insta_app_open():
            return "Open InstaGab."
        if t["kind"] == "follow":
            return "Follow <" + t["what"] + "_nm>."
        who, key = ig_find(t["what"])
        lkey = who + ":" + key
        # The post's own page is open.
        if store.ig_comments_view == (who, key):
            if t["kind"] == "like":
                return "Tap the heart."
            if ig_offer_key(lkey) in store.ig_reply_then or any(q[0] == lkey for q in store.ig_reply_queue):
                return "Wait for the replies..."
            if store.ig_pills_open and t["kind"] == "comment":
                return "Choose a comment."
            return "Tap \"" + store.ig_add_comment_word + "\""
        # The player's own picture is on their own page.
        if who == ig_me():
            page = renpy.get_screen("instagab_profile")
            if page and page.scope.get("who") in (None, who):
                return "Open your picture."
            return "Tap your avatar at the top of the feed."
        caption = re.sub(r":\w+:|<\w*>", "", ig_post(who, key).get("caption", "")).strip()
        if len(caption) > 28:
            caption = caption[:27].rstrip() + "..."
        return ("Like" if t["kind"] == "like" else "Open") + " <" + who + "_nm>'s picture" + (" \"" + caption + "\"" if caption else "") + "."

    # The hint for what the player still has to do on InstaGab, or "" when they are done.
    def insta_unfinished():
        me = ig_me()
        for t in store.insta_todo:
            if t["me"] == me and not insta_done(t):
                return insta_hint_text(t)       # one at a time, in the order they were written
        # A private message on its way, or not read yet. (The hint box names an unread one itself.)
        if store.ig_like_dm_queue or store.ig_comment_dms or any(l in store.insta_return_dms for l in store.waiting_dms.values()):
            return store.insta_dm_coming_text
        return ""

    # Shows a hint until ready() gives "" (it gives the words to show).
    def insta_hint_until(ready):
        old_hint, old_step = store.hint_free_roam, store.hint_step_at
        shown = None
        store.insta_hinting = True
        try:
            while True:
                text = ready()
                if not text:
                    break
                if text != shown:
                    set_free_roam_hint(text)
                    shown = text
                phone_wait(0.3)
        finally:
            store.insta_hinting = False
            store.hint_free_roam, store.hint_step_at = old_hint, old_step

    # The phone has to be on screen for the player to do anything on it.
    def insta_phone_out():
        if not any(renpy.get_screen(n) for n in list(phone_app_screens) + list(ig_screen_names)):
            renpy.show_screen("phone_homescreen")

    def insta_app_open():
        return any(renpy.get_screen(n) for n in ig_screen_names)

    # Waits until the player has done everything the story offered. like= and follow= add
    # a picture to like or a person to follow. hint= is the writer's own words.
    def insta_wait(like=None, follow=None, hint=None):
        me = ig_me()
        store.insta_last_button = None
        if like is not None:
            insta_find(like, insta_line("insta_wait", like))
            insta_todo_add("like", me, like)
        if follow is not None:
            insta_check_person(follow, insta_line("insta_wait", follow))
            insta_todo_add("follow", me, follow)
        if insta_unfinished():
            insta_phone_out()
            insta_hint_until(lambda: insta_unfinished() and (hint or insta_unfinished()))
        store.insta_todo = [t for t in store.insta_todo if t["me"] != me]

    # Before something INSIDE InstaGab: waits, and the player stays where they are.
    # tap=True: the page is about to change, so a tap first lets them read the last reply.
    def insta_story_waits(tap=False):
        had_something = bool(insta_unfinished())
        insta_wait()
        if tap and had_something and insta_app_open():
            store.ig_tap_wait = True
            try:
                renpy.call_screen("ig_tap_continue")
            finally:
                store.ig_tap_wait = False

    # Before something OUTSIDE InstaGab: waits, then the player goes to the home screen.
    def insta_before_story():
        insta_wait()
        insta_hint_until(lambda: store.insta_leave_text if insta_app_open() else "")


# Checked once at the start: everyone who likes or comments in the page files has a page.
init 5 python:
    def insta_check_start():
        for cid, page in ig_people.items():
            for post in page.get("posts", []):
                if isinstance(post, dict):
                    for who in post.get("liked_by", []):
                        insta_check_person(who, "A like on \"" + str(post.get("name")) + "\"")
                    for who, text in post.get("comment_list", []):
                        insta_check_person(who, "A comment on \"" + str(post.get("name")) + "\"")
    insta_check_start()
