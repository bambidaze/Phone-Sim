##############################################################################
# relief_tablet.rpy - THE RELIEF SCENE'S PILLS ON THE TABLET (engine)
#
# ENGINE FILE: don't edit. An engine update replaces the whole engine folder.
# Settings: writer/settings/writer_relief.rpy.
#
# The scene in relief.rpy can run on the tablet instead of the sideways phone
# (relief_device in writer_relief.rpy). The tablet's video player, the card and the swap
# with the phone are engine code (tablet_video.rpy). This file holds what belongs to this
# scene:
#
#   relief_dev          "tablet" while the scene is on the tablet, otherwise "phone"
#   relief_phone_up()   puts the upright phone's home screen up, unless the scene is on the tablet
#   relief_tab_pills    the scene's menus, as pills on the tablet's screen
##############################################################################

default relief_dev = "phone"


init python:
    # Puts the upright phone's home screen up, unless the scene is on the tablet.
    def relief_phone_up():
        if store.relief_dev != "tablet":
            renpy.show_screen("phone_homescreen")


# THE PILLS on the tablet: the same menus as the phone's, bigger, in columns.
screen relief_tab_pills(title, items, cols):
    zorder 300
    modal True
    $ look = reply_look()
    $ tx, ty, tw, th = tablet_rect()
    $ ncols = 3 if cols >= 2 else 1
    $ gap = 18
    $ pill_w = int(((520 if ncols == 1 else tw - 160) - (ncols - 1) * gap) / ncols)

    add Solid("#000000d6"):
        pos (tx, ty)
        xysize (tw, th)

    fixed:
        pos (tx, ty)
        xysize (tw, th)
        vbox:
            xalign 0.5
            ypos 90
            spacing 44
            text title:
                xalign 0.5
                xsize tw - 200
                text_align 0.5
                size 38
                color "#ffffff"
                font font_system
            vbox:
                xalign 0.5
                spacing gap
                for row in range(0, len(items), ncols):
                    hbox:
                        xalign 0.5
                        spacing gap
                        for label, value in items[row:row + ncols]:
                            button:
                                xsize pill_w
                                padding (reply_border_width, reply_border_width)
                                background reply_pill(look["border"], look["border_alpha"])
                                hover_background reply_pill(look["hborder"], look["hborder_alpha"])
                                action Return(value)
                                frame:
                                    xfill True
                                    padding (reply_button_pad_x + 8, 22)
                                    background reply_pill(look["body"], look["body_alpha"])
                                    hover_background reply_pill(look["hbody"], look["hbody_alpha"])
                                    text label:
                                        xalign 0.5
                                        text_align 0.5
                                        size 28
                                        color look["text"]
                                        hover_color look["hover_text"]
                                        font font_reply
