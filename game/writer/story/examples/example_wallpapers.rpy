##############################################################################
# example_wallpapers.rpy - EXAMPLE 4: WALLPAPERS AND THE GALLERY
# The guide: Wallpapers_and_Gallery_Writers_Guide.pdf
#
# Tammy sends two pictures. They go into the Gallery by themselves. The first can be
# a wallpaper, because it has a partner in picture_wallpapers (writer/settings/phone.rpy).
# The second has no partner, so it has no wallpaper button.
##############################################################################

label example_wallpapers:
    call example_begin
    scene test_home
    show screen phone_homescreen
    $ wait(1)
    $ new_message("tammy", "example_wallpapers_tammy")

label example_wallpapers_tammy:
    $ current_contact = "tammy"
    $ current_status = "online"
    $ play_chat([
        them("Quick favour, <sam_nk>. I need a man's opinion, and you're the only one I know who'll answer before lunch."),
        me("I'm flattered. I think. What am I looking at?"),
        them_pic("tammy_1", "New profile picture, option one."),
        them_pic("tammy_3", "Option two. Be honest."),
        me("The first one. You look like you own the building."),
        them("Good answer. Put it on your phone, then you can look at me every time you check the time. :laughing:"),
        think("She's joking. She's probably joking."),
    ])

    # A hint in steps: the next one shows when the player reaches that screen.
    show screen phone_homescreen
    $ set_free_roam_hint([
        hint_step("Open the Gallery.", screen="gallery"),
        hint_step("Tap the picture of <tammy_nm> on the steps.", screen="image_preview"),
        hint_step("Tap \"Set as home wallpaper\"."),
    ])

# Waits until the wallpaper has changed.
label example_wallpapers_wait:
    $ wait(0.5)
    if phone_home_wallpaper == home_wallpaper_start:
        jump example_wallpapers_wait
    $ set_free_roam_hint("Go back to the home screen to see it.")

label example_wallpapers_home:
    $ wait(0.5)
    if not renpy.get_screen("phone_homescreen"):
        jump example_wallpapers_home
    $ phone_think("It's only a picture. It's a very good picture.")
    jump example_end
