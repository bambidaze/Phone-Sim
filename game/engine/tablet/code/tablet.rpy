##############################################################################
# tablet.rpy - THE TABLET SCREEN (engine)
#
# ENGINE FILE: don't edit. An engine update replaces the whole engine folder.
# Settings: writer/settings/ (yours) and engine/tablet/settings/ (standard values).
#
# A writer never needs to open this file.
#
# What it does in the game:
#   - draws the tablet on the game screen, to the left of the phone
#   - puts a wallpaper picture (or, if there is none, a coloured, patterned
#     screen) behind the tablet frame, cut to the shape of the opening
#   - draws a status bar along the top of the screen (time, date, wifi, battery)
#   - adds a glass effect over the screen so it feels like a real display
#   - lets a key (see core_tablet.rpy, THE TEST KEY) show and hide it
#
# What the writer uses from here:
#   $ tablet_show()      puts the tablet on the screen
#   $ tablet_hide()      takes it off again
#
# Where its settings are:
#   size, position, pictures, background, test words, test key    core_tablet.rpy
# The pictures are in game/engine/tablet/images/.
#
# This file does not change any file of the phone.
##############################################################################

# The tablet's own battery, separate from the phone's. Saved with the game.
default tablet_battery = tablet_battery_start_level

init 2 python:

    # THE TABLET'S BATTERY.   $ set_tablet_battery(40)
    # It changes straight away, and stays until the story changes it again.
    def set_tablet_battery(level):
        store.tablet_battery = max(0, min(100, int(level)))
        renpy.restart_interaction()

    def tablet_show():
        renpy.show_screen("tablet_display")
        renpy.restart_interaction()

    def tablet_hide():
        renpy.hide_screen("tablet_display")
        renpy.restart_interaction()

    def tablet_toggle():
        if renpy.get_screen("tablet_display"):
            tablet_hide()
        else:
            tablet_show()

    # What fills the screen: a wallpaper picture if the writer named one (and the
    # file exists), otherwise the coloured pattern with the test words. A
    # wallpaper is placed at the top-left corner of the screen opening, so it
    # needs no position numbers. It should be exactly tablet_screen_w x
    # tablet_screen_h pixels.
    def tablet_screen_content():
        back = Solid(tablet_bg_color, xsize=tablet_screen_w, ysize=tablet_screen_h, xpos=tablet_screen_x, ypos=tablet_screen_y)
        wall = tablet_wallpaper_override if tablet_wallpaper_override is not None else tablet_wallpaper
        if wall and renpy.loadable(wall):
            return Fixed(back, Transform(wall, xpos=tablet_screen_x, ypos=tablet_screen_y, matrixcolor=SaturationMatrix(tablet_saturation) * ContrastMatrix(tablet_contrast) * BrightnessMatrix(tablet_brightness)), xysize=(tablet_picture_w, tablet_picture_h))
        pattern = Transform(Tile(Crop(tablet_pattern_crop, tablet_pattern), size=(tablet_screen_w, tablet_screen_h)), matrixcolor=TintMatrix(tablet_pattern_color), alpha=tablet_pattern_alpha, xpos=tablet_screen_x, ypos=tablet_screen_y)
        words = Text(tablet_test_text, size=tablet_test_text_size, color=tablet_test_text_color, xpos=tablet_screen_x + tablet_test_text_x, ypos=tablet_screen_y + tablet_test_text_y)
        return Fixed(back, pattern, words, xysize=(tablet_picture_w, tablet_picture_h))

    # The tablet's battery picture: the empty outline with a fill drawn on top.
    # The fill's width follows the level exactly, and it changes colour when low.
    def tablet_battery_picture(level):
        # These numbers describe the two battery pictures, not a choice for the
        # writer: where the fill sits inside the outline, and its size.
        bx, by, bw, bh = 3, 3, 33, 14
        w = max(6, int(round(bw * level / 100.0)))
        color = tablet_battery_low_color if level <= tablet_battery_low_level else tablet_battery_fill_color
        fill = Transform(Frame("engine/tablet/images/tablet_battery_fill.png", 3, 3, 3, 3, xsize=w, ysize=bh), matrixcolor=TintMatrix(color), xpos=bx, ypos=by)
        return Fixed("engine/tablet/images/tablet_battery_shell.png", fill, xysize=(44, 20))

    # Works out where the status bar pieces go, in game-screen pixels, so the
    # words and pictures are exactly the same size as on the phone. The time,
    # date are the phone's own, so the two always match. The battery is the tablet's own.
    def tablet_status_layout():
        z = tablet_width / float(tablet_picture_w)
        sx = tablet_x + tablet_screen_x * z
        sy = tablet_y + tablet_screen_y * z
        sw = tablet_screen_w * z
        h = tablet_pill_height
        top = int(round(sy + tablet_status_row_y - h / 2.0))
        cy = int(top + h // 2)

        tm = store.phone_time
        dt = store.phone_date
        pct = str(store.tablet_battery) + "%"
        tsz = tablet_status_text_size
        tw = measure_text(tm, font_status_clock, tsz)
        dw = measure_text(dt, font_status_clock, tsz)
        pw = measure_text(pct, font_battery_percent, tablet_percent_size)
        tw = tw[0] if tw else 40
        dw = dw[0] if dw else 90
        pw = pw[0] if pw else 28

        tx = int(round(sx + tablet_status_left_x))
        time_pill = (tx - tablet_pill_pad_x, top, tw + 2 * tablet_pill_pad_x, h)
        dx = time_pill[0] + time_pill[2] + tablet_pill_gap + tablet_pill_pad_x
        date_pill = (dx - tablet_pill_pad_x, top, dw + 2 * tablet_pill_pad_x, h)

        right_w = tablet_percent_dx + pw + tablet_right_pad_right + tablet_right_pad_left
        rx = int(round(sx + sw - tablet_status_right_inset - right_w))
        right_pill = (rx, top, right_w, h)
        x0 = rx + tablet_right_pad_left
        return {
            "cy": cy, "tx": tx, "dx": dx,
            "time_pill": time_pill, "date_pill": date_pill, "right_pill": right_pill,
            "wifi": (x0 + tablet_wifi_dx, top + tablet_wifi_y),
            "battery": (x0 + tablet_battery_dx, top + tablet_battery_y),
            "percent": (x0 + tablet_percent_dx, cy),
        }

    # The test key. It only exists when core_tablet.rpy gives it a name.
    if tablet_test_key:
        config.keymap["tablet_toggle"] = [tablet_test_key]
        config.underlay.append(renpy.Keymap(tablet_toggle=tablet_toggle))


# The tablet: the dark screen, then the background and the words (cut to the
# screen's shape), then the glass, then the status bar, then the frame on top. The whole picture is shrunk to
# tablet_width.
screen tablet_display():
    zorder tablet_zorder

    fixed:
        xysize (tablet_picture_w, tablet_picture_h)
        at Transform(zoom=tablet_width / float(tablet_picture_w), xpos=tablet_x, ypos=tablet_y)

        add "engine/tablet/images/tablet_screen.png"

        add AlphaMask(tablet_screen_content(), "engine/tablet/images/tablet_mask.png")

        # The glass: a soft shadow round the edges and a faint sheen, over the
        # screen and under the frame. tablet_glass = 0 turns it off.
        if tablet_glass > 0:
            add Transform("engine/tablet/images/tablet_glass.png", alpha=tablet_glass)

    # The status bar: the time and date pills, and the wifi, battery and
    # percentage pill. Drawn at normal size (not shrunk with the tablet), under
    # the frame, so the frame covers anything that reaches the rounded corners.
    if tablet_status_show:
        $ st = tablet_status_layout()
        use tablet_pill(st["time_pill"])
        use tablet_pill(st["date_pill"])
        use tablet_pill(st["right_pill"])
        text store.phone_time pos (st["tx"], st["cy"]) yanchor 0.5 size tablet_status_text_size color tablet_status_text_color font font_status_clock
        text store.phone_date pos (st["dx"], st["cy"]) yanchor 0.5 size tablet_status_text_size color tablet_status_text_color font font_status_clock
        add tablet_wifi_image pos st["wifi"]
        add tablet_battery_picture(tablet_battery) pos st["battery"]
        text (str(tablet_battery) + "%") pos st["percent"] yanchor 0.5 size tablet_percent_size color tablet_percent_color font font_battery_percent

    fixed:
        xysize (tablet_picture_w, tablet_picture_h)
        at Transform(zoom=tablet_width / float(tablet_picture_w), xpos=tablet_x, ypos=tablet_y)

        add "engine/tablet/images/tablet_frame.png"

# One dark pill. rect is (x, y, width, height) on the game screen.
screen tablet_pill(rect):
    $ px, py, pw, ph = rect
    fixed:
        xpos px
        ypos py
        xysize (pw, ph)
        add Frame(tablet_pill_fill_image, tablet_pill_corner, tablet_pill_corner, tablet_pill_corner, tablet_pill_corner) xsize pw ysize ph matrixcolor TintMatrix(tablet_pill_color) alpha tablet_pill_alpha
        if tablet_pill_edge_alpha > 0:
            add Frame(tablet_pill_edge_image, tablet_pill_corner, tablet_pill_corner, tablet_pill_corner, tablet_pill_corner) xsize pw ysize ph matrixcolor TintMatrix(tablet_pill_edge_color) alpha tablet_pill_edge_alpha
