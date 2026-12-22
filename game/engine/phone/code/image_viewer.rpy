##############################################################################
# image_viewer.rpy - THE PICTURE VIEWER AND THE VIDEO PLAYER (engine)
#
# ENGINE FILE: don't edit. An engine update replaces the whole engine folder.
# Settings: writer/settings/ (yours) and engine/phone/settings/ (standard values).
#
# A writer never needs to open this file.
#
# What it does in the game:
#   - tapping a picture (in a chat, the Gallery or InstaGab) opens it big, over
#     the phone's whole screen (black, or InstaGab's cream background when it
#     comes from InstaGab). A click closes it. If the picture can be a
#     wallpaper, a "Set as home wallpaper" button shows under it.
#   - a video from the portrait folder plays in that same panel, and closes by
#     itself at the end
#   - a video from the landscape folder plays on a sideways phone: the phone
#     turns, the video plays with a control bar (play, pause, stop, a time
#     slider and the volume), and the phone turns back at the end
#
# Where its settings are:
#   the viewer and the video player   core_gallery_and_video.rpy
#   which folder a video is in        writer_pictures_and_videos.rpy (VIDEOS)
##############################################################################

# True once the sideways phone has finished turning. The video starts then.
default video_turn_done = False

init python:
    import time

    def preview_video_check():
        # Called repeatedly while a video plays. When the video channel is
        # empty the clip has ended, so close the viewer.
        if renpy.music.get_playing(channel="movie") is None:
            renpy.hide_screen("image_preview")
            renpy.restart_interaction()

    # The picture to show big when a picture is tapped: its own file, or, if the
    # picture is listed in big_pictures (writer_pictures_and_videos.rpy), that file.
    def viewer_picture(img):
        try:
            return store.big_pictures.get(img, img)
        except TypeError:
            return img

    # True when this picture opens as a big picture (listed in big_pictures).
    def viewer_is_big(img):
        try:
            return img in store.big_pictures
        except TypeError:
            return False

    # True when an InstaGab page is open, so its pictures open on InstaGab's
    # own cream background instead of black.
    viewer_ig_screens = [
        "instagab_feed", "instagab_comments", "instagab_profile",
        "instagab_messages", "instagab_pending", "instagab_likes",
        "instagab_follows", "instagab_dm", "instagab_dm_history",
    ]

    def viewer_in_instagab():
        if not store.viewer_ig_background:
            return False
        if store.chat_app == "instagab":
            return True
        for name in viewer_ig_screens:
            if renpy.get_screen(name) is not None:
                return True
        return False

    # A picture opened from an InstaGab DM (live or old). Gives back who sent
    # it and when, for the DM picture card, or None when the picture is not
    # from a DM (or viewer_dm_style is False).
    def viewer_dm_info(img):
        if not store.viewer_dm_style or not img:
            return None
        if store.chat_app == "instagab" and renpy.get_screen("instagab_dm") is not None:
            who = store.current_contact
            msgs = store.phone_messages
        else:
            scr = renpy.get_screen("instagab_dm_history")
            if scr is None:
                return None
            who = scr.scope.get("who")
            msgs = store.chat_history.get(str(who) + ":dm", [])
        if not who:
            return None
        sender = who
        when = None
        for m in reversed(msgs or []):
            if isinstance(m, dict) and m.get("image") == img:
                f = m.get("from")
                if f == "me":
                    sender = store.phone_owner_now
                elif f and f != "them":
                    sender = f
                when = m.get("time")
                break
        return {"who": sender, "time": when}

    # The size a picture is drawn at to fit inside a box, keeping its shape.
    def viewer_fit_size(img, box_w, box_h):
        # A picture's real size: from its file, or (for a picture with a name
        # instead of a file) by drawing it once.
        try:
            w, h = renpy.image_size(img)
        except Exception:
            try:
                w, h = renpy.render(renpy.displayable(img), 0, 0, 0, 0).get_size()
            except Exception:
                return int(box_w), int(box_h)
        if not w or not h:
            return int(box_w), int(box_h)
        scale = min(float(box_w) / w, float(box_h) / h)
        if not store.viewer_upscale:
            scale = min(scale, 1.0)
        return max(1, int(w * scale)), max(1, int(h * scale))

    # True when this video file sits in the landscape folder, or in any folder
    # called landscape (like writer/cast/emma/videos/day_01/landscape/).
    def video_is_landscape(path):
        if not path:
            return False
        p = path.replace("\\", "/")
        return p.startswith(video_landscape_folder.replace("\\", "/")) or "/landscape/" in p

    # ----- the sideways video player's working memory -----
    # (Nothing here is saved with the game. It only lives while a video plays.)
    class VideoState(object):
        def __init__(self):
            self.adj = ui.adjustment(range=1.0, value=0.0, changed=video_seek_changed)
            self.reset()

        def reset(self):
            self.active = False        # a sideways video is open
            self.file = None
            self.fallback = None       # the length from video_clips, used if the video can't say
            self.length = None         # the real length in seconds, when known
            self.pos = 0.0             # where the video is now, in seconds
            self.paused = False
            self.volume = 1.0
            self.controls = True       # the control bar is showing
            self.mouse_last = None
            self.last_move = time.time()
            self.started_at = time.time()
            self.seek_target = None    # a seek waiting for the slider to settle
            self.seek_change = 0.0
            self.last_tick = time.time()  # the player counts the seconds itself
            self.seen_playing = False  # Renpy has reported the video as playing at least once
            self.updating = False      # the game itself is moving the slider handle
            self.ticks = 0

    # True while the left mouse button is held down.
    def video_mouse_down():
        try:
            import pygame_sdl2
            return bool(pygame_sdl2.mouse.get_pressed()[0])
        except Exception:
            return True

    # The slider calls this when the player clicks it or drags it. It also gets
    # called when the game itself moves the handle, so those calls are ignored,
    # and a change only counts as a jump while the mouse button is held down.
    def video_seek_changed(value):
        st = video_state
        if st.updating:
            return
        if not video_mouse_down():
            return
        renpy.write_log("video: slider jump to %.2f", value)
        st.seek_target = value
        st.seek_change = time.time()
        st.pos = value
        st.last_move = time.time()

    # ----- reading a video's length from the file itself -----
    # Renpy can't say how long a video is, so the player reads it from the
    # file's header. This works for .webm and .mp4 files. For any other kind of
    # file it gives back None, and the length in video_clips is used instead.

    def _ebml_number(data, pos, strip_marker):
        first = data[pos]
        mask = 0x80
        size = 1
        while size <= 8 and not (first & mask):
            mask >>= 1
            size += 1
        if size > 8:
            return None, 1
        value = (first & (mask - 1)) if strip_marker else first
        for i in range(1, size):
            value = (value << 8) | data[pos + i]
        return value, size

    def _webm_length(data):
        import struct
        end = len(data)
        pos = 0
        scale = 1000000
        duration = None
        info_end = None
        try:
            while pos < end - 2:
                ident, n = _ebml_number(data, pos, False)
                if ident is None:
                    return None
                pos += n
                size, n = _ebml_number(data, pos, True)
                if size is None:
                    return None
                pos += n
                if ident == 0x18538067:          # the Segment: look inside it
                    continue
                if ident == 0x1549A966:          # the Info block: look inside it
                    info_end = pos + size
                    continue
                if info_end is not None and pos > info_end:
                    break
                if ident == 0x2AD7B1:            # the time unit
                    scale = int.from_bytes(data[pos:pos + size], "big")
                elif ident == 0x4489:            # the duration
                    if size == 4:
                        duration = struct.unpack(">f", data[pos:pos + 4])[0]
                    elif size == 8:
                        duration = struct.unpack(">d", data[pos:pos + 8])[0]
                    break
                pos += size
        except Exception:
            return None
        if duration:
            return duration * scale / 1000000000.0
        return None

    def _mp4_length(f):
        import struct
        try:
            f.seek(0, 2)
            total = f.tell()
            pos = 0
            while pos + 8 <= total:
                f.seek(pos)
                head = f.read(8)
                size, kind = struct.unpack(">I4s", head)
                header = 8
                if size == 1:
                    size = struct.unpack(">Q", f.read(8))[0]
                    header = 16
                elif size == 0:
                    size = total - pos
                if kind == b"moov":
                    f.seek(pos + header)
                    body = f.read(size - header)
                    i = body.find(b"mvhd")
                    if i < 0:
                        return None
                    i += 4
                    version = body[i]
                    if version == 1:
                        timescale, duration = struct.unpack(">IQ", body[i + 20:i + 32])
                    else:
                        timescale, duration = struct.unpack(">II", body[i + 12:i + 20])
                    if timescale:
                        return duration / float(timescale)
                    return None
                if size < 8:
                    return None
                pos += size
        except Exception:
            return None
        return None

    def video_file_length(path):
        try:
            f = renpy.loader.load(path)
        except Exception:
            return None
        try:
            head = f.read(65536)
            if head[:4] == b"\x1a\x45\xdf\xa3":
                head = head + f.read(262144)
                return _webm_length(head)
            if head[4:8] == b"ftyp":
                return _mp4_length(f)
        except Exception:
            return None
        finally:
            try:
                f.close()
            except Exception:
                pass
        return None

    # A control-bar icon: one of the white pictures, coloured and shrunk to fit,
    # centred in a square box so every button is the same size.
    def video_icon(path, color, box=44):
        icon = Transform(path, size=(video_icon_size, video_icon_size), matrixcolor=TintMatrix(color), align=(0.5, 0.5))
        return Fixed(icon, xysize=(box, box))

    def video_fmt(seconds):
        seconds = int(max(0, seconds or 0))
        return "%d:%02d" % (seconds // 60, seconds % 60)

    # The portrait phone's screens. While a landscape video plays they are
    # taken away, and afterwards they are put back exactly as they were.
    video_phone_screens = [
        "phone_overlay", "gallery", "wallpapers", "message_list",
        "message_history", "phone_homescreen", "phone_lock", "instagab_dm",
    ]
    video_hidden_screens = []

    def video_apply_volume():
        renpy.music.set_volume(video_state.volume, channel="movie")

    def landscape_begin(video, length=None):
        st = video_state
        st.reset()
        st.adj = ui.adjustment(range=1.0, value=0.0, changed=video_seek_changed)
        st.active = True
        st.file = video
        st.fallback = length
        st.length = video_file_length(video) or length
        renpy.write_log("video: length from the file is %r (video_clips says %r)", st.length, length)
        st.volume = video_volume_start
        video_apply_volume()
        store.video_turn_done = (video_rotate_seconds <= 0)
        if store.video_turn_done:
            video_start_playback()
        del video_hidden_screens[:]
        for name in video_phone_screens:
            scr = renpy.get_screen(name)
            if scr is None:
                continue
            args = ()
            if name == "message_history":
                args = (scr.scope.get("cid"),)
            video_hidden_screens.append((name, args))
            renpy.hide_screen(name)

    # Starts the video. It is played on the movie channel, and the screen shows
    # whatever is playing there. (Telling the screen to play the video itself made
    # it start over each time the screen refreshed, which looked like flickering.)
    def video_start_playback():
        st = video_state
        st.started_at = time.time()
        st.last_tick = time.time()
        st.last_move = time.time()
        renpy.music.play(st.file, channel="movie", loop=False)

    # Called when the sideways phone has finished turning. The video starts now.
    def video_turn_finished():
        video_start_playback()
        store.video_turn_done = True

    # Called as the viewer closes. Stops the video and puts the volume back.
    def video_cleanup():
        st = video_state
        st.active = False
        renpy.music.stop(channel="movie")
        renpy.music.set_pause(False, channel="movie")
        renpy.music.set_volume(1.0, channel="movie")

    def landscape_end():
        store.video_turn_done = False
        for name, args in video_hidden_screens:
            renpy.show_screen(name, *args)
        del video_hidden_screens[:]
        renpy.hide_screen("video_restore")

    def video_toggle_pause():
        st = video_state
        st.paused = not st.paused
        renpy.music.set_pause(st.paused, channel="movie")
        st.last_move = time.time()

    # Jumps to a time in the video. Renpy can't jump inside a playing video, so
    # this starts the video again from that time.
    def video_seek_to(t):
        st = video_state
        if st.length:
            t = min(t, max(st.length - 0.3, 0))
        t = max(t, 0)
        renpy.write_log("video: restarting from %.2f", t)
        renpy.music.play("<from %.3f>%s" % (t, st.file), channel="movie", loop=False)
        if st.paused:
            renpy.music.set_pause(True, channel="movie")
        st.started_at = time.time()
        st.last_tick = time.time()
        st.pos = t

    # Runs many times a second while a sideways video is open (how often is
    # video_update_seconds in core_gallery_and_video.rpy).
    def video_poll():
        st = video_state
        if not st.active:
            return
        now = time.time()

        # Renpy does not always report that a video is playing, so the player
        # counts the seconds itself, from when the video started.
        playing = renpy.music.get_playing(channel="movie")
        if playing is not None:
            st.seen_playing = True
        st.ticks += 1
        if st.ticks % int(2.0 / max(video_update_seconds, 0.01)) == 1:
            renpy.write_log("video: pos=%.2f length=%r playing=%r", st.pos, st.length, playing)

        # The video has ended: close the viewer. It ends when the counted time
        # reaches the video's length (with a moment to spare), or, if Renpy has
        # been reporting the video, when Renpy says it has stopped.
        ended = False
        if st.length and st.pos >= st.length + 0.4:
            ended = True
        elif st.seen_playing and playing is None and (now - st.started_at) > 0.8:
            ended = True
        if ended:
            renpy.write_log("video: finished. pos=%.2f length=%r", st.pos, st.length)
            renpy.hide_screen("image_preview")
            renpy.restart_interaction()
            return

        # A jump waiting for the slider to settle.
        if st.seek_target is not None and (now - st.seek_change) > 0.25:
            t = st.seek_target
            st.seek_target = None
            video_seek_to(t)

        # Count the seconds, unless paused or a jump is waiting.
        if st.seek_target is None and not st.paused:
            st.pos = st.pos + (now - st.last_tick)
        st.last_tick = now

        # Move the slider handle. change() makes the slider redraw; the
        # "updating" flag stops the game mistaking this for the player's drag.
        # (Not while the player is dragging it.)
        if st.seek_target is None:
            shown = min(st.pos, st.length) if st.length else st.pos
            st.adj.range = max(st.length or 1.0, 1.0)
            st.updating = True
            try:
                st.adj.change(min(shown, st.adj.range))
            finally:
                st.updating = False

        # The control bar: it hides when the mouse has not moved for a while,
        # or has left the game window.
        try:
            mp = renpy.get_mouse_pos()
        except Exception:
            mp = None
        if mp != st.mouse_last:
            st.mouse_last = mp
            st.last_move = now
        try:
            import pygame_sdl2
            focused = pygame_sdl2.mouse.get_focused()
        except Exception:
            focused = True
        show = focused and ((now - st.last_move) < video_controls_hide_seconds
                            or (st.paused and video_controls_stay_when_paused)
                            or st.seek_target is not None)
        st.controls = bool(show)

    video_state = VideoState()

transform preview_fade:
    on show:
        alpha 0.0
        linear 0.3 alpha 1.0
    on hide:
        linear 0.3 alpha 0.0

# The sideways phone. It starts as the upright phone (turned 90 degrees, in the
# portrait phone's place), then turns and slides left into its landscape place.
# Closing it does the same in reverse. With video_rotate_seconds = 0 it simply
# appears and disappears.
transform landscape_turn(start_x, end_x):
    anchor (0.5, 0.5)
    ypos video_landscape_centre
    rotate_pad False
    on show:
        xpos start_x
        rotate 90
        parallel:
            ease video_rotate_seconds xpos end_x
        parallel:
            ease video_rotate_seconds rotate 0
    on hide:
        parallel:
            ease video_rotate_seconds xpos start_x
        parallel:
            ease video_rotate_seconds rotate 90

# Puts the portrait phone back once the sideways phone has turned away.
screen video_restore():
    modal True
    zorder 100
    timer video_rotate_seconds + 0.05 action Function(landscape_end)

# The control bar along the bottom of the video: play and pause, stop, the
# slider, the time, and the volume.
screen video_controls(bar_width, bar_height, stop_action=None):
    $ vs = video_state
    $ thumb_off = -(video_thumb_width // 2)

    fixed:
        xysize (bar_width, bar_height)
        add Solid(video_controls_bg_color)

        hbox:
            xalign 0.5
            yalign 0.5
            spacing video_controls_gap

            # Play / pause
            $ pp_image = video_play_image if vs.paused else video_pause_image
            imagebutton:
                idle video_icon(pp_image, video_controls_color)
                hover video_icon(pp_image, video_controls_hover_color)
                action Function(video_toggle_pause)

            # Stop (closes the video). stop_action lets another player (the tablet's) use
            # these controls with its own Stop; left out, it closes the sideways phone's player.
            imagebutton:
                idle video_icon(video_stop_image, video_controls_color)
                hover video_icon(video_stop_image, video_controls_hover_color)
                action (stop_action if stop_action else Hide("image_preview"))

            # The slider. Click it or drag the handle to jump around the video.
            bar:
                adjustment vs.adj
                xsize video_bar_width
                ysize video_bar_thickness
                yalign 0.5
                left_bar Solid(video_bar_done_color)
                right_bar Solid(video_bar_color)
                thumb Solid(video_thumb_color, xsize=video_thumb_width, ysize=video_bar_thickness)
                thumb_offset thumb_off

            # The time: where the video is, and how long it is.
            text ((video_fmt(min(vs.pos, vs.length)) + " / " + video_fmt(vs.length)) if vs.length else video_fmt(vs.pos)):
                yalign 0.5
                xminimum video_time_width
                size video_controls_text_size
                font font_system
                color video_controls_color

            # The volume
            add video_icon(video_volume_image, video_controls_color, 36):
                yalign 0.5

            bar:
                value FieldValue(vs, "volume", 1.0, action=Function(video_apply_volume))
                xsize video_volume_width
                ysize video_bar_thickness
                yalign 0.5
                left_bar Solid(video_bar_done_color)
                right_bar Solid(video_bar_color)
                thumb Solid(video_thumb_color, xsize=video_thumb_width, ysize=video_bar_thickness)
                thumb_offset thumb_off

# The sideways phone with the video on its screen.
screen landscape_player(video):

    # The video starts only after the phone has finished turning.
    if not video_turn_done:
        timer video_rotate_seconds action Function(video_turn_finished)

    $ land_w, land_h = video_landscape_size
    $ land_x, land_y, land_sw, land_sh = video_landscape_screen

    # Whole pixels only. A position with a decimal point is read as a fraction
    # of the screen, which put the phone far off the edge.
    $ end_x = int(round(config.screen_width - land_w / 2.0 - video_landscape_right))
    $ start_x = int(round(config.screen_width - video_portrait_width / 2.0 - video_landscape_right))

    # Space, and the game menu key, work as pause and stop.
    if video_turn_done:
        key "K_SPACE" action Function(video_toggle_pause)
        key "game_menu" action Hide("image_preview")
        timer video_update_seconds repeat True action Function(video_poll)

    fixed:
        at landscape_turn(start_x, end_x)
        xysize (land_w, land_h)

        # Black behind the video, exactly the size of the phone's screen.
        add Solid(viewer_color):
            pos (land_x, land_y)
            xysize (land_sw, land_sh)

        # The video sits in a box the size of the phone's screen. It is made as
        # tall as the box allows and centred, with black at the sides if the
        # video's shape is not the same as the screen's. The screen only shows
        # what is playing on the movie channel; the video is started in
        # video_start_playback above.
        if video_turn_done:
            fixed:
                pos (land_x, land_y)
                xysize (land_sw, land_sh)
                add Movie(channel="movie"):
                    xysize (land_sw, land_sh)
                    fit "contain"
                    align (0.5, 0.5)

            # A click on the video pauses it, or plays it again.
            button:
                pos (land_x, land_y)
                xysize (land_sw, land_sh)
                background None
                action Function(video_toggle_pause)

            # The controls, along the bottom of the phone's screen.
            if video_state.controls:
                fixed:
                    pos (land_x, land_y + land_sh - video_controls_height)
                    xysize (land_sw, video_controls_height)
                    use video_controls(land_sw, video_controls_height)

        # The phone's frame, on top of the video.
        add video_landscape_frame

# Opens a picture or video on the phone's whole screen (not on the whole game
# screen): black behind it, or InstaGab's cream background for a picture from
# InstaGab. The picture fills the width, keeping its shape.
# A click anywhere closes the viewer. A video from the landscape folder plays on
# a sideways phone instead (LANDSCAPE VIDEO PLAYER in core_gallery_and_video.rpy).
# If the picture has a wallpaper (WALLPAPERS in core_phone.rpy), a "Set as home
# wallpaper" button shows under the picture. "wallpaper" is the
# wallpaper's short name. Leave it out for a picture from a chat: the game
# finds it by the picture's own name. wallpaper_btn=False hides that button (InstaGab
# does this: the wallpaper is only set from the Gallery). A picture listed in
# big_pictures (writer_pictures_and_videos.rpy) opens as its big file, filling the
# whole phone screen like a wallpaper.
screen image_preview(img=None, video=None, length=None, wallpaper=None, wallpaper_btn=True):
    modal True
    zorder 100

    $ sideways = video_is_landscape(video)

    # Videos have sound, so pause the background music while one is open.
    on "show" action If(video, true=Function(renpy.music.set_pause, True, channel="music"))
    on "hide" action If(video, true=Function(renpy.music.set_pause, False, channel="music"))

    # A sideways video also takes the portrait phone away, and brings it back
    # after the sideways phone has turned away.
    if sideways:
        on "show" action Function(landscape_begin, video, length)
        on "hide" action [Function(video_cleanup), Show("video_restore")]

    # Stops the mouse wheel from rolling the game back while the viewer is open.
    key "mousedown_4" action NullAction()
    key "mousedown_5" action NullAction()

    # A click anywhere on the game screen closes the viewer. (This is invisible.)
    # With a sideways video it does nothing: the stop button closes it.
    button:
        xfill True
        yfill True
        background None
        action (NullAction() if sideways else Hide("image_preview"))

    if sideways:
        use landscape_player(video)

    else:
        $ is_big = bool(img and not video and viewer_is_big(img))

        # A big picture fills the whole phone screen, exactly like a wallpaper
        # does (the phone's frame and status bar sit on top of it).
        if is_big:
            fixed:
                at preview_fade
                use phone_backdrop_wallpaper(viewer_picture(img))

        # Which button (if any) shows under the picture. Only one ever shows.
        $ set_name = wallpaper or wallpaper_name_for(img)
        $ show_wall = bool(set_name and not video and wallpaper_btn and phone_owner_now == phone_pov)
        $ show_save = bool((img or video) and phone_owner_now != phone_pov)
        $ button_room = (wallpaper_button_height + 2 * wallpaper_button_gap) if (show_wall or show_save) else 0
        $ area_x, area_y, area_w, area_h = viewer_area
        $ dm = viewer_dm_info(img) if (img and not video and not is_big) else None

        # The background fills the whole phone screen (no box): InstaGab's cream
        # background with its little drawings when the picture comes from
        # InstaGab, otherwise viewer_color. The clock and battery stay on top.
        if not is_big:
            fixed:
                at preview_fade
                # (A DM picture always sits on the cream page, as part of the DM.)
                if dm or viewer_in_instagab():
                    add Transform(ig_bg_shape, matrixcolor=TintMatrix(ig_bg_color)) xalign 1.0 ypos 50
                    add Transform(ig_pattern, matrixcolor=TintMatrix(ig_pattern_color), alpha=ig_pattern_alpha) xalign 1.0 ypos 50
                else:
                    add AlphaMask(Solid(viewer_color, xysize=(471, 945)), phone_screen_mask) xalign 1.0 ypos 50
                use phone_pills
                add "phone_frame" xalign 1.0 ypos 50
                use phone_statusbar
                use phone_nav

        # The space the picture and its button sit in, on the phone's screen.
        fixed:
            at preview_fade
            xalign 1.0
            ypos 50
            xysize (471, 945)

            fixed:
                pos (area_x, area_y)
                xysize (area_w, area_h)

                # The picture fills the width. When a button shows, the picture's
                # space ends above it, so the button never covers the picture.
                if video:
                    fixed:
                        xpos viewer_margin
                        ypos viewer_margin
                        xysize (area_w - 2 * viewer_margin, area_h - button_room - 2 * viewer_margin)
                        add Movie(play=video, loop=False):
                            xysize (area_w - 2 * viewer_margin, area_h - button_room - 2 * viewer_margin)
                            align (0.5, 0.5)
                            fit ("contain" if viewer_upscale else "scale-down")
                elif img and not is_big and not dm:
                    fixed:
                        xpos viewer_margin
                        ypos viewer_margin
                        xysize (area_w - 2 * viewer_margin, area_h - button_room - 2 * viewer_margin)
                        add viewer_picture(img):
                            xysize (area_w - 2 * viewer_margin, area_h - button_room - 2 * viewer_margin)
                            align (0.5, 0.5)
                            fit ("contain" if viewer_upscale else "scale-down")

                # A click on the picture closes the viewer too (and stops a video).
                button:
                    xfill True
                    yfill True
                    background None
                    action Hide("image_preview")

                # The "Set as home wallpaper" button. After it is pressed (or when this
                # is already the wallpaper in use) it shows the "set" words and does
                # nothing more. It sits above the click-to-close button, so pressing it
                # does not close the viewer.
                # Not on someone else's phone: there, Save to my phone does the job instead.
                if show_wall:
                    $ is_set = (phone_home_wallpaper == set_name)
                    button:
                        xalign 0.5
                        yalign 1.0
                        yoffset -wallpaper_button_gap
                        xysize (wallpaper_button_width, wallpaper_button_height)
                        padding (0, 0)
                        background Transform(Frame(wallpaper_button_image, 25, 25, 25, 25), matrixcolor=TintMatrix(wallpaper_button_done_color if is_set else wallpaper_button_color))
                        hover_background Transform(Frame(wallpaper_button_image, 25, 25, 25, 25), matrixcolor=TintMatrix(wallpaper_button_done_color if is_set else wallpaper_button_hover))
                        action (NullAction() if is_set else Function(set_home_wallpaper, set_name))
                        hbox:
                            align (0.5, 0.5)
                            spacing 8
                            if is_set:
                                text "✓" size wallpaper_button_size color wallpaper_button_done_text font "DejaVuSans.ttf" yalign 0.5
                            text (wallpaper_done_text if is_set else wallpaper_set_text):
                                size wallpaper_button_size
                                color (wallpaper_button_done_text if is_set else wallpaper_button_text_color)
                                font font_wallpaper_button
                                yalign 0.5

                # SAVE TO MY PHONE: on someone else's phone, a picture or video can
                # be copied into the gallery of the person looking. It sits under the
                # picture, in the same place as the wallpaper button, and pressing it
                # doesn't close the viewer.
                if show_save:
                    $ is_saved = phone_has_saved(img, video)
                    button:
                        xalign 0.5
                        yalign 1.0
                        yoffset -wallpaper_button_gap
                        xysize (wallpaper_button_width, wallpaper_button_height)
                        padding (0, 0)
                        background Transform(Frame(wallpaper_button_image, 25, 25, 25, 25), matrixcolor=TintMatrix(wallpaper_button_done_color if is_saved else wallpaper_button_color))
                        hover_background Transform(Frame(wallpaper_button_image, 25, 25, 25, 25), matrixcolor=TintMatrix(wallpaper_button_done_color if is_saved else wallpaper_button_hover))
                        action (NullAction() if is_saved else Function(save_to_my_phone, img, video, length))
                        hbox:
                            align (0.5, 0.5)
                            spacing 8
                            if is_saved:
                                text "✓" size wallpaper_button_size color wallpaper_button_done_text font "DejaVuSans.ttf" yalign 0.5
                            text chat_clean(save_to_my_phone_done_text if is_saved else save_to_my_phone_text):
                                size wallpaper_button_size
                                color (wallpaper_button_done_text if is_saved else wallpaper_button_text_color)
                                font font_wallpaper_button
                                yalign 0.5

        if dm:
            fixed:
                at preview_fade
                use viewer_dm_card(img, dm, 50 + area_y + area_h - button_room)

    # A portrait video closes by itself once it has played for its length.
    if video and length and not sideways:
        timer length + 0.5 action Hide("image_preview")

# A PICTURE FROM AN INSTAGAB DM, shown as part of InstaGab: the DM's own top
# (the logo with a back arrow, then the sender's ringed picture and name), and
# the picture as a print on the cream page, in a cream frame with a gold edge
# and a soft shadow, with "Sent 10:42 PM" under it. "bottom" is how far down
# the game screen it may reach (above a Save to my phone button). The settings
# are under DM PICTURES in core_gallery_and_video.rpy.
screen viewer_dm_card(img, dm, bottom):
    $ glow_d = ig_strip_icon + 2 * ig_hover_glow_pad
    $ ring_box = ig_dm_avatar_size + 2 * (ig_dm_avatar_ring + 1)
    $ who = dm["who"]
    $ sent = (viewer_dm_sent_text % dm["time"]) if dm.get("time") else ""
    $ sent_h = (viewer_dm_sent_size + viewer_dm_sent_gap) if sent else 0
    $ top = ig_top + ig_strip_h + ig_dm_band_h + viewer_dm_gap
    $ room_h = max(100, bottom - viewer_dm_gap - sent_h - top)
    $ pw, ph = viewer_fit_size(viewer_picture(img), ig_page_w - 2 * (viewer_dm_side + viewer_dm_mat), room_h - 2 * viewer_dm_mat)
    $ cw = pw + 2 * viewer_dm_mat
    $ ch = ph + 2 * viewer_dm_mat
    $ card_y = top + max(0, (room_h - ch) // 2)

    # The top strip: the InstaGab lettering, and a back arrow that closes the picture.
    use ig_band(ig_top, ig_strip_h):
        add Transform(ig_logo_text_image, fit="contain", xysize=(ig_dm_logo_w, ig_dm_logo_h), matrixcolor=TintMatrix(ig_dm_logo_color)) align (0.5, 0.5)
        button:
            xpos 4
            yalign 0.5
            xysize (48, ig_strip_h)
            padding (0, 0)
            background None
            action Hide("image_preview")
            fixed:
                align (0.5, 0.5)
                xysize (glow_d, glow_d)
                add ig_disc(glow_d, ig_hover_glow_color) at ig_glow_on_hover(ig_hover_glow_alpha)
                add ig_icon("back", ig_strip_icon - 4, ig_icon_color) align (0.5, 0.5)

    # Who sent it: their ringed picture and their name, as at the top of the DM.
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
            text viewer_dm_photo_text size ig_dm_status_size color ig_muted_color font ig_font

    # The picture, as a print lying on the page.
    fixed:
        xalign 1.0
        xoffset chat_xoffset
        xysize (ig_page_w, config.screen_height)

        fixed:
            xpos ((ig_page_w - cw) // 2)
            ypos card_y
            xysize (cw, ch)
            if viewer_dm_shadow:
                add Transform(Frame("new_banner_fill", 20, 20, 20, 20), xysize=(cw, ch), matrixcolor=TintMatrix("#000000"), alpha=viewer_dm_shadow_alpha) pos (0, viewer_dm_shadow_offset)
            add Transform(Frame("new_banner_fill", 20, 20, 20, 20), xysize=(cw, ch), matrixcolor=TintMatrix(viewer_dm_mat_color))
            # The picture, centred in the frame.
            fixed:
                pos (viewer_dm_mat, viewer_dm_mat)
                xysize (pw, ph)
                add Transform(viewer_picture(img), xysize=(pw, ph), fit="contain") align (0.5, 0.5)
            add Transform(Frame("new_banner_edge", 20, 20, 20, 20), xysize=(cw, ch), matrixcolor=TintMatrix(viewer_dm_edge_color))

            # Tapping the print shows the picture full size, over the whole phone screen.
            button:
                xysize (cw, ch)
                padding (0, 0)
                background None
                action Show("viewer_dm_full", img=img)

        if sent:
            text sent:
                xalign 0.5
                ypos (card_y + ch + viewer_dm_sent_gap)
                size viewer_dm_sent_size
                color viewer_dm_sent_color
                font ig_font


# A DM picture full size: tapping the print above opens this, over the whole
# phone screen, on viewer_color (black). A click closes it, back to the print.
screen viewer_dm_full(img):
    modal True
    zorder 110
    $ area_x, area_y, area_w, area_h = viewer_area

    key "mousedown_4" action NullAction()
    key "mousedown_5" action NullAction()
    key "game_menu" action Hide("viewer_dm_full")

    fixed:
        at preview_fade
        add AlphaMask(Solid(viewer_color, xysize=(471, 945)), phone_screen_mask) xalign 1.0 ypos 50
        use phone_pills
        add "phone_frame" xalign 1.0 ypos 50
        use phone_statusbar

        fixed:
            xalign 1.0
            ypos 50
            xysize (471, 945)
            fixed:
                pos (area_x, area_y)
                xysize (area_w, area_h)
                add Transform(viewer_picture(img), xysize=(area_w, area_h), fit=("contain" if viewer_upscale else "scale-down")) align (0.5, 0.5)

    button:
        xfill True
        yfill True
        background None
        action Hide("viewer_dm_full")
