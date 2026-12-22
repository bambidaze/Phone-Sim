##############################################################################
# emma_day1.rpy - WHAT EMMA SAYS TO SAM ON DAY 1
##############################################################################

# 08:15  She is upstairs in bed, and he is downstairs.
label day1_emma_coffee:
    $ current_contact = "emma"
    $ current_status = "online"
    $ play_chat([
        them("Good morning, husband. I can hear you moving about down there."),
        me("Good morning, wife. I was trying to be quiet."),
        them("You dropped a spoon and said a very bad word. :laughing:"),
        me("The spoon started it."),
        them("While you're in the kitchen... I'm still in bed, it's freezing, and I can smell coffee."),
        choice([
            option("Stay right where you are. One coffee, and I might even find you some chocolate to go with it.", label="Spoil her", value="sweet", change={"emma_to_sam": 1}, then=[
                them("Chocolate, for breakfast? This is exactly why I married you. :heart_eyes:"),
                me("I thought it was my looks."),
                them("The looks were a bonus. The chocolate sealed it."),
            ]),
            option("I can do coffee. But room service isn't free on a Sunday, you know.", label="Name a price", value="cheeky", change={"emma_horny": 1}, then=[
                them("Oh, really? And what does it cost these days? :smirk:"),
                me("One kiss for the coffee, two for the chocolate."),
                them("You're robbing yourself. I'd have gone up to five. :kiss:"),
            ]),
        ], remember="day1_coffee"),
        them("Oh, before I forget. If you see me on InstaGab, that's my new page. Somebody hacked the old one and tried to sell Bitcoin to everyone I know."),
        me("I did tell you to pick a better password."),
        them("I knew you'd say that. I actually told <tammy_nm> you'd say that. :eyeroll:"),
        them("Now stop being right, and bring me my coffee. :heart:"),
    ])
    jump day1_sam_instagab


# 13:45  She has met Cindy too. What she says depends on what Sam did.
label day1_emma_about_cindy:
    $ current_contact = "emma"
    $ current_status = "online"

    if remembered_choice_is("day1_cindy", "cheeky"):
        $ about_sam = [
            them("She says you're funny, by the way. I told her not to encourage you. :laughing:"),
            me("I was making her feel welcome."),
            them("Mm-hm. I know that charm, <sam_nm>. I fell for it once. It's how I ended up with your surname. :smirk:"),
        ]
    elif remembered_choice_is("day1_cindy", "polite"):
        $ about_sam = [
            them("She says you were very sweet to her this morning. A proper gentleman, she said."),
            me("I have my moments."),
            them("You do. It's one of the things I like best about you. :heart:"),
        ]
    else:
        $ about_sam = [
            them("She asked about you, you know. You haven't followed her yet. She thinks you might be scary."),
            me("Me? Scary?"),
            them("I told her you cried at a dog food advert. She feels much better now. :laughing:"),
        ]

    $ play_chat([
        them("So. I've just met <cindy_nm>."),
        me("Already? What did you think?"),
        them("I love her. She collects handbags, she eats chocolate in the bath, and she's got <tom_nm> wrapped round her little finger."),
    ] + about_sam + [
        them("I think we should have them both over for dinner one night this week. I want to see <tom_nm>'s face when he's trying to be cool."),
        me("I'll cook. You ask the embarrassing questions."),
        them("Deal. Now go to the pub before <alex_nm> starts without you. :kiss:"),
    ])
    $ phone_think("A new girlfriend for <tom_nm>, a new friend for <emma_nm>, and all before two o'clock. So much for a quiet Sunday.")
    jump day1_sam_at_the_pub


# 15:30  Sam is at the pub with Alex. He sends her the video he made that morning.
label day1_emma_video:
    $ current_contact = "emma"
    $ current_status = "online"
    $ play_chat([
        me("Half time. Nil nil. I've found something much better to watch."),
        them("Should I be worried?"),
        me("Do you remember this morning, when I brought your coffee up and you asked why I was holding my phone?"),
        them("You said you were checking the football scores."),

        # me_video sends one, them_video receives one. The grey line helps a new player.
        notice("Tap the picture below to play the video"),
        me_video("emma_goodnight", caption="Best start to a Sunday I've ever had. :smirk:"),
        them("<sam_nm>!!! :shocked:"),
        them("I KNEW it. Nobody smiles like that at a league table. :laughing:"),
        choice([
            option("I'm in a pub full of people, and all I want to do is come home to you.", label="Sweet", value="sweet", change={"emma_to_sam": 1}, then=[
                them("Then drink up, handsome. I'll keep your side of the sofa warm. :heart:"),
            ]),
            option("I only stopped filming because I needed both hands. :smirk:", label="Cheeky", value="cheeky", change={"emma_horny": 1}, then=[
                them("I remember. It's why my coffee went cold. :blush:"),
                me("I didn't hear you complain."),
                them("I wasn't complaining. I was busy. :kiss:"),
            ]),
        ], remember="day1_video"),
        them("Please tell me <alex_nm> isn't sitting next to you."),
        me("He's at the bar. Your bum is safe with me."),
        them("It always is. Now put that phone away before he comes back."),
        them("And <sam_nm>? Send me that one again tonight. :wink:"),
    ])
    $ phone_think("There's a whole second half to go. Longest forty-five minutes of my life.")
    jump day1_tom_side
