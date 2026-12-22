##############################################################################
# example_whatshup.rpy - EXAMPLE 1: WHATSHUP
# The guide: WhatsHup_Writers_Guide.pdf
#
# A message arrives, then the chat: replies to pick, a thought, a picture and a video.
# After it, a group chat.
##############################################################################

label example_whatshup:
    call example_begin
    scene test_office
    show screen phone_homescreen
    $ wait(1)

    # The banner. The game waits here until the player opens the message.
    $ new_message("emma", "example_whatshup_emma")

label example_whatshup_emma:
    $ current_contact = "emma"
    $ current_status = "online"
    $ play_chat([
        them("Morning, handsome. You left without a kiss. :sad:"),
        me("You looked so comfy, I didn't want to wake you."),
        them("Next time, wake me. I like being kissed awake."),
        think("Noted. Very much noted."),

        # Two replies to pick from. Both carry on with the same chat below.
        choice([
            option("I'll make it up to you tonight. I promise.", label="Sweet", value="sweet", then=[
                them("I'll hold you to that. I'm thinking wine, music, and you doing the cooking. :heart:"),
            ]),
            option("How many kisses do I owe you now?", label="Cheeky", value="cheeky", then=[
                them("Ten. And it goes up by one every hour, so don't be late. :smirk:"),
            ]),
        ], remember="example_kiss"),

        me("What are you up to today?"),
        them("Not a lot. I haven't even made it out of bed yet. See?"),
        them_pic("emma_1", "Good morning from me. :kiss:"),
        me("Wow. And I'm sitting here looking at <alex_nm>. :crying:"),
        them("Poor you! Okay, here's a little video to cheer you up."),

        # A new player may not know it's a video, so a grey line tells them to tap it.
        notice("Tap the picture below to play the video"),
        them_video("emma_goodnight", caption="Press play. Miss me yet? :wink:"),
        me("I missed you before I got to the car."),
        them("Good answer. Now go and do some work, and hurry home. :heart:"),
    ])

    # The story can look back at what the player picked.
    if remembered_choice_is("example_kiss", "cheeky"):
        $ phone_think("Ten kisses, and one more every hour. I might stay late on purpose.")
    else:
        $ phone_think("Wine, music, and I'm cooking. I'd better buy something nice on the way home.")

    $ new_message("office", "example_whatshup_group")

# A group chat: person() says who is talking, and group=True goes at the end.
label example_whatshup_group:
    $ current_contact = "office"
    $ current_status = "online"
    $ play_chat([
        notice("<megan_nm> has joined the chat"),
        person("alex", "Everybody say hello to <megan_nm>, who starts today and has no idea what she's let herself in for."),
        person("megan", "Hello! I've been here an hour and I'm already lost. Is the kitchen on this floor, or was that a cupboard?"),
        me("That was a cupboard. Give me two minutes and I'll show you where the good coffee is hidden."),
        person("megan", "My hero. :blush:"),
    ], group=True)
    jump example_end
