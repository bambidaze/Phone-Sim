##############################################################################
# phone_screens.rpy - EVERY SCREEN OF THE PHONE ITSELF (engine)
#
# ENGINE FILE: don't edit. An engine update replaces the whole engine folder.
# Settings: writer/settings/ (yours) and engine/phone/settings/ (standard values).
#
# A writer never needs to open this file.
#
# What it holds:
#   - the lock screen and the home screen
#   - the live chat, and the pieces every chat is drawn from: bubbles, grey
#     lines, the thought card, the typing bar
#   - the shared pieces used all over the phone: the backdrop and frame, the
#     status bar, the dark panels, banners and title bars, the navigation
#     buttons and the scroll handle
#   - the two story lines for the status bar:
#       $ set_battery(3)       the battery level
#       $ set_signal(False)    no signal (True brings it back)
#
# Where its settings are:
#   the phone (lock, home, status bar, banners...)   core_phone.rpy
#   the chats (window, bubbles, thought card...)     core_chats.rpy
#   fonts                                            core_fonts_and_sounds.rpy
# The Messages list is in message_screen.rpy, the Gallery in gallery.rpy, the
# picture viewer in image_viewer.rpy and InstaGab in instagab.rpy.
##############################################################################

# Waits for a click anywhere. zorder -1 puts it UNDER the phone, so buttons on
# the phone (a picture in a chat, the scroll handle) get the click first.
# The space bar and Enter do the same as a click.
screen wait_for_click():
    zorder -1
    key "K_SPACE" action Return(True)
    key "K_RETURN" action Return(True)
    key "K_KP_ENTER" action Return(True)
    button:
        xfill True
        yfill True
        background None
        action Return(True)

# ONE BUBBLE, for every chat. The player's bubbles sit on the right, everyone
# else's on the left. A name shows above the bubble only in group chats.
# A bubble can hold the typing dots, words, a picture or a video thumbnail
# (tap it to open it big), and the time (with the read ticks on your own
# messages: chat_time_row in read_ticks.rpy). The soft outline (bubble_edge_* in
# core_chats.rpy) is drawn over the bubble picture.
screen chat_bubble(msg, mine):
    $ is_typing = msg.get("kind") == "typing"
    $ has_image = msg.get("image")
    $ has_video = msg.get("video")
    $ has_text = msg.get("text")
    $ thumb = msg.get("thumb")
    $ speaker = msg.get("name")
    $ align_x = 1.0 if mine else 0.0
    $ offset_x = bubble_offset_sent if mine else bubble_offset_recv
    $ dm = (chat_app == "instagab")
    $ bub_text = ig_dm_text_color if dm else wa_text_color
    $ bub_time = ig_dm_time_color if dm else wa_time_color
    $ bg = ig_dm_bubble(mine) if dm else (sent_bubble if mine else received_bubble)
    $ edge_color = bubble_edge_sent_color if mine else bubble_edge_recv_color
    if bubble_edge_show and not dm:
        $ bg = Fixed(bg, Transform(Frame(bubble_edge_image, bubble_corner, bubble_corner, bubble_corner, bubble_corner), matrixcolor=TintMatrix(edge_color), alpha=bubble_edge_strength))
    frame:
        xalign align_x
        xoffset offset_x
        background bg
        padding (bubble_padding_x, bubble_padding_y)
        xmaximum chat_bubble_max
        vbox:
            spacing bubble_inner_gap
            if speaker:
                text speaker size chat_name_size color bub_time font font_chat
            if is_typing:
                text "..." size chat_text_size color bub_text font font_chat
            elif msg.get("deleted"):
                # A deleted message: the grey mark, with the time.
                hbox:
                    spacing 6
                    text deleted_icon size chat_text_size color bub_time font "DejaVuSans.ttf" yalign 0.5
                    text msg["text"] size chat_text_size color bub_time font font_chat italic True yalign 0.5
                if msg.get("time"):
                    use chat_time_row(msg, mine, bub_time, dm)
            elif has_image or has_video:
                button:
                    action Show("image_preview", img=msg.get("image"), video=msg.get("video"), length=msg.get("length"))
                    background None
                    padding (0, 0)
                    if has_video and thumb:
                        add thumb xsize thumbnail_width ysize thumbnail_max_height fit "contain"
                    elif has_video:
                        text chat_clean(video_label_text) size chat_text_size color bub_text font font_chat
                    else:
                        add msg["image"] xsize thumbnail_width ysize thumbnail_max_height fit "contain"
                if has_text:
                    text msg["text"] size chat_text_size color bub_text font font_chat
                if msg.get("time"):
                    use chat_time_row(msg, mine, bub_time, dm)
            else:
                text msg["text"] size chat_text_size color bub_text font font_chat
                if msg.get("time"):
                    use chat_time_row(msg, mine, bub_time, dm)

# A grey line in the middle of a chat: notice(...), "5 minutes later",
# "End of chat".
screen chat_system_line(msg):
    text msg["text"]:
        xalign 0.5
        size system_line_size
        color (ig_muted_color if chat_app == "instagab" else system_line_color)
        font font_system
        text_align 0.5

transform thought_fade:
    on show:
        alpha 0.0
        linear 0.2 alpha 1.0
    on hide:
        linear 0.2 alpha 0.0

# THE SCREEN-SHAPED MASK for the dark layers (thought card, clock race). Only the
# phone's screen is solid in it; the bevel (frame) is empty, so the dark layer stops at
# the bevel. It was made from phone_frame.png and the wallpaper shape, so if the frame
# picture is ever replaced with a different shape, this picture needs making again.
define phone_screen_mask = "engine/phone/images/phone_screen_mask.png"

# The colour of the dark layer, from phone_dim_color and phone_dim_percent
# (core_phone.rpy). One setting for the thought card, the clock race and the
# InstaGab friend request card.
init python:
    def dim_layer_color():
        pct = max(0, min(100, phone_dim_percent))
        return phone_dim_color[:7] + ("%02x" % int(round(pct * 255 / 100.0)))

# THE THOUGHT CARD. While it shows (and thought_dim is True), a dark layer
# (phone_dim_percent) covers the whole phone, banner included, so the card is the only bright thing on
# it. The layer is cut to the shape of the phone (the frame and the lock
# wallpaper), so the game picture around the phone is not darkened. The card
# is made from the banner pictures, so it matches them, and it grows upward
# from thought_bottom when the thought is long. A click on the card clears it;
# otherwise it fades away after thought_seconds.
# Its settings are in core_chats.rpy (section THOUGHT CARD).
screen phone_thought(thought_text, thought_name=None, thought_who=None, done=Return(True)):
    # done: what clearing the card does. Return(True) ends the story's wait (thought_wait);
    # Hide("phone_thought") just closes it (a thought shown while the player browses).
    zorder 40

    # The card's colours: the standard ones (core_chats.rpy, THOUGHT CARD), or the
    # thinker's own, if they are listed in thought_person_colors (Emma's are pink).
    $ own = thought_person_colors.get(thought_who) or {}
    $ t_bar = own.get("bar", thought_bar_color)
    $ t_edge = own.get("edge", thought_edge_color)
    $ t_accent = own.get("accent", thought_accent_color)
    $ t_label = own.get("label", thought_label_color)
    $ t_text = own.get("text", thought_text_color)

    if thought_seconds:
        timer thought_seconds action done

    # The space bar and Enter clear the card, like a click on it.
    key "K_SPACE" action done
    key "K_RETURN" action done
    key "K_KP_ENTER" action done

    # The dark layer: switched on or off with thought_dim (core_chats.rpy).
    if thought_dim:
        add AlphaMask(Solid(dim_layer_color(), xysize=(471, 945)), phone_screen_mask):
            at thought_fade
            xalign 1.0
            ypos 50

    $ card_bg = Fixed(
        Transform(Frame("new_banner_fill", 20, 20, 20, 20), matrixcolor=TintMatrix(t_bar), alpha=thought_card_alpha),
        Transform(Frame("new_banner_edge", 20, 20, 20, 20), matrixcolor=TintMatrix(t_edge), alpha=thought_edge_alpha))
    if thought_accent_show:
        $ card_bg = Fixed(card_bg, Transform(Frame("new_banner_accent", 20, 20, 20, 20), matrixcolor=TintMatrix(t_accent)))

    # A click anywhere on the phone clears the card (thought_click_anywhere in
    # core_chats.rpy). This invisible button sits behind the card, which is added
    # after it, so the card still gets its own click.
    if thought_click_anywhere:
        button:
            xalign 1.0
            ypos 50
            xysize (471, 945)
            background None
            action done

    button:
        at thought_fade
        xalign 1.0
        xoffset banner_x
        ypos thought_bottom
        yanchor 1.0
        xsize new_banner_width
        background card_bg
        hover_background card_bg
        padding (26, 14, 22, 16)
        action done
        vbox:
            xfill True
            spacing 6
            if thought_name:
                text (chat_clean(thinking_named_text) % thought_name) size chat_name_size color t_label font font_system xalign 0.0
            else:
                text chat_clean(thinking_text) size chat_name_size color t_label font font_system xalign 0.0
            text thought_text:
                size thought_size
                color t_text
                font font_thought
                xalign thought_text_align
                text_align thought_text_align

# THE DARK LAYER WHILE THE CLOCK RACES (time_lapse.rpy). The same dark layer the
# thought card uses, cut to the shape of the phone. The big clock, the date and
# the dark panel behind them are drawn again on top of it, so they stay bright
# (and show even when a chat is open, where there is no big clock of its own).
# Shown by time_lapse(), hidden when the clock lands. Setting: time_lapse_dim.
screen time_lapse_dim():
    zorder 39

    add AlphaMask(Solid(dim_layer_color(), xysize=(471, 945)), phone_screen_mask):
        at thought_fade
        xalign 1.0
        ypos 50

    use phone_clock

# THE END CARD on the lock screen when the written story is over. It is the
# thought card (same pictures, colours and place) but it stays until the player
# taps it (then it goes away and the slider is all that is left). No dimming, no timer. The big clock above it shows the final time.
# Its words are in core_chats.rpy (section END CARD).
screen phone_end_card():
    $ card_bg = Fixed(
        Transform(Frame("new_banner_fill", 20, 20, 20, 20), matrixcolor=TintMatrix(thought_bar_color), alpha=thought_card_alpha),
        Transform(Frame("new_banner_edge", 20, 20, 20, 20), matrixcolor=TintMatrix(thought_edge_color), alpha=thought_edge_alpha))
    if thought_accent_show:
        $ card_bg = Fixed(card_bg, Transform(Frame("new_banner_accent", 20, 20, 20, 20), matrixcolor=TintMatrix(thought_accent_color)))

    button:
        xalign 1.0
        xoffset banner_x
        ypos thought_bottom
        yanchor 1.0
        xsize new_banner_width
        background card_bg
        hover_background card_bg
        padding (26, 14, 22, 16)
        action SetVariable("phone_at_end", False)
        vbox:
            xfill True
            spacing 6
            if end_card_name:
                text (chat_clean(thinking_named_text) % chat_clean(end_card_name)) size chat_name_size color thought_label_color font font_system xalign 0.0
            else:
                text chat_clean(thinking_text) size chat_name_size color thought_label_color font font_system xalign 0.0
            text chat_text(end_card_text):
                size thought_size
                color thought_text_color
                font font_thought
                xalign thought_text_align
                text_align thought_text_align

# The battery level (the picture and the percentage). Saved with the game.
# The story changes it with  $ set_battery(3)
default phone_battery = battery_start_level

# True = the normal 5G bars, False = no signal (greyed bars with an x). Saved
# with the game. The story changes it with  $ set_signal(False)
default phone_signal_on = True

init python:

    # Turns a status code into the words to show and their colour (core_phone.rpy,
    # section BANNERS). Capital letters don't matter, so "Online" and "online"
    # are the same. "New Message" and "Message Notification" work as codes too
    # (new_message uses the second). Any other status a writer sets is shown as
    # written.
    def banner_status(status):
        code = str(status).lower()
        if code == "online":
            return (status_online_text, status_online_color)
        if code == "offline":
            return (status_offline_text, status_offline_color)
        if code in ("new", "new message"):
            return (status_new_text, status_new_color)
        if code in ("notify", "message notification"):
            return (status_notify_text, status_other_color)
        if code == "typing":
            return (status_typing_text, status_typing_color)
        return (status, status_other_color)

    # One navigation button picture (nav_back, nav_circle or nav_square in
    # engine/phone/images/), coloured, and centred in a 56 x 56 box so it is easy to
    # click.
    def nav_icon(name, color):
        return Fixed(
            Transform("engine/phone/images/" + name + ".png", matrixcolor=TintMatrix(color), align=(0.5, 0.5)),
            xysize=(56, 56))

    # The battery picture for a level: the same drawing as the tablet's (an outline
    # with a fill that follows the level exactly, red when low). Its colours are in
    # core_tablet.rpy.
    def battery_picture(level):
        return tablet_battery_picture(max(0, min(100, level)))

    # THE BATTERY.   $ set_battery(3)
    # It changes straight away. The next time jump carries on down from there
    # (see THE BATTERY in time_lapse.rpy).
    def set_battery(level):
        store.phone_battery = level
        battery_forget(store.phone_owner_now)
        renpy.restart_interaction()

    # THE SIGNAL.   $ set_signal(False)   no signal
    #               $ set_signal(True)    back to normal
    # It stays until the story changes it again.
    def set_signal(on):
        store.phone_signal_on = bool(on)
        renpy.restart_interaction()

    # ----- the dark panels behind the clock and the status bar -----
    # (core_phone.rpy, section DARK PANELS)

    # Remembers sizes already measured, so each text is only measured once.
    text_size_cache = {}

    # The real size (width, height) of a piece of text, in pixels. Gives None
    # if it can't be measured; the panels then use their fallback sizes.
    def measure_text(s, font, size):
        key = (s, font, size)
        if key in text_size_cache:
            return text_size_cache[key]
        try:
            r = renpy.render(Text(s, font=font, size=size), 3000, 1000, 0, 0)
            w, h = r.get_size()
            result = (int(w), int(h))
        except Exception:
            return None
        text_size_cache[key] = result
        return result

    # The panel behind the big time and the date: (x, y, width, height) on the
    # frame picture. It covers both, plus the padding, and moves with
    # clock_group_xoffset and clock_group_yoffset like they do.
    def clock_panel_rect():
        cw = measure_text(store.phone_time, font_clock, clock_size)
        dw = measure_text(store.phone_date, font_date, date_size)
        if cw is None or dw is None:
            fx, fy, fw, fh = clock_panel_fallback
            return (fx + clock_group_xoffset, fy + clock_group_yoffset, fw, fh)
        pad_l, pad_t, pad_r, pad_b = clock_panel_padding
        c_right = 471 + clock_xoffset + clock_group_xoffset
        d_right = 471 + date_xoffset + clock_group_xoffset
        left = min(c_right - cw[0], d_right - dw[0]) - pad_l
        right = max(c_right, d_right) + pad_r
        top = (clock_ypos + clock_group_yoffset - 50) - pad_t
        bottom = (date_ypos + clock_group_yoffset - 50) + dw[1] + pad_b
        return (left, top, right - left, bottom - top)

    # The two pills behind the status bar: (left pill, right pill), each
    # (x, y, width, height) on the frame picture. The left one fits the small
    # clock. The right one runs from the signal bars to the end of the
    # percentage, so it is shorter at 3% than at 100%.
    def status_pill_rects():
        h = status_pill_height
        top = status_pill_center_y - h // 2

        left_rect = status_pill_left_fallback
        c = measure_text(store.phone_time, font_status_clock, status_clock_size)
        if c is not None:
            left_rect = (status_clock_pos[0] - status_pill_pad_x, top, c[0] + 2 * status_pill_pad_x, h)

        right_rect = status_pill_right_fallback
        pad_l, pad_r = status_pill_right_padding
        x0 = status_signal_pos[0] - pad_l
        if status_percent_show:
            p = measure_text(str(store.phone_battery) + "%", font_battery_percent, status_percent_size)
            if p is not None:
                right_rect = (x0, top, status_percent_pos[0] + p[0] + pad_r - x0, h)
        else:
            # No percentage: the pill ends after the battery picture (44 wide).
            right_rect = (x0, top, status_battery_pos[0] + 44 + pad_r - x0, h)

        return (left_rect, right_rect)

# ONE BANNER. Used for the chat header, an old chat's header, the new-message
# notification and every row of the Messages list.
#   name, avatar   who it is
#   words          the status words, like "New Message" or "OFFLINE"
#   dot_color      the colour of the dot before the words
#   ring_color     the colour of the ring round the avatar (if rings are on)
#   accent         True shows the coloured bar on the left (if bars are on)
#   top            where the banner's top sits
# It is built from the banner pictures, coloured from core_phone.rpy
# (section BANNERS).
screen new_banner(name, avatar, words, dot_color, ring_color, accent, top):
    $ typing_words = (words == status_typing_text)
    fixed:
        xalign 1.0
        xoffset banner_x
        ypos top
        xsize new_banner_width
        ysize new_banner_height

        add Frame("new_banner_fill", 20, 20, 20, 20) xsize new_banner_width ysize new_banner_height matrixcolor TintMatrix(new_banner_color) alpha new_banner_alpha
        add Frame("new_banner_edge", 20, 20, 20, 20) xsize new_banner_width ysize new_banner_height matrixcolor TintMatrix(new_banner_edge_color) alpha new_banner_edge_alpha
        if accent and new_banner_show_accent:
            add Frame("new_banner_accent", 20, 20, 20, 20) xsize new_banner_width ysize new_banner_height matrixcolor TintMatrix(new_banner_accent_color)

        if avatar:
            add AlphaMask(Transform(avatar, fit="cover", xysize=(64, 64)), "engine/phone/images/new_banner_mask.png") xpos 15 ypos 8
        if new_banner_show_ring:
            add "new_banner_ring" xpos 12 ypos 5 matrixcolor TintMatrix(ring_color)

        text name:
            xpos 92
            ypos 12
            size new_banner_name_size
            color new_banner_name_color
            font font_new_banner_name

        hbox:
            xpos 92
            ypos 46
            spacing 8
            text "\u25CF" size 18 color dot_color font "DejaVuSans.ttf" yoffset 0
            text words size new_banner_status_size color (status_typing_color if typing_words else new_banner_status_color) font (font_banner_typing if typing_words else font_banner_status) yoffset 2

# A TITLE BAR, at the top of the Messages list, the Gallery and the Wallpapers
# screen. The same card as a banner, with the title on the left, an optional
# small text on the right (like "14 found"), and an optional small button
# beside it (like the Gallery's "Wallpapers" button).
screen title_banner(title, right_text=None, pill_text=None, pill_action=None):
    fixed:
        xalign 1.0
        xoffset banner_x
        ypos banner_top
        xsize new_banner_width
        ysize title_banner_height

        add Frame("new_banner_fill", 20, 20, 20, 20) xsize new_banner_width ysize title_banner_height matrixcolor TintMatrix(new_banner_color) alpha new_banner_alpha
        add Frame("new_banner_edge", 20, 20, 20, 20) xsize new_banner_width ysize title_banner_height matrixcolor TintMatrix(new_banner_edge_color) alpha new_banner_edge_alpha

        text title:
            xpos 24
            yalign 0.5
            size messages_title_size
            color new_banner_name_color
            font font_title
        if right_text or pill_text:
            hbox:
                xalign 1.0
                xoffset -24
                yalign 0.5
                spacing 14
                if pill_text:
                    button:
                        yalign 0.5
                        ysize 34
                        padding (16, 0)
                        background Transform(Frame(wallpaper_pill_image, 17, 17, 17, 17), matrixcolor=TintMatrix(wallpapers_pill_color))
                        hover_background Transform(Frame(wallpaper_pill_image, 17, 17, 17, 17), matrixcolor=TintMatrix(wallpapers_pill_hover))
                        action pill_action
                        text pill_text:
                            yalign 0.5
                            size wallpapers_pill_size
                            color wallpapers_pill_text_color
                            font font_banner_status
                if right_text:
                    text right_text:
                        yalign 0.5
                        size new_banner_status_size
                        color new_banner_status_color
                        font font_banner_status

# The banner for the contact whose chat this is.
#   notification=True    the new-message banner on the lock or home screen.
#                        Tapping it plays the chat (not while a thought card
#                        shows: phone_thinking, in phone.rpy).
#   notification=False   the header at the top of a live chat: ONLINE,
#                        OFFLINE or typing...
screen phone_banner(notification=False):
    if notification:
        use new_banner(contact_display(current_contact), contact_picture(current_contact), status_notify_text, new_banner_dot_color, new_banner_ring_color, True, banner_top)
        textbutton "":
            xalign 1.0
            xoffset banner_x
            ypos banner_top
            xsize new_banner_width
            ysize new_banner_height
            background None
            action (NullAction() if phone_thinking else [
                SetVariable("show_notification", False),
                Hide("phone_lock"),
                Jump(notification_target)
            ])
    else:
        $ head_words, head_dot = banner_status(current_status)
        $ head_ring = new_banner_ring_color if str(current_status).lower() in ("online", "typing") else new_banner_edge_color
        use new_banner(contact_display(current_contact), contact_picture(current_contact), head_words, head_dot, head_ring, False, banner_top)

# ONE DARK PANEL. "rect" is (x, y, width, height) on the frame picture. The
# pictures are white and stretch to any size with their corners kept; the
# game colours them (core_phone.rpy, section DARK PANELS).
screen text_panel(rect, fill_image, edge_image, corner):
    $ panel_x, panel_y, panel_w, panel_h = rect
    fixed:
        xpos panel_x
        ypos panel_y
        xysize (panel_w, panel_h)
        add Frame(fill_image, corner, corner, corner, corner) xsize panel_w ysize panel_h matrixcolor TintMatrix(panel_color) alpha panel_alpha
        if panel_edge_alpha > 0:
            add Frame(edge_image, corner, corner, corner, corner) xsize panel_w ysize panel_h matrixcolor TintMatrix(panel_edge_color) alpha panel_edge_alpha

# The two small pills behind the status bar. They are drawn BEFORE the phone
# frame, so the frame covers any edge that reaches the bevel.
screen phone_pills():
    if status_bar_show and status_pills_show:
        $ pill_left, pill_right = status_pill_rects()
        fixed:
            xalign 1.0
            ypos (50 + status_row_yoffset)
            xsize 471
            ysize 945

            if status_clock_show:
                use text_panel(pill_left, status_pill_fill_image, status_pill_edge_image, status_pill_corner)
            use text_panel(pill_right, status_pill_fill_image, status_pill_edge_image, status_pill_corner)

# THE BIG CLOCK AND DATE, on the lock screen and the home screen, with the
# dark panel behind them (core_phone.rpy, section LOCK SCREEN).
screen phone_clock():
    if clock_panel_show:
        $ clock_panel = clock_panel_rect()
        fixed:
            xalign 1.0
            ypos 50
            xsize 471
            ysize 945

            use text_panel(clock_panel, clock_panel_fill_image, clock_panel_edge_image, clock_panel_corner)

    text phone_time:
        xalign 1.0
        xoffset (clock_xoffset + clock_group_xoffset)
        ypos (clock_ypos + clock_group_yoffset)
        size clock_size
        color "#ffffff"
        font font_clock
    text phone_date:
        xalign 1.0
        xoffset (date_xoffset + clock_group_xoffset)
        ypos (date_ypos + clock_group_yoffset)
        size date_size
        color "#ffffff"
        font font_date

# ----- the shared pieces of every phone screen -----

# THE STATUS BAR: the small clock on the left; the signal, battery and
# percentage on the right. It is drawn on top of the frame, so it shows on
# every phone screen. The dark pills behind it are phone_pills above.
# Settings: core_phone.rpy, section STATUS BAR.
screen phone_statusbar():
    if status_bar_show:
        fixed:
            xalign 1.0
            ypos (50 + status_row_yoffset)
            xsize 471
            ysize 945

            if status_clock_show:
                text phone_time pos status_clock_pos yanchor 0.5 size status_clock_size color status_clock_color font font_status_clock
            if status_signal_show:
                add (status_signal_image if phone_signal_on else status_signal_none_image) pos status_signal_pos
            add battery_picture(phone_battery) pos status_battery_pos
            if status_percent_show:
                text (str(phone_battery) + "%") pos status_percent_pos yanchor 0.5 size status_percent_size color status_percent_color font font_battery_percent

# THE BACKDROP for chats, the Messages list, the Gallery and the Wallpapers
# screen: black, the chat background picture (core_phone.rpy, section CHAT
# BACKGROUND), the status pills, the phone frame and the status bar.
screen phone_backdrop():
    # chat_screen_black (core_phone.rpy): True = the whole game screen goes black;
    # False = the scene stays visible and only the inside of the phone is black.
    if chat_screen_black:
        add Solid(chat_base_color)
    else:
        add AlphaMask(Solid(chat_base_color, xysize=(471, 945)), phone_screen_mask) xalign 1.0 ypos 50
    if chat_background_image:
        add chat_background_image xalign 1.0 ypos 50 alpha chat_background_alpha
    use phone_pills
    add "phone_frame" xalign 1.0 ypos 50
    use phone_statusbar

# THE BACKDROP for the lock screen and the home screen: a wallpaper (471 x 945,
# the same size as the frame), the status pills, the frame and the status bar.
screen phone_backdrop_wallpaper(wallpaper):
    add wallpaper xalign 1.0 ypos 50
    use phone_pills
    add "phone_frame" xalign 1.0 ypos 50
    use phone_statusbar

# THE THREE NAVIGATION BUTTONS along the bottom of the phone, with the dark
# pill behind them. While the clock races forward (or a thought card shows) the
# buttons do nothing, like the slider.
#   back_actions   what the « button does
#   home_actions   what the circle button does
# Leave either out and that button is only a picture: a click goes straight
# through it to the story (so a playing chat still moves on when clicked).
# The square button does nothing yet.
screen phone_nav(back_actions=None, home_actions=None):
    fixed:
        xalign 1.0
        ypos 50
        xsize 471
        ysize 945

        if nav_pill_show:
            use text_panel(nav_pill_rect, nav_pill_fill_image, nav_pill_edge_image, nav_pill_corner)

        # The circle is at 206 (the middle of the phone); the other two are
        # nav_button_gap to each side (core_phone.rpy, NAVIGATION BUTTONS).
        add nav_icon("nav_square", nav_button_color) xpos (206 - nav_button_gap) ypos 864

        if home_actions:
            imagebutton:
                xpos 206
                ypos 864
                idle nav_icon("nav_circle", nav_button_color)
                hover nav_icon("nav_circle", nav_button_hover_color)
                action home_actions
                sensitive (not slider_busy)
        else:
            add nav_icon("nav_circle", nav_button_color) xpos 206 ypos 864

        if back_actions:
            imagebutton:
                xpos (206 + nav_button_gap)
                ypos 864
                idle nav_icon("nav_back", nav_button_color)
                hover nav_icon("nav_back", nav_button_hover_color)
                action back_actions
                sensitive (not slider_busy)
        else:
            add nav_icon("nav_back", nav_button_color) xpos (206 + nav_button_gap) ypos 864

# THE TYPING BAR at the bottom of a chat. Only a picture: nothing happens when
# it is clicked (core_chats.rpy, section TYPING BAR).
screen phone_composer():
    if composer_show:
        fixed:
            xalign 1.0
            ypos 50
            xsize 471
            ysize 945

            add chat_pic(composer_bar_image, ig_dm_bar_color) pos composer_bar_pos
            add chat_pic(composer_emoji_image, ig_dm_icon_color) pos composer_emoji_pos
            add chat_pic(composer_attach_image, ig_dm_icon_color) pos composer_attach_pos
            add chat_pic(composer_camera_image, ig_dm_icon_color) pos composer_camera_pos
            add chat_pic(composer_mic_image, ig_dm_icon_color) pos composer_mic_pos

# THE SCROLL HANDLE, used by every scrolling window on the phone.
#   vp_id    the id of the scrolling window it belongs to
#   needed   True when there is more than fits (otherwise it is hidden)
#   top      where the scrolling window starts, from the top of the game screen
#   height   how tall the scrolling window is
# Its look is in core_phone.rpy (section SCROLL HANDLE).
screen scroll_handle(vp_id, needed, top, height, color=None, hover_color=None, handle_alpha=None):
    if needed:
        vbar:
            value YScrollValue(vp_id)
            xalign 1.0
            xoffset (chat_xoffset - scrollbar_handle_inset)
            ypos (top + scrollbar_top_gap)
            xsize scrollbar_handle_width
            ysize (height - scrollbar_top_gap)
            base_bar Null()
            thumb (Transform(Frame(scrollbar_handle_image, 3, 3, 3, 3), matrixcolor=TintMatrix(color), alpha=handle_alpha) if color else Transform(Frame(scrollbar_handle_image, 3, 3, 3, 3), alpha=scrollbar_handle_alpha))
            hover_thumb Transform(Frame(scrollbar_handle_image, 3, 3, 3, 3), matrixcolor=TintMatrix(hover_color or scrollbar_handle_hover_color), alpha=scrollbar_handle_hover_alpha)

# A SCROLLING CHAT, with its scroll handle and the typing bar. Used by live
# chats and old chats.
#   vp_id     a name for this scrolling window, like "chat_vp"
#   adj       where it is scrolled to
#   messages  the messages to show
#   height    how tall the window is
# An empty space as tall as the window sits above the first message, so a
# short chat sits at the bottom, like a real phone.
screen chat_view(vp_id, adj, messages, height, limit=None):
    # While reply buttons show (chat_choices.rpy), the live chat window is
    # shorter to make room for them.
    $ view_height = chat_visible_height(vp_id, height)
    # A live chat draws only its newest "limit" messages (0 or None = all of them).
    # The full history is still saved; the old-chat screens still show everything.
    $ messages = chat_shown_on(messages)
    $ shown_messages = messages[-limit:] if limit else messages
    viewport:
        id vp_id
        xalign 1.0
        xoffset chat_xoffset
        ypos chat_top()
        xsize chat_window_width
        ysize view_height
        yadjustment adj
        yinitial 1.0
        mousewheel True
        # No fixed box with yfit around this: a long chat grew past the
        # 8192-pixel limit Ren'Py puts on one, and the game stopped.
        vbox:
            xsize chat_window_width
            spacing message_gap
            null height view_height
            for msg in shown_messages:
                if msg.get("kind") == "system":
                    use chat_system_line(msg)
                else:
                    use chat_bubble(msg, is_player(msg.get("from", "")))

    use scroll_handle(vp_id, adj.range > view_height, chat_top(), view_height)

    # The reply buttons take the typing bar's place while a choice is showing.
    if not chat_choosing(vp_id):
        use phone_composer

# The navigation buttons for the Messages list, an old chat, the Gallery and
# the Wallpapers screen. "actions" is what the « button does; the circle
# button always goes to the home screen.
screen phone_back_button(actions):
    use phone_nav(actions, [Hide("message_list"), Hide("message_history"), Hide("gallery"), Hide("wallpapers"), Show("phone_homescreen")])

# THE LIVE CHAT. The navigation buttons are only pictures here, so a playing
# chat can't be left half way.
screen phone_overlay():
    use phone_backdrop

    # Stops the mouse wheel from rolling the game back while a chat is playing.
    # These sit under the scrolling window, so the window gets the wheel first.
    key "mousedown_4" action NullAction()
    key "mousedown_5" action NullAction()

    use chat_view("chat_vp", chat_yadj, phone_messages, chat_live_height, chat_live_message_limit)
    use phone_banner
    use phone_nav

# THE LOCK SCREEN: its wallpaper, the big clock and date, the slider
# (lock_slider.rpy), and the new-message banner when one arrives.
screen phone_lock():
    use phone_backdrop_wallpaper(phones[phone_owner_now]["lock"])

    use phone_clock

    # The banners come after the clock, so the clock's panel never covers them.
    if show_notification:
        use phone_banner(notification=True)
    if show_ig_notification:
        use ig_notice

    if phone_at_end:
        use phone_end_card
    use lock_slider

# The red badge picture, used on the home screen and in InstaGab.
image badge:
    "engine/phone/images/buttons/badge.png"
    xysize (26, 26)

# THE HOME SCREEN: the player's wallpaper, the big clock and date, the
# new-message banner when one arrives, and the four app icons.
screen phone_homescreen():
    $ home_wallpaper_file = wallpaper_file(phone_home_wallpaper) or phones[phone_owner_now]["lock"]
    use phone_backdrop_wallpaper(home_wallpaper_file)

    use phone_clock

    if show_notification:
        use phone_banner(notification=True)
    if show_ig_notification:
        use ig_notice

    # The four icons: calls (the list of people Sam can call), messages, InstaGab, gallery.
    # Their size and position are in core_phone.rpy (section HOME SCREEN).
    $ icon_box = (home_icon_size, home_icon_size)
    hbox:
        xalign 1.0
        xoffset home_icons_xoffset
        ypos home_icons_ypos
        spacing home_icons_gap

        imagebutton:
            idle Transform("call_idle", xysize=icon_box)
            hover Transform("call_active", xysize=icon_box)
            action [Hide("phone_homescreen"), Show("call_list")]
            sensitive (not slider_busy)

        imagebutton:
            idle Transform("message_idle", xysize=icon_box)
            hover Transform("message_active", xysize=icon_box)
            action [Hide("phone_homescreen"), Show("message_list")]
            sensitive (not slider_busy)

        imagebutton:
            idle Transform("instagram_idle", xysize=icon_box)
            hover Transform("instagram_active", xysize=icon_box)
            if ig_scene_waiting:
                action Function(ig_scene_go)
            elif ig_app_unlocked():
                action [Hide("phone_homescreen"), Show("instagab_feed")]
            else:
                action NullAction()
            sensitive (not slider_busy)

        imagebutton:
            idle Transform("gallery_idle", xysize=icon_box)
            hover Transform("gallery_active", xysize=icon_box)
            action [Hide("phone_homescreen"), Show("gallery")]
            sensitive (not slider_busy)

    # The red badge on the messages icon: how many chats are waiting.
    $ badge_count = len([c for c in waiting_chats if not chat_is_out(c)])
    if badge_count:
        fixed:
            xalign 1.0
            xoffset home_badge_xoffset
            ypos home_badge_ypos
            xsize 26
            ysize 26
            add "badge"
            text str(badge_count) size badge_size color "#ffffff" font font_badge align (0.5, 0.5)

    # The red circle on the InstaGab icon: DMs waiting plus new activity (likes, comments...).
    if ig_home_badge() > 0:
        fixed:
            xalign 1.0
            xoffset home_ig_badge_xoffset
            ypos home_badge_ypos
            xsize 26
            ysize 26
            add "badge"
            text ig_badge_text(ig_home_badge()) size badge_size color "#ffffff" font font_badge align (0.5, 0.5)

    use phone_nav
