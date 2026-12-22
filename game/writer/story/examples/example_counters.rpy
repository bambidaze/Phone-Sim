##############################################################################
# example_counters.rpy - EXAMPLE 8: COUNTERS
# The guide: Counters_Writers_Guide.pdf
#
# A counter is a number the story moves up and down. Here a reply, a like, a comment,
# a picture and a decision each move one, and Emma's last message depends on the result.
# Keep the changes small: 1 at a time, so a counter builds up slowly.
# The counters are made in writer/settings/writer_counters.rpy.
##############################################################################

label example_counters:
    call example_begin
    scene test_office
    # Her pictures are only in his feed if he follows her.
    $ insta_follow("sam", "emma")
    show screen example_counter_board
    show screen phone_homescreen
    $ wait(1)

    # 1. A REPLY moves a counter: change= in the option.
    $ new_message("emma", "example_counters_emma")

label example_counters_emma:
    $ current_contact = "emma"
    $ current_status = "online"
    $ play_chat([
        them("I had my hair done this morning. Two hours in that chair. You haven't said a word about it."),
        choice([
            option("I noticed. I was saving it for when I could say it properly. You look incredible.", label="Kind: +1", change={"emma_to_sam": 1}, then=[
                them("Oh. Well, that's annoyingly lovely. You're forgiven. :blush:"),
            ]),
            option("Did you? What did you have done?", label="Honest: -1", change={"emma_to_sam": -1}, then=[
                them("Wow. Okay. Six inches, <sam_nm>. They cut off six inches."),
            ]),
        ]),
    ])

    # 2. A LIKE moves a counter, and brings a private message.
    $ insta_when_liked("sam", "tammy_2", "example_counters_tammy", "Caught you :smirk:", change={"tammy_to_sam": 1})
    $ insta_wait(like="tammy_2")

    # 3. A COMMENT moves a counter: change= in the button.
    $ insta_button("sam", "emma_ig_red", "Beautiful: +1", "I still can't believe I got to walk in with you on my arm. :heart_eyes:", change={"emma_to_sam": 1})
    $ insta_reply("emma", "You didn't take your eyes off me all night. I noticed. :kiss:")
    $ insta_wait()

    # 4. THE PLAYER'S OWN PICTURE. change_counter moves a counter at any point in the story.
    $ phone_think("Everybody else puts pictures up. What about that one from the beach?")
    $ insta_caption("Beach", "Six months of 6am alarms. The beach was the bonus. :fire:")
    $ insta_my_post("sam", "sam_1")
    $ wait(2)
    $ insta_like("emma", "sam_1")
    $ change_counter("emma_to_sam", 1)
    $ wait(1)
    $ insta_like("tammy", "sam_1")
    $ change_counter("tammy_to_sam", 1)
    $ insta_dm("emma", "example_counters_emma_abs", "Excuse me, husband :heart_eyes:")
    $ insta_dm("tammy", "example_counters_tammy_abs", "Okay, WOW :fire:")
    $ insta_wait()

    # 5. A DECISION moves two counters: the change goes at the end of the line.
    $ phone_think("A drink with <tammy_nm> after work. Just the two of us.")
    $ pick = phone_choice([
        ("Go for the drink", "go", {"tammy_to_sam": 1, "sam_loyalty": -1}),
        ("Go home to <emma_nm>", "home", {"emma_to_sam": 1, "sam_loyalty": 1}),
    ], remember="example_drink")

    # 6. ONE CHOICE LEADS TO ANOTHER, and the story reads the counters.
    if pick == "go":
        $ new_message("emma", "example_counters_drink")
    else:
        $ new_message("emma", "example_counters_home")

label example_counters_tammy:
    $ insta_chat("tammy", [
        them("That was quick. I only put that picture up so somebody would tell me about the sofa. :laughing:"),
        me("It's a very nice sofa."),
        them("Isn't it? Very soft. Very inviting. You should put something up yourself one day, <sam_nm>. Your page is a desert."),
    ])

label example_counters_emma_abs:
    $ insta_chat("emma", [
        them("I'm sitting here with my coffee going cold because my husband has just put THAT on the internet. :heart_eyes:"),
        me("Too much? I can take it down."),
        them("Don't you dare. I watched you drag yourself out of bed at six every morning for that. I'm so proud of you, <sam_nk>."),
        them("But the real thing comes home to me. :kiss:"),
    ])

label example_counters_tammy_abs:
    $ insta_chat("tammy", [
        them("Okay, who gave you permission to look like that? I'm at work, <sam_nm>. I've read the same email four times. :fire:"),
        me("It's only a beach photo."),
        them("It's only a beach photo, he says. I've zoomed in twice, and I'm not even sorry. :smirk:"),
        them("I'm going to need a cold shower and a very long lunch break. Tell your wife she's a lucky woman, before I say something I shouldn't."),
        them("Or come for a drink after work, and I'll say it anyway. :wink:"),
    ])

# Sam said yes to the drink: the truth wins the loyalty point back, the lie loses another.
label example_counters_drink:
    $ current_contact = "emma"
    $ current_status = "online"
    $ play_chat([
        them("What time will you be home?"),
        choice([
            option("A little bit late, love. <tammy_nm>'s asked me for a quick drink after work. Just the one, and then I'm all yours.", label="Tell the truth: +1", value="truth", change={"sam_loyalty": 1}, then=[
                them("Just the one? With <tammy_nm>? Good luck with that. :laughing: Thank you for telling me, though. Give her a hug from me, and don't let her order the shots."),
            ]),
            option("I'm going to be a little bit late tonight, love. A meeting's come up after work, and I can't get out of it.", label="Lie: -1", value="lie", change={"sam_loyalty": -1}, then=[
                if_counter("emma_to_sam", at_least=62,
                    then=[ them("Oh, poor you. I've opened the nice wine, so I'll save you a glass. Don't let them keep you too long. :kiss:") ],
                    otherwise=[ them("Another one? Fine. Your dinner's in the oven. I'm going to have a bath.") ]),
            ]),
        ], remember="example_told_emma"),
    ])
    if remembered_choice_is("example_told_emma", "truth"):
        $ phone_think("That was easy. Why did I even think about not telling her?")
    else:
        $ phone_think("A meeting. With one woman, in a bar, about a sofa. She didn't even question it, and that's the worst part.")
    jump example_end

# Sam is going straight home.
label example_counters_home:
    $ current_contact = "emma"
    $ current_status = "online"
    $ play_chat([
        them("What time will you be home?"),
        me("I'm just leaving the office now."),
        if_counter("emma_to_sam", at_least=62,
            then=[ them("Good. I've opened the nice wine, and I'm wearing the dress you like. :kiss:") ],
            otherwise=[ them("Your dinner's in the oven. I'm going to have a bath.") ]),
    ])
    $ phone_think("Straight home. Nothing to hide, and somebody to hurry back to.")
    jump example_end

# EXAMPLE ONLY: shows the three counters, so you can watch them move.
screen example_counter_board():
    zorder 200
    frame:
        pos (60, 330)
        padding (28, 22)
        background "#10141ae6"
        vbox:
            spacing 10
            text "COUNTERS" size 26 color "#7fd8b4"
            for ident, words, start in [
                    ("emma_to_sam", "Emma's love for Sam", 60),
                    ("tammy_to_sam", "Tammy's interest in Sam", 10),
                    ("sam_loyalty", "Sam's loyalty to Emma", 85)]:
                $ now = get_counter(ident)
                $ moved = now - start
                hbox:
                    text words size 26 color "#ffffff" min_width 390
                    text "[now]" size 26 color "#ffffff" min_width 60
                    if moved:
                        text "[moved:+d]" size 26 color ("#5fd38a" if moved > 0 else "#ff7b7b") min_width 60
                    else:
                        null width 60
