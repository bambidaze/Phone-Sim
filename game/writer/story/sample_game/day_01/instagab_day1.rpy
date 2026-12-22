##############################################################################
# instagab_day1.rpy - WHAT HAPPENS ON INSTAGAB ON DAY 1
#
# day_one.rpy calls these scenes, and "return" goes back there. The pages as they are
# when the game starts are in writer/cast/<id>/<id>_phone/ig_<id>.rpy.
# A copy-and-paste list of the insta_ lines is in writer/cast/ig_template.rpy.
##############################################################################

# 08:45  SAM: a comment, a thought, and a like that brings a private message.
label day1_sam_scrolls:

    # A comment for Emma. Two to choose from.
    $ insta_button("sam", "emma_ig_red", "Proud husband", "I still can't believe I got to walk in with you on my arm. :heart_eyes:", change={"emma_to_sam": 1})
    $ insta_reply("emma", "You didn't take your eyes off me all night. I noticed. :kiss:")
    $ insta_button("sam", "emma_ig_red", "Cheeky husband", "The dress was lovely. I helped with the zip. :smirk:", change={"emma_horny": 1})
    $ insta_reply("emma", "You did, and it took you three goes. :laughing:")
    $ insta_wait()

    # Cindy's comment is under Tom's picture. The thought comes when he goes to write one.
    $ insta_thought("sam", "tom_ig_2", "'Me', with a kiss? <tom_nm>'s got an admirer. Who's <cindy_nm>?")
    $ insta_wait()

    # He likes Tammy's sofa, and she notices (tammy_day1.rpy).
    $ insta_when_liked("sam", "tammy_2", "day1_tammy_dm_sam", "Caught you :smirk:")
    $ insta_wait(like="tammy_2")
    return


# 11:30  SAM: Cindy's page. The player looks, then decides.
label day1_sam_meets_cindy:
    $ insta_open("cindy")
    $ phone_think("So this is <cindy_nm>. No wonder he forgot what he'd come for.")
    $ insta_browse("Done looking", hint="Have a look at <cindy_nm>'s page. Tap \"Done looking\" when you've finished.")

    # Followed her already, while looking? Then there is nothing to ask.
    show screen phone_homescreen
    if not insta_follows("sam", "cindy"):
        $ pick = phone_choice([
            ("Follow her", "follow"),
            ("Not today", "no"),
        ])
        if pick == "no":
            $ remember_choice("day1_cindy", "no")
            $ phone_think("She looks lovely. But I'd rather say hello in person than turn up on her phone.")
            return
        $ insta_open("cindy")
        $ insta_wait(follow="cindy")

    # She follows him back, and he says hello (cindy_day1.rpy).
    $ wait(1)
    $ insta_follow("cindy", "sam")
    $ wait(2)
    $ phone_think("That was quick. I should say hello, so she knows who I am.")
    $ insta_open("messages")
    call day1_cindy_sam
    $ insta_close()
    if remembered_choice_is("day1_cindy", "cheeky"):
        $ phone_think("She's quick. <tom_nm>'s going to have his hands full with that one.")
    else:
        $ phone_think("What a sweet girl. <tom_nm>'s done well for himself.")
    return


# 12:20  EMMA: a comment for Tammy, and a like for Babs.
label day1_emma_scrolls:
    $ insta_button("emma", "tammy_2", "The sofa or you?", "Soft and inviting. Are we talking about the sofa, or you? :laughing:")
    $ insta_reply("tammy", "Both. But only one of us comes with wine. :wink:")
    $ insta_reply("barbara", "I'll take the one with the wine, please!")
    $ insta_button("emma", "tammy_2", "I chose that", "I helped you choose that sofa. I want my name in the credits. :smirk:")
    $ insta_reply("tammy", "Fine. Sofa by <emma_nk>. Everything on it, model's own. :fire:")
    $ insta_wait()
    return


# 13:15  EMMA: she follows Cindy, Cindy follows her, and they talk (cindy_day1.rpy).
label day1_emma_meets_cindy:
    $ insta_open("cindy")
    $ insta_wait(follow="cindy")
    $ wait(1)
    $ insta_follow("cindy", "emma")
    $ phone_think("Look at that hair! And that jumper. Oh, I'm going to like her.")
    $ insta_open("messages")
    call day1_cindy_emma
    $ insta_close()
    $ phone_think("Twelve handbags. If he lets that one go, I'm keeping her.")
    return
