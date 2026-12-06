##############################################################################
# emma_phone_day1.rpy - DAY 1, ABOUT 12:10: EMMA FORGETS HER PHONE
#
# Part of Day 1: day_one.rpy jumps here after the lunch thoughts, and both
# endings go back to d1_after_emma_phone in day_one.rpy (the day moves on to 14:00).
#
# WHAT HAPPENS
#   1. Something buzzes on the kitchen counter: Emma left her phone behind.
#   2. Sam texts Tammy (his first chat with her; the name question is asked here).
#   3. Sam picks her phone up. On HER lock screen: Unlock it, or Put it back?
#      (sam_corruption +1, or sam_loyalty +1). Putting it back ends the scene:
#      Emma comes back for it.
#   4. Sam types in her code (her birthday). Unlocking it: sam_snooping +1.
#   5. Tammy messages Emma's phone, knowing Sam has it: "BUSTED." He can
#      ignore it, or admit it and owe her a drink (tammy_to_sam +2).
#   6. Sam looks around freely. Clyde's unread InstaGab DM is waiting.
#   7. If Sam opens it: his thoughts on their Friday chat, a long look at Clyde's
#      two pictures, then "might be fun to mess with this arsehole". He answers
#      AS EMMA (five pills). Playing along leads to more pills: he can cool it at
#      once, chill it after one tease, or keep going until he realises what he is
#      doing (and, if his interest in men is 12 or more, admit it once more).
#   8. A car door: delete what he sent, or leave it.
#   9. If he played along, at the end of the DM: "Was that fun, or did I hate
#      it?" (two "think" pills). It is only remembered (sam_clyde_felt), with a
#      small nudge to his interest. Later scenes can check it; it opens nothing
#      by itself.
# Every choice is a pill on the phone: on Emma's lock screen, or inside a chat.
# Pills that send nothing (silent=True) are Sam's own decisions, not messages.
#
# WHAT THE STORY REMEMBERS (later days can ask)
#   remembered_choice_is("emma_phone_pickup", "unlock")      or "leave"
#   remembered_choice_is("emma_clyde_reply", "encouraging")  or "dismissive",
#                       "neutral", "husband", "nothing"
#   remembered_choice_is("emma_clyde_play", "tease")         or "cool" (first round)
#   remembered_choice_is("emma_clyde_play2", "keep")         or "chill" (second round)
#   remembered_choice_is("emma_clyde_sext_round1", "admit")  or "stop"
#   remembered_choice_is("emma_clyde_cover_up", "deleted")   or "kept"
#   remembered_choice_is("sam_clyde_felt", "fun")            or "hated"
#   read_by_someone_else("emma", "clyde")    Sam opened Clyde's DM before Emma did
#   remembered_choice_is("tammy_busted_sam", "admit")       or "ignore" (Sam owes Tammy a drink)
#   read_by_someone_else("emma", "tammy")    the same for Tammy's message
##############################################################################


# True once Sam has opened Clyde's DM, so its scores only count once.
default emma_clyde_dm_scored = False


# 12:10. The buzz on the counter, and Sam texts Tammy.
label d1_emma_phone_start:
    $ time_lapse(hour=12, minute=10, day=game_day, month=game_month)
    show screen phone_homescreen
    $ phone_think("Something's buzzing on the kitchen counter. That's not my phone...")
    $ phone_think("<emma_nm>'s phone. She's gone off to <tammy_nm>'s without it. Again.")
    $ phone_think("I'll let <tammy_nm> know.")
    $ start_message("tammy", "d1_sam_texts_tammy")


# Sam's first chat with Tammy. It ends by jumping to d1_emma_phone_pickup.
label d1_sam_texts_tammy:
    $ current_contact = "tammy"
    $ current_status = "online"
    $ play_chat([
        me("Hey <tammy_nk>, is <emma_nm> with you? She left her phone on the kitchen counter."),
        them("Ha! She just pulled up outside mine. Hang on."),
        them("She's mortified :laughing: She says she'll swing back for it after we grab a coffee. Half an hour, tops."),
        me("No rush. I'll keep it safe."),
        them("Don't you go reading her messages now :smirk:"),
        think("As if I would."),
    ])
    jump d1_emma_phone_pickup


# Sam picks up Emma's phone. On her lock screen: Unlock it, or Put it back?
label d1_emma_phone_pickup:
    $ phone_think("Half an hour. And her phone just sitting there on the counter.")
    $ phone_think("She's been glued to it lately. Smiling at it. Turning it face down when I walk in.")
    $ borrow_phone("emma")
    $ phone_think("No. That's her business. We don't do that. We've never done that.")
    $ phone_think("...But what if there's something I should know?")
    $ emma_pickup = phone_choice([
        ("Unlock it", "unlock", {"sam_corruption": 1, "sam_loyalty": -1}),
        ("Put it back", "leave", {"sam_loyalty": 1}),
    ], remember="emma_phone_pickup")
    if emma_pickup == "leave":
        $ put_phone_down()
        jump d1_emma_phone_left
    $ phone_think("Just a quick look. She'd never know.")
    $ phone_think("She still uses her birthday for everything.")
    $ unlock_phone("emma")
    $ change_counter("sam_snooping", 1, why="unlocked Emma's phone")
    $ phone_think("I'm in. And there's no taking that back.")
    $ phone_think("Twelve years, and I've just broken into my wife's phone. If she did this to me, I'd call it a betrayal.")
    $ phone_think("So what does that make me?")
    # Tammy knows exactly what Sam is doing. The message waits in Emma's chats.
    $ new_message("tammy", "d1_tammy_to_emma_phone", wait=False)
    jump d1_emma_phone_browse


# Sam left the phone alone.
label d1_emma_phone_left:
    $ phone_think("No. I trust her. That's the whole point of being married.")
    $ time_lapse_by(25)
    $ phone_think("A car door outside. <emma_nm> rushes in, grabs her phone off the counter and kisses my cheek.")
    $ phone_think("'You're a lifesaver, babe!' And she's gone again.")
    $ phone_think("Whatever's on that phone, it's hers. I can live with that.")
    # Back to Day 1 (day_one.rpy): the day moves on to 14:00.
    jump d1_after_emma_phone


# Sam looks around Emma's phone. Opening Tammy's message or Clyde's DM plays it,
# and Tammy's comes back here when it ends.
label d1_emma_phone_browse:
    $ browse_phone("Put the phone down", hint=[
        hint_step("Look around <emma_nm>'s phone: her chats, her gallery, her InstaGab."),
    ])
    jump d1_emma_phone_end


# Tammy's message on Emma's phone. She knows exactly what Sam is up to, and she
# teases him for it. Sam can pretend he never saw it, or own up (from Emma's phone).
# Names: Tammy uses <sam_nm> normally, and <sam_nk> only when she flirts or is drunk.
label d1_tammy_to_emma_phone:
    $ current_contact = "tammy"
    $ current_status = "online"
    $ play_chat([
        them("BUSTED. :smirk:"),
        them("I knew you couldn't resist it. You owe me a drink for my silence, <sam_nm>."),
        think("How does she always know?"),
        choice([
            option("Ignore it.", label="Ignore it", value="ignore", silent=True, then=[
                think("I'll pretend I never saw it."),
                think("Except it says read now. She'll know. Brilliant."),
            ]),
            option("Yeah, OK, a drink it is. Please don't tell <emma_nm>, <tammy_nk>. She'll be pissed.",
                   label="Admit it", value="admit",
                   change={"tammy_to_sam": 2, "sam_corruption": 1}, then=[
                them("My silence can be bought for a Black Russian or two, <sam_nk>. :wink:"),
                think("<sam_nk>. She only calls me that when she's had a few. Or when she's flirting."),
                think("And it's barely past noon."),
            ]),
        ], remember="tammy_busted_sam"),
    ])
    jump d1_emma_phone_browse


# Clyde's morning DM on Emma's InstaGab (unread_dm in phone_emma.rpy). Sam reads
# their Friday chat, looks at his pictures, then answers AS EMMA. A car door ends it.
label d1_emma_clyde_dm:
    $ current_contact = "clyde"
    $ current_status = "online"
    # Opening the DM (counted once): he sees his wife flirting, and stares at Clyde's body.
    if not emma_clyde_dm_scored:
        $ emma_clyde_dm_scored = True
        $ change_counter("sam_jealousy", 2, why="read Clyde flirting with Emma")
        $ change_counter("sam_same_sex_interest", 1, why="couldn't stop looking at Clyde's pictures")
        $ change_counter("sam_dominance", -1, why="'he's built like that, and I'm not'")
    # The car door, after any reply that was sent: delete it, or leave it for her to find.
    $ clyde_cover_up = [
        think("A car door slams outside. They're back!"),
        choice([
            option("Delete it.", label="Delete it", value="deleted", silent=True,
                   change={"sam_corruption": 1}, then=[
                delete_mine(),
                think("Gone. She'll never know... unless he brings it up."),
            ]),
            option("Leave it.", label="Leave it", value="kept", silent=True, then=[
                think("Let her find it. Let's see what she says."),
            ]),
        ], remember="emma_clyde_cover_up"),
    ]
    # Only after playing along: how did that feel? Pills that send nothing. It is
    # only remembered (and nudges his interest a little): later scenes can check
    # sam_clyde_felt. It opens nothing by itself.
    $ clyde_felt = [
        think("My heart's still going. I just flirted with a man. As my wife."),
        think("Was that fun? Or did I hate every second of it?"),
        choice([
            option("That was... fun.", label="That was fun", value="fun", silent=True,
                   change={"sam_same_sex_interest": 2, "sam_horny": 1}, then=[
                think("Fun. God help me, it was fun. I'm not thinking about why."),
            ]),
            option("I hated it.", label="I hated it", value="hated", silent=True,
                   change={"sam_same_sex_interest": -1}, then=[
                think("Never again. I don't even know what got into me."),
            ]),
        ], remember="sam_clyde_felt"),
    ]
    $ play_chat([
        # Their Friday chat is already on the screen, above his new message.
        think("Who the hell is <clyde_nm>?"),
        think("Friday night. Friday... I was asleep downstairs in front of that whale documentary."),
        think("'Lying in bed scrolling while my husband falls asleep.' Great. Thanks, babe."),
        think("She told him she's married. Straight away. Good. That's good."),
        think("But she didn't block him. She kept talking. For nearly half an hour."),
        look_at("clyde_dm_1",
            "And then this.",
            "Jesus. Look at the state of him. Abs like a bloody washboard.",
            "No wonder she said 'impressive'.",
            "...Why am I still looking at it?"),
        think("'You really don't need to send me pictures.' Then she kept typing. Again."),
        look_at("clyde_dm_2",
            "From behind. On a couch. Who sends that to a married woman?",
            "I should be furious. I AM furious.",
            "So why can't I look away?",
            "Because he's built like that, and I'm... not."),
        think("'Oh my GOD.' 'I saw it.' She saw it all right."),
        think("And this morning: 'Still blushing?' She hasn't answered him yet."),
        think("Right then, <clyde_nm>."),
        think("Fuck it. Might be fun to mess with this arsehole a bit."),
        choice([
            option("Please stop messaging me. I'm happily married.", label="Dismissive", value="dismissive",
                   change={"sam_loyalty": 1, "sam_jealousy": 2}, then=[
                them("Wow. Okay."),
                them("Didn't seem that married on Friday. But fine. :eyeroll:"),
                think("Friday. She's going to have some explaining to do."),
            ] + clyde_cover_up),
            option("Morning. Busy day today, talk later.", label="Neutral", value="neutral",
                   change={"sam_corruption": 1}, then=[
                them("I'll hold you to that :wink:"),
                think("Why did I say that? Why didn't I just tell him to get lost?"),
            ] + clyde_cover_up),
            option("Maybe a little :blush:", label="Play along", value="encouraging",
                   change={"sam_corruption": 2, "sam_jealousy": 1, "sam_horny": 1}, then=[
                them("I knew it :fire:"),
                them("Couldn't stop thinking about you all weekend."),
                think("Hook, line and sinker. What an idiot."),
                choice([
                    option("Oh yeah? Thinking about what, exactly? :smirk:", label="Tease him", value="tease",
                           change={"sam_corruption": 1, "sam_horny": 1}, then=[
                        them("You. That red dress. And what's under it."),
                        think("Okay. He's talking about MY wife."),
                        think("And I'm the one asking him. As her."),
                        choice([
                            option("Tell me more...", label="Keep going", value="keep",
                                   change={"sam_same_sex_interest": 2, "sam_horny": 2, "sam_corruption": 1}, then=[
                                them("I'd rather show you. Did you look at my pictures again? Be honest :wink:"),
                                think("Wait. He's asking if I liked looking at him."),
                                think("And I did look. For a while. A long while."),
                                think("...This is a bit gay. Isn't it? This is a bit gay."),
                                # Only if Sam is curious enough does he answer that. Otherwise he stops.
                                # He starts the game at 10 and "Keep going" adds 2, so 12 means the
                                # pill always shows here on Day 1. Raise it to make it rarer.
                                if_counter("sam_same_sex_interest", at_least=12, then=[
                                    choice([
                                        option("Maybe once or twice :smirk:", label="Admit it", value="admit",
                                               change={"sam_same_sex_interest": 2, "sam_horny": 3, "sam_corruption": 1}, then=[
                                            them("Only twice? I'll have to try harder :wink:"),
                                            think("I sound just like her. Why is my heart pounding?"),
                                        ]),
                                        option("I have to go.", label="Stop", value="stop",
                                               change={"sam_loyalty": 1}, then=[
                                            them("Running off again? You'll be back :smirk:"),
                                            think("No. What am I doing? Enough."),
                                        ]),
                                    ], remember="emma_clyde_sext_round1"),
                                ], otherwise=[
                                    think("Nope. No. What am I doing? I'm done."),
                                ]),
                            ]),
                            option("Ha. Behave yourself. I have to go.", label="Chill it", value="chill",
                                   change={"sam_loyalty": 1}, then=[
                                them("Spoilsport. Later then x"),
                                think("What was I thinking? That went somewhere fast."),
                            ]),
                        ], remember="emma_clyde_play2"),
                    ]),
                    option("Actually, I have to go. Bye.", label="Cool it now", value="cool",
                           change={"sam_loyalty": 1}, then=[
                        them("Playing hard to get. I like it :wink:"),
                        think("That was stupid. Really stupid."),
                    ]),
                ], remember="emma_clyde_play"),
            ] + clyde_cover_up + clyde_felt),
            option("This is her husband. Leave my wife alone.", label="Husband", value="husband",
                   change={"sam_dominance": 3, "sam_jealousy": 3, "sam_loyalty": 1}, then=[
                them("Whoa. Easy, mate."),
                them("For the record, she followed ME. Ask her about New Year's Eve."),
                think("New Year's Eve..."),
            ] + clyde_cover_up),
            option("Say nothing.", label="Say nothing", value="nothing", silent=True, then=[
                think("I'm not touching that. She'll see it's been read, though."),
                think("A car door slams outside. They're back!"),
            ]),
        ], remember="emma_clyde_reply"),
    ], app="instagab")
    jump d1_emma_phone_end


# The car is back: the phone goes down.
label d1_emma_phone_end:
    $ put_phone_down()
    $ phone_think("Back on the counter, exactly where she left it.")
    $ time_lapse_by(10)
    $ phone_think("<emma_nm> rushes in, grabs her phone off the counter and kisses my cheek.")
    $ phone_think("'You're a lifesaver, babe!' And she's gone again.")
    $ phone_think("She didn't even look at it. Not yet.")
    # Back to Day 1 (day_one.rpy): the day moves on to 14:00.
    jump d1_after_emma_phone
