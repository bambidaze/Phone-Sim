##############################################################################
# example_phone_calls.rpy - EXAMPLE 3: PHONE CALLS
# The guide: Phone_Calls_Writers_Guide.pdf
#
# Emma calls. If the player doesn't answer, she sends a message instead.
# Then the player calls Alex.
##############################################################################

label example_calls:
    call example_begin
    scene test_office
    show screen phone_homescreen
    $ wait(1)

    # 1. A CALL COMING IN. The answer is "answer", "decline" or "missed".
    $ result = incoming_call("emma")
    if result == "answer":
        jump example_calls_emma
    $ new_message("emma", "example_calls_emma_missed")

label example_calls_emma:
    $ play_call([
        them("Hey, you. Are you busy, or are you just pretending to be?"),
        me("Pretending. I've had the same spreadsheet open since nine. What's up?"),
        them("Nothing's up. I was making a coffee and I wanted to hear your voice, that's all."),
        think("All these years, and that still gets me."),
        choice([
            option("I miss you too. I'll be home by six.", label="Sweet", then=[
                them("Six. I'm holding you to that. I'll even cook."),
            ]),
            option("What are you wearing?", label="Cheeky", then=[
                them("Your old rugby shirt and one sock. I couldn't find the other one. Is that doing it for you?"),
                me("Honestly? Yes."),
            ]),
        ]),
        them("Go and do some work, <sam_nk>. Love you."),
    ])
    jump example_calls_out

label example_calls_emma_missed:
    $ current_contact = "emma"
    $ current_status = "online"
    $ play_chat([
        them("I just tried to ring you. Nothing's wrong, I only wanted to hear your voice."),
        me("Sorry, love, I couldn't pick up. I'll be home by six and you can hear it all evening."),
    ])
    jump example_calls_out

# 2. A CALL GOING OUT. The last two lines wait until the player makes the call.
label example_calls_out:
    if not renpy.get_screen("phone_homescreen"):
        show screen phone_homescreen
    $ queue_call("alex", "example_calls_alex")
label example_calls_wait:
    $ renpy.pause(hard=True)
    jump example_calls_wait

label example_calls_alex:
    $ play_call([
        them("You never ring me. Who's died?"),
        me("Nobody's died. I wanted to know if you fancied a pint after work."),
        them("You could have put that in a message. This is how our parents talk to each other."),
        me("So that's a yes?"),
        them("Obviously it's a yes. You're buying."),
    ])
    jump example_end
