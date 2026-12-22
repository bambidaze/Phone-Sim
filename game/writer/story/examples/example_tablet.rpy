##############################################################################
# example_tablet.rpy - EXAMPLE 6: THE TABLET
# The guide: Tablet_Writers_Guide.pdf
#
# The tablet slides in, plays a video, and slides out again. Then Emma sends a message.
##############################################################################

label example_tablet:
    call example_begin
    scene test_home
    show screen phone_homescreen
    $ wait(1)
    $ phone_think("<emma_nm> left a video on the tablet for me. Let's have a look, then.")

    $ tablet_swap_in()
    call tablet_video_play("writer/cast/emma/videos/day_01/landscape/goodnight_babe.webm", 12.5, [], fill_names("<sam_nm>"))

    # The tablet goes, the phone comes back, and Emma's message arrives on it.
    $ tablet_swap_out()
    $ new_message("emma", "example_tablet_emma")

label example_tablet_emma:
    $ current_contact = "emma"
    $ current_status = "online"
    $ play_chat([
        them("Hope this helps you have a good day, honey. :kiss:"),
    ])
    $ phone_think("A good day? I'll be thinking about that video until bedtime.")
    jump example_end
