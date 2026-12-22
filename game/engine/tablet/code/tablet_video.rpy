##############################################################################
# tablet_video.rpy - THE TABLET'S VIDEO PLAYER AND THE SWAP WITH THE PHONE (engine)
#
# ENGINE FILE: don't edit. An engine update replaces the whole engine folder.
# Settings: writer/settings/ (yours) and engine/tablet/settings/ (standard values).
#
# A writer never needs to open this file.
#
# What it does in the game:
#   - $ tablet_swap_in() slides the phone to the right until only its left edge shows
#     and slides the tablet in from the left edge to about the middle. The tablet's
#     wallpaper is black from then on. $ tablet_swap_out() does it all backwards.
#   - $ phone_slide_out() takes the phone off the screen to the right, for a face-to-face
#     scene. If the tablet is in, it leaves to the left in the same slide.
#   - $ phone_slide_in() brings the phone back in from the right.
#   - call tablet_video_play(video, length, lines, who) plays a video on the tablet's
#     screen with the same control bar as the sideways phone (play and pause, stop, a time
#     slider, the volume) plus a full screen button. The lines (use [] for a clean video)
#     come up one after another over the playing video, as thoughts that go away by
#     themselves. The video never stops for them. It returns the lines that did not get
#     their turn (the video was stopped early or was too short), so the story can show
#     them afterwards. A video file that cannot be found stops with a plain message.
#   - screen tablet_card shows one line of the story, or a thought, on the tablet's screen,
#     with one click to go on
#   - screen tablet_review shows a list of lines, all on one panel, with one click to go on
#   - tablet_rect() is where the tablet's screen is on the game screen, for anything a
#     writer wants to draw on it (the full screen mode makes it the whole game screen)
#
# It uses the phone's video clock and control bar (video_state, video_poll and
# video_controls in image_viewer.rpy) and the same "movie" channel.
#
# Where its settings are:
#   the slide, the black wallpaper, the full screen button, how long a thought stays,
#   the words and sizes on the cards, which phone screens the swap closes
#                                      core_tablet_video.rpy
#   the control bar                    core_gallery_and_video.rpy
#
# HOW THE SLIDE WORKS. The phone's and the tablet's screens cannot be moved from outside,
# so for the slide the real phone screen is hidden and an exact copy of it is drawn inside
# a wrapper screen that can be moved (the same for the tablet). They are swapped back at
# the end.
# HOW THE VIDEO RUNS. A loop that waits with renpy.pause does not work while a video
# plays, so a timer (in screen tablet_video_player) does one small step at a time.
##############################################################################

# The wallpaper the tablet shows while it is swapped in (the black one). None = the normal
# wallpaper from core_tablet.rpy. It is a default, not a define, because it changes in play
# and is saved with the game. tablet_screen_content() in tablet.rpy reads it.
default tablet_wallpaper_override = None

transform tablet_slide(a, b, t):
    xoffset a
    ease t xoffset b

# True after $ phone_slide_out(), so the tablet's swap knows the phone has to come in from
# off the screen. Saved with the game.
default phone_slid_out = False

# How far $ phone_slide_out() moves the phone, in pixels: right off the screen.
define phone_slide_distance = 480

# The phone, as a copy that can slide. lock=True shows its lock screen, not its home screen.
screen tablet_swap_phone(a, b, t, lock=False):
    zorder 30
    fixed:
        at tablet_slide(a, b, t)
        if lock:
            use phone_lock
        else:
            use phone_homescreen

# Screens that must travel WITH the tablet (a note, a pop-up, a picture on its screen). Each
# name is a screen drawn inside the sliding copy, so it arrives and leaves with the tablet.
# It is drawn at the tablet's NORMAL place (tablet_x, not shifted): the slide does the
# moving. A game adds its screen's name here:  $ tablet_group_screens.append("my_screen")
define tablet_group_screens = []

# The tablet, as a copy that can slide.
screen tablet_swap_tablet(a, b, t):
    zorder 90
    fixed:
        at tablet_slide(a, b, t)
        use tablet_display
        for name in tablet_group_screens:
            use expression name


init python:
    import time

    # Where the tablet's screen is on the game screen once it has slid in:
    # (left, top, width, height), with the inset taken off every side.
    def tablet_rect():
        if tablet_video_info.get("full"):
            return (0, 0, config.screen_width, config.screen_height)
        z = tablet_width / float(tablet_picture_w)
        pad = tablet_inset
        return (int(tablet_x + tablet_shift + tablet_screen_x * z) + pad,
                int(tablet_y + tablet_screen_y * z) + pad,
                int(tablet_screen_w * z) - 2 * pad,
                int(tablet_screen_h * z) - 2 * pad)

    # Is any phone screen showing (the home screen, the lock screen, an app, InstaGab)?
    def phone_on_screen():
        return any(renpy.get_screen(n) for n in list(phone_app_screens) + list(ig_screen_names) + list(tablet_swap_closes))

    # Closes every phone screen that is open (the lock screen, the Messages list, a chat,
    # InstaGab...), so none of them stays in place while the phone's copy slides.
    def phone_slide_close():
        ig_close_all()
        for name in list(phone_app_screens) + list(tablet_swap_closes) + ["phone_thought", "ig_dm_flash"]:
            renpy.hide_screen(name)

    # THE PHONE ON ITS OWN. Off to the right, so a face-to-face scene has the whole
    # screen. If the tablet is in, both leave together in one slide.
    def phone_slide_out():
        insta_before_story()                # anything left to do on InstaGab comes first
        tablet_in = bool(renpy.get_screen("tablet_swap_tablet"))
        if not tablet_in and not phone_on_screen():
            return                          # there is no phone to take away
        lock = bool(renpy.get_screen("phone_lock"))
        phone_slide_close()
        renpy.hide_screen("tablet_swap_phone")
        renpy.show_screen("tablet_swap_phone", tablet_phone_shift if tablet_in else 0, phone_slide_distance, tablet_slide_seconds, lock)
        if tablet_in:
            renpy.hide_screen("tablet_card")
            renpy.hide_screen("tablet_thought")
            renpy.hide_screen("tablet_swap_tablet")
            renpy.show_screen("tablet_swap_tablet", tablet_shift, -(tablet_x + tablet_width), tablet_slide_seconds)
        phone_slide_wait()
        renpy.hide_screen("tablet_swap_phone")
        if tablet_in:
            renpy.hide_screen("tablet_swap_tablet")
            tablet_wallpaper_back()
        store.phone_slid_out = True
        renpy.restart_interaction()

    # Back in from the right, on its home screen. If the tablet is in, this is the same as
    # tablet_swap_out().
    def phone_slide_in():
        if renpy.get_screen("tablet_swap_tablet"):
            tablet_swap_out()
            return
        if phone_on_screen():
            return                          # it is already here
        renpy.show_screen("tablet_swap_phone", phone_slide_distance, 0, tablet_slide_seconds)
        phone_slide_wait()
        renpy.hide_screen("tablet_swap_phone")
        renpy.show_screen("phone_homescreen")
        store.phone_slid_out = False
        renpy.restart_interaction()

    # Waits for a slide to end. The phone's buttons do nothing while it moves.
    def phone_slide_wait():
        was_busy = store.slider_busy
        store.slider_busy = True
        try:
            renpy.restart_interaction()
            renpy.pause(tablet_slide_seconds + 0.1, hard=True)
        finally:
            store.slider_busy = was_busy

    # THE SWAP: the phone slides right, the tablet slides in. After phone_slide_out() the
    # phone is off the screen, so its edge comes in from there.
    def tablet_swap_in():
        tablet_wallpaper_black()
        phone_from = phone_slide_distance if store.phone_slid_out and not phone_on_screen() else 0
        store.phone_slid_out = False
        phone_slide_close()
        renpy.show_screen("phone_homescreen")
        renpy.hide_screen("phone_homescreen")
        renpy.show_screen("tablet_swap_phone", phone_from, tablet_phone_shift, tablet_slide_seconds)
        renpy.show_screen("tablet_swap_tablet", -(tablet_x + tablet_width), tablet_shift, tablet_slide_seconds)
        renpy.restart_interaction()
        renpy.pause(tablet_slide_seconds + 0.2, hard=True)

    # The swap backwards: the tablet slides out to the left, the phone slides back.
    def tablet_swap_out():
        renpy.hide_screen("tablet_swap_phone")
        renpy.hide_screen("tablet_swap_tablet")
        renpy.show_screen("tablet_swap_phone", tablet_phone_shift, 0, tablet_slide_seconds)
        renpy.show_screen("tablet_swap_tablet", tablet_shift, -(tablet_x + tablet_width), tablet_slide_seconds)
        renpy.restart_interaction()
        renpy.pause(tablet_slide_seconds + 0.2, hard=True)
        renpy.hide_screen("tablet_swap_tablet")
        renpy.hide_screen("tablet_swap_phone")
        tablet_wallpaper_back()
        renpy.show_screen("phone_homescreen")
        renpy.restart_interaction()
        renpy.pause(0.5, hard=True)

    # ----- the tablet's video, run by a timer (tablet_video_player) -----
    # It uses the engine's own video clock and controls (video_state, video_poll,
    # video_controls in image_viewer.rpy), so the tablet has the same play and pause,
    # stop, slider and volume as the sideways phone. This file adds the steps of the scene:
    #   load      the video is started and held at the start
    #   play      the video runs; thoughts come up over it and go away by themselves
    #   end       the video is over (or he stopped it)
    #   done      everything is tidied up and the call screen returns
    # (A loop that waits with renpy.pause does not work while video is playing, so every
    # step is a small one done by the timer.)
    tablet_video_info = {}

    def tablet_wallpaper_black():
        if tablet_video_wallpaper:
            store.tablet_wallpaper_override = tablet_video_wallpaper

    def tablet_wallpaper_back():
        if tablet_wallpaper_override is not None:
            store.tablet_wallpaper_override = None
            renpy.restart_interaction()

    def tablet_video_start(path, length, lines, who, text_fn=None, thought_fn=None):
        if not path or not renpy.loadable(path):
            raise Exception("tablet_video_play(): there is no video file called '" + str(path) + "'. Check the file name and folder (a video's short name and file are set in writer_pictures_and_videos.rpy), and that the file is in the game folder.")
        real = None
        try:
            real = video_file_length(path)
        except Exception:
            real = None
        st = video_state
        st.reset()
        st.adj = ui.adjustment(range=1.0, value=0.0, changed=video_seek_changed)
        st.active = True
        st.file = path
        st.fallback = length
        st.length = real or length or 24.0
        st.volume = video_volume_start
        video_apply_volume()
        # The tablet's wallpaper is black from when it slides in until it has slid out again.
        tablet_wallpaper_black()
        tablet_video_info.clear()
        # The lines come up in turn over the playing video, as timed thoughts.
        tablet_video_info.update({"state": "load", "caps": list(lines), "who": who, "text_fn": text_fn, "thought_fn": thought_fn,
                          "shown": 0, "card": False, "card_until": 0.0, "ticks": 0, "gone": 0,
                          "started": False, "full": False})

    def tablet_video_set(name):
        renpy.write_log("tablet video: state %s (pos %.2f)", name, video_state.pos)
        tablet_video_info["state"] = name

    def tablet_video_toggle():
        if tablet_video_info.get("state") == "play":
            video_toggle_pause()

    # The Stop button on the controls.
    def tablet_video_stop():
        if tablet_video_info.get("state") == "play":
            tablet_video_set("end")

    # The full screen button: the video fills the whole game screen, or goes back to the tablet.
    def tablet_video_full_toggle():
        tablet_video_info["full"] = not tablet_video_info.get("full")
        renpy.restart_interaction()

    def tablet_video_full_off():
        if tablet_video_info.get("full"):
            tablet_video_info["full"] = False
            renpy.restart_interaction()

    # A thought over the video: it stays a few seconds of the video's own time (so it waits
    # while the video is paused) and goes away by itself. The video keeps playing.
    def tablet_video_card_show(line):
        text_fn = tablet_video_info.get("text_fn")
        thought_fn = tablet_video_info.get("thought_fn")
        txt = text_fn(line) if text_fn else line
        tablet_video_info["card"] = True
        tablet_video_info["card_until"] = video_state.pos + max(tablet_thought_min_seconds, len(txt) * tablet_thought_per_char)
        is_thought = thought_fn(line) if thought_fn else False
        renpy.show_screen("tablet_thought", txt, tablet_video_info["who"], is_thought)

    def tablet_video_card_hide():
        renpy.hide_screen("tablet_card")
        renpy.hide_screen("tablet_thought")

    # What was not shown (he stopped the video early). Shown after, with the rest.
    def tablet_video_leftover():
        return tablet_video_info["caps"][tablet_video_info["shown"]:]

    def tablet_video_tick():
        tv = tablet_video_info
        if not tv:
            return True
        st = video_state
        if tv["state"] != "load":
            video_poll()
        state = tv["state"]

        # A safety limit, so a video that never ends cannot hold the game for ever. Only
        # time spent playing counts (a pause does not), and it is the video's length plus 30 seconds.
        if not st.paused:
            tv["ticks"] += 1
        if tv["ticks"] > ((st.length or 24.0) + 30.0) * 10:
            tablet_video_set("end")
            state = "end"

        if state == "load":
            renpy.music.set_pause(True, channel="music")
            video_start_playback()
            tv["started"] = True
            tablet_video_set("play")

        elif state == "play":
            n = len(tv["caps"])
            length = st.length or 24.0
            playing = renpy.music.get_playing(channel="movie")
            if st.pos >= length + 0.3:
                tablet_video_set("end")
            elif (not st.paused) and playing is None and (st.seen_playing or tv["ticks"] > 30):
                # The video has finished (the phone's clock stops counting a moment before
                # the counted end) or never started: close it after a short moment.
                tv["gone"] += 1
                if tv["gone"] >= 3:
                    tablet_video_set("end")
            elif tv["card"] and st.pos >= tv["card_until"]:
                # A thought goes away by itself; the video does not stop.
                tablet_video_card_hide()
                tv["card"] = False
            elif (not tv["card"]) and (not st.paused) and tv["shown"] < n and st.pos >= 0.8 + tv["shown"] * max(length - 5.0, 4.0) / n:
                tablet_video_card_show(tv["caps"][tv["shown"]])
                tv["shown"] += 1
            else:
                tv["gone"] = 0

        elif state == "end":
            tablet_video_card_hide()
            tablet_video_info["full"] = False
            video_cleanup()
            renpy.music.set_pause(False, channel="music")
            tablet_video_set("done")
            return True

        elif state == "done":
            return True

        return None


# Plays a video on the tablet. Use it like this:
#     call tablet_video_play("videos/clip.webm", 24.0, ["line one", "{i}a thought{/i}"], "Sam")
#     $ left = _return
# text_fn and thought_fn are optional: they turn a line into the words to show and say whether
# it is a thought (the lines are used as they are, and none is a thought, if they are left out).
label tablet_video_play(path, length, lines, who, text_fn=None, thought_fn=None):
    $ tablet_video_start(path, length, lines, who, text_fn, thought_fn)
    call screen tablet_video_player
    $ tablet_video_left = tablet_video_leftover()
    return tablet_video_left


# A CARD on the tablet: a line of the story, or a thought of his, with one click to go on.
# Use it with call screen:  call screen tablet_card("words", "Sam", False, False)
# (The last value is not used any more and is only kept so older calls still work.)
screen tablet_card(txt, who, thought, live=False):
    zorder 300
    modal True
    key "K_SPACE" action Return(True)
    key "K_RETURN" action Return(True)
    key "K_KP_ENTER" action Return(True)
    key "rollback" action NullAction()

    button:
        xfill True
        yfill True
        background None
        action Return(True)

    use tablet_card_body(txt, who, thought, "click")


# A THOUGHT over the playing video: the same look, but it takes no clicks and goes away by
# itself (the player hides it after a few seconds of the video's own time).
screen tablet_thought(txt, who, thought):
    zorder 300
    use tablet_card_body(txt, who, thought, "timed")


# What both of them draw. mode is "click" (a card on its own) or "timed" (over the video).
screen tablet_card_body(txt, who, thought, mode):
    $ tx, ty, tw, th = tablet_rect()

    $ card_bg = Fixed(
        Transform(Frame("new_banner_fill", 20, 20, 20, 20), matrixcolor=TintMatrix(thought_bar_color), alpha=thought_card_alpha),
        Transform(Frame("new_banner_edge", 20, 20, 20, 20), matrixcolor=TintMatrix(thought_edge_color), alpha=thought_edge_alpha))
    if thought_accent_show:
        $ card_bg = Fixed(card_bg, Transform(Frame("new_banner_accent", 20, 20, 20, 20), matrixcolor=TintMatrix(thought_accent_color)))

    if mode == "click":
        add Solid("#00000088"):
            pos (tx, ty)
            xysize (tw, th)

    frame:
        xpos tx + 70
        ypos ty + th - (video_controls_height + 30 if mode == "timed" else 70)
        yanchor 1.0
        xsize tw - 140
        background card_bg
        padding (36, 24, 36, 24)
        vbox:
            xfill True
            spacing 10
            if thought:
                text (chat_clean(thinking_named_text) % who) size tablet_card_label_size color thought_label_color font font_system
            text txt:
                size tablet_card_text_size
                color thought_text_color
                font (font_thought if thought else font_system)
            if mode != "timed":
                text tablet_continue_text size tablet_continue_size color tablet_continue_color font font_system xalign 1.0


# A REVIEW on the tablet: a list of lines, all on one panel, read and then one click to go on.
# items is a list of (words, is_thought). A thought is drawn in the thought font. If there are
# more lines than fit, the mouse wheel scrolls the panel. Use it with call screen:
#     call screen tablet_review([("A line.", False), ("A thought.", True)])
screen tablet_review(items):
    zorder 300
    modal True
    key "K_SPACE" action Return(True)
    key "K_RETURN" action Return(True)
    key "K_KP_ENTER" action Return(True)
    key "rollback" action NullAction()
    $ tx, ty, tw, th = tablet_rect()

    $ card_bg = Fixed(
        Transform(Frame("new_banner_fill", 20, 20, 20, 20), matrixcolor=TintMatrix(thought_bar_color), alpha=thought_card_alpha),
        Transform(Frame("new_banner_edge", 20, 20, 20, 20), matrixcolor=TintMatrix(thought_edge_color), alpha=thought_edge_alpha))
    if thought_accent_show:
        $ card_bg = Fixed(card_bg, Transform(Frame("new_banner_accent", 20, 20, 20, 20), matrixcolor=TintMatrix(thought_accent_color)))

    button:
        xfill True
        yfill True
        background None
        action Return(True)

    frame:
        xpos tx + tw // 2
        ypos ty + th // 2
        anchor (0.5, 0.5)
        xsize tw - 100
        ymaximum th - 60
        background card_bg
        padding (44, 34, 44, 28)
        vbox:
            xfill True
            spacing 22
            viewport:
                xfill True
                ymaximum th - 170
                mousewheel True
                scrollbars None
                vbox:
                    xfill True
                    spacing tablet_review_spacing
                    for words, is_thought in items:
                        text words:
                            size tablet_review_text_size
                            color thought_text_color
                            font (font_thought if is_thought else font_system)
            text tablet_continue_text size tablet_continue_size color tablet_continue_color font font_system xalign 1.0


# THE VIDEO on the tablet, with the engine's own control bar (play and pause, stop, the
# time slider, the time, the volume), and the timer that runs the sequence. Shown with
# call screen: it ends when the video is over. The bar hides when the mouse is still,
# and stays while the video is paused, as on the sideways phone.
screen tablet_video_player():
    zorder 100
    modal True
    timer 0.1 repeat True action Function(tablet_video_tick)
    key "K_SPACE" action Function(tablet_video_toggle)
    key "game_menu" action Function(tablet_video_full_off)
    # No rolling back in the middle of a video (the mouse wheel, Page Up).
    key "rollback" action NullAction()
    $ full = tablet_video_info.get("full")
    $ tx, ty, tw, th = tablet_rect()

    if full:
        add Solid("#000000")

    add Solid("#000000"):
        pos (tx, ty)
        xysize (tw, th)

    fixed:
        pos (tx, ty)
        xysize (tw, th)
        # Shown only once the video has been started, as the engine's own player does.
        if tablet_video_info.get("started"):
            add Movie(channel="movie"):
                xysize (tw, th)
                fit "contain"
                align (0.5, 0.5)

    # The tablet's glass (the soft shadow at the edges and the faint sheen) over the video,
    # and the frame again on top of it, so the video looks like it is behind the glass.
    # Turn it off with tablet_glass = 0 in the tablet settings.
    if tablet_glass > 0 and not full:
        fixed:
            xysize (tablet_picture_w, tablet_picture_h)
            at Transform(zoom=tablet_width / float(tablet_picture_w), xpos=tablet_x + tablet_shift, ypos=tablet_y)
            add Transform("engine/tablet/images/tablet_glass.png", alpha=tablet_glass)
            add "engine/tablet/images/tablet_frame.png"

    # A click on the picture plays or pauses it.
    button:
        pos (tx, ty)
        xysize (tw, th)
        background None
        action Function(tablet_video_toggle)

    if video_state.controls:
        fixed:
            pos (tx, ty + th - video_controls_height)
            xysize (tw, video_controls_height)
            use video_controls(tw, video_controls_height, Function(tablet_video_stop))
            # The full screen button, at the right end of the bar, in the same style as the others.
            $ fs_image = tablet_fullscreen_off_image if full else tablet_fullscreen_image
            imagebutton:
                xalign 1.0
                xoffset -24
                yalign 0.5
                idle video_icon(fs_image, video_controls_color)
                hover video_icon(fs_image, video_controls_hover_color)
                action Function(tablet_video_full_toggle)


# Keeps the stat table (a debug overlay that sits above everything) from drawing over the
# tablet. The engine already hides it on some screens; the tablet is added to that list.
# The hint box uses the same list, so it is hidden while the tablet is in as well.
init 3 python:
    if tablet_hide_stats and "tablet_swap_tablet" not in counters_table_hide_on:
        counters_table_hide_on.append("tablet_swap_tablet")
