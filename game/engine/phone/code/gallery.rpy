##############################################################################
# gallery.rpy - THE GALLERY AND THE WALLPAPERS SCREEN (engine)
#
# ENGINE FILE: don't edit. An engine update replaces the whole engine folder.
# Settings: writer/settings/ (yours) and engine/phone/settings/ (standard values).
#
# A writer never needs to open this file.
#
# What it does in the game:
#   - the Gallery: every picture and video the player has seen in a chat,
#     newest first. Tapping one opens it big (image_viewer.rpy). Nothing needs
#     writing: a picture is added by itself the moment a chat shows it.
#   - the Wallpapers screen, opened from the Gallery: the player picks the
#     home screen wallpaper
#
# Where its settings are:
#   the Gallery and Wallpapers screens   core_gallery_and_video.rpy
#   the list of wallpapers               writer/settings/phone.rpy
##############################################################################

# Everything collected so far, oldest first. This is saved with the game.
default gallery_items = []

# The wallpaper the home screen shows: a short name from the wallpaper lists in
# core_phone.rpy (section WALLPAPERS). It is saved with the game.
default phone_home_wallpaper = phones[phone_first].get("home") or home_wallpaper_start   # the player's phone file sets it (game/writer/cast/<id>/)

init python:

    # What identifies an item: its video file, or its picture.
    def gallery_key(item):
        return item.get("video") or item.get("image")

    # Adds a chat message's picture or video to the gallery. A picture that is
    # already there is not added twice.
    def gallery_add(msg):
        key = gallery_key(msg)
        if not key:
            return
        for item in store.gallery_items:
            if gallery_key(item) == key:
                return

        # Who sent it: "them" means the contact whose chat is open.
        sender = msg.get("from", "")
        if sender == "them" or not sender:
            who = store.current_contact
        else:
            who = sender

        item = {
            "image": msg.get("image"),
            "video": msg.get("video"),
            "thumb": msg.get("thumb"),
            "length": msg.get("length"),
            "who": who,
        }
        store.gallery_items.append(item)

        # A picture in a shared chat (Sam and Emma) is in both their galleries.
        other = store.current_contact
        if store.chat_app == "whatshup" and shared_chat_key(store.phone_owner_now, other):
            gallery_add_to_other(other, item)

    # Puts a gallery item on another person's phone while it is put away.
    def gallery_add_to_other(owner, item):
        stash = dict(store.phone_stash)
        kept = dict(stash.get(owner) or {})
        items = list(kept.get("gallery_items") or [])
        key = gallery_key(item)
        for old in items:
            if gallery_key(old) == key:
                return
        items.append(dict(item))
        kept["gallery_items"] = items
        stash[owner] = kept
        store.phone_stash = stash

    # The name on a tile's tag.
    def gallery_name(who):
        if not who:
            return ""
        return contact_display(who)

    # The room kept free on the right of a grid for the scroll handle: the
    # handle's width plus its gap from the edge (core_phone.rpy, section
    # SCROLL HANDLE).
    def grid_gutter():
        return scrollbar_handle_width + scrollbar_handle_inset

    # How tall a grid of tiles is, in pixels: used to know whether it is taller
    # than its window (then the scroll handle shows).
    def grid_content_height(count, columns, tile_h, gap):
        rows = (count + columns - 1) // columns
        if rows <= 0:
            return 0
        return rows * tile_h + (rows - 1) * gap

    # ----- wallpapers -----

    # The wallpaper file for a short name, or None if there isn't one.
    def wallpaper_file(name):
        for n, picture, wallpaper in system_wallpapers:
            if n == name:
                return wallpaper
        return picture_wallpapers.get(name)

    # The short name of a chat picture's wallpaper, or None if that picture has
    # no wallpaper.
    def wallpaper_name_for(img):
        try:
            if img in picture_wallpapers:
                return img
        except TypeError:
            pass
        return None

    # Everything the player can choose from, as (short name, picture, wallpaper).
    # First the system wallpapers, then the wallpapers of the pictures the
    # player has collected so far.
    def wallpaper_choices():
        choices = []
        for n, picture, wallpaper in system_wallpapers:
            choices.append((n, picture, wallpaper))
        for item in store.gallery_items:
            n = wallpaper_name_for(item.get("image"))
            if n and n not in [c[0] for c in choices]:
                choices.append((n, item.get("image"), picture_wallpapers[n]))
        return choices

    # Makes this the home screen wallpaper. It shows the next time the player
    # looks at the home screen.
    def set_home_wallpaper(name):
        store.phone_home_wallpaper = name
        renpy.restart_interaction()

# One square tile. Tapping it opens the picture or video in the viewer.
# The whole picture is shown, shrunk to fit inside the square and centred.
# Any spare room shows the tile colour (gallery_tile_color).
screen gallery_tile(item, tile):
    $ is_video = bool(item.get("video"))
    $ shown = item.get("thumb") if is_video else item.get("image")
    button:
        xysize (tile, tile)
        padding (0, 0)
        background Solid(gallery_tile_color)
        action Show("image_preview", img=item.get("image"), video=item.get("video"), length=item.get("length"))
        fixed:
            xysize (tile, tile)
            clipping True
            if shown:
                # "contain" keeps the whole picture. (Use "cover" to fill the
                # square and cut off the edges instead.)
                add shown:
                    xysize (tile, tile)
                    fit "contain"
                    align (0.5, 0.5)
            if is_video:
                text "▶":
                    align (0.5, 0.5)
                    size gallery_play_size
                    color "#ffffff"
                    font "DejaVuSans.ttf"
                    outlines [(2, "#000000aa", 0, 0)]
            if gallery_show_names and item.get("who"):
                text gallery_name(item.get("who")):
                    xpos 4
                    yalign 1.0
                    yoffset -3
                    size gallery_name_size
                    color gallery_name_color
                    font font_chat
                    outlines [(1, "#000000", 0, 0)]

# The gallery. The background, frame and « button are the shared pieces from
# phone_screens.rpy. The title bar is title_banner (phone_screens.rpy).
screen gallery():
    modal True
    zorder 10
    use phone_backdrop

    # Stops the mouse wheel from rolling the game back while the gallery is
    # open. These sit underneath the scrolling window, so the window gets the
    # wheel first. (Same as the messages list.)
    key "mousedown_4" action NullAction()
    key "mousedown_5" action NullAction()

    # Newest first. The tile size works itself out from the settings.
    $ items = list(reversed(gallery_items))
    $ gutter = grid_gutter()
    $ tile = (gallery_width - gutter - gallery_gap * (gallery_columns - 1)) // gallery_columns

    use title_banner(chat_clean(gallery_title), str(len(items)) + " " + chat_clean(gallery_found_text), chat_clean(wallpapers_button_text), [Hide("gallery"), Show("wallpapers")])

    if not items:
        fixed:
            xalign 1.0
            xoffset chat_xoffset
            ypos gallery_top
            xysize (gallery_width, gallery_height)
            text chat_clean(gallery_empty_text):
                align (0.5, 0.5)
                size gallery_empty_size
                color system_line_color
                font font_system
    else:
        viewport:
            id "gallery_vp"
            xalign 1.0
            xoffset (chat_xoffset - gutter)
            ypos gallery_top
            xsize (gallery_width - gutter)
            ysize gallery_height
            mousewheel True
            vbox:
                spacing gallery_gap
                for start in range(0, len(items), gallery_columns):
                    hbox:
                        spacing gallery_gap
                        for item in items[start:start + gallery_columns]:
                            use gallery_tile(item, tile)

        # The scroll handle. Click and drag it. It only shows when the tiles
        # are taller than the window.
        use scroll_handle("gallery_vp", grid_content_height(len(items), gallery_columns, tile, gallery_gap) > gallery_height, gallery_top, gallery_height)

    use phone_back_button([Hide("gallery"), Show("phone_homescreen")])


# One wallpaper tile. It shows the part of the wallpaper that fits the phone's
# screen. The wallpaper in use has an outline and a tick. Tapping a tile opens
# its picture in the viewer, with the "Set as home wallpaper" button.
screen wallpaper_tile(choice, tile_w, tile_h):
    $ wp_name, wp_picture, wp_file = choice
    $ in_use = (wp_name == phone_home_wallpaper)
    $ ring = wallpaper_ring_width if in_use else 0
    button:
        xysize (tile_w, tile_h)
        padding (ring, ring)
        background Solid(wallpaper_ring_color if in_use else gallery_tile_color)
        action Show("image_preview", img=wp_picture, wallpaper=wp_name)
        fixed:
            xysize (tile_w - 2 * ring, tile_h - 2 * ring)
            clipping True
            add im.Crop(wp_file, wallpaper_screen_crop):
                xysize (tile_w - 2 * ring, tile_h - 2 * ring)
                fit "fill"
            if in_use:
                add wallpaper_tick_image:
                    xalign 1.0
                    yalign 1.0
                    xoffset -8
                    yoffset -8

# The Wallpapers screen. The title bar, grid and scroll handle work like the
# Gallery's. The « button goes back to the Gallery.
screen wallpapers():
    modal True
    zorder 10
    use phone_backdrop

    key "mousedown_4" action NullAction()
    key "mousedown_5" action NullAction()

    $ choices = wallpaper_choices()
    $ gutter = grid_gutter()
    $ tile_w = (gallery_width - gutter - gallery_gap * (gallery_columns - 1)) // gallery_columns
    $ tile_h = int(tile_w * wallpaper_tile_ratio)

    use title_banner(chat_clean(wallpapers_title), str(len(choices)) + " " + chat_clean(gallery_found_text), chat_clean(gallery_button_text), [Hide("wallpapers"), Show("gallery")])

    viewport:
        id "wallpaper_vp"
        xalign 1.0
        xoffset (chat_xoffset - gutter)
        ypos gallery_top
        xsize (gallery_width - gutter)
        ysize gallery_height
        mousewheel True
        vbox:
            spacing gallery_gap
            for start in range(0, len(choices), gallery_columns):
                hbox:
                    spacing gallery_gap
                    for choice in choices[start:start + gallery_columns]:
                        use wallpaper_tile(choice, tile_w, tile_h)

    use scroll_handle("wallpaper_vp", grid_content_height(len(choices), gallery_columns, tile_h, gallery_gap) > gallery_height, gallery_top, gallery_height)

    use phone_back_button([Hide("wallpapers"), Show("gallery")])