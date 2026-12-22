##############################################################################
# cindy_day1.rpy - WHAT CINDY SAYS ON DAY 1
#
# Private messages on InstaGab: one chat with Sam, and one with Emma. Then she tells
# Tom all about it, on his phone (WhatsHup).
##############################################################################

# After Sam follows her and she follows him back. He writes first.
label day1_cindy_sam:
    $ insta_chat("cindy", [
        choice([
            option("Hello, <cindy_nm>. I'm <sam_nm>. <tom_nm> has told me so many nice things about you, and I wanted to say hello and welcome.", label="Polite", value="polite", then=[
                them("Hi, <sam_nm>! Thank you, that's so lovely of you. He talks about you all the time, so I feel like I know you already. :blush:"),
                me("All good things, I hope."),
                them("Really good things. He thinks the world of you both. I was a bit scared of getting this wrong, if I'm honest."),
                me("You can't get it wrong. He's happy, so we're happy."),
                them("That's the nicest thing anyone's said to me all week. I can't wait to meet you properly. :heart:"),
            ]),
            option("Hello, <cindy_nm>. I'm <sam_nm>. I hear you were won over by the word 'ball'. I had to meet the woman who said yes to that.", label="A little cheeky", value="cheeky", change={"cindy_to_sam": 1}, then=[
                them("Oh my god, he TOLD you? :laughing: He went bright red. He just stood there holding out his arms like a goalkeeper."),
                me("That's our <tom_nm>. A poet."),
                them("It was the arms that did it, to be fair. :blush:"),
                me("I'll pretend I didn't hear that. Welcome to the madhouse, <cindy_nm>."),
                them("Thank you. <tom_nm> said you were nice. He never said you were funny. :smirk:"),
                me("He's been keeping it from you. He doesn't like the competition."),
                them("Ha! I can see why. See you soon, <sam_nm>. :wink:"),
            ]),
        ], remember="day1_cindy"),
    ])
    return


# 13:15  With Emma. Cindy knows if Sam has said hello.
label day1_cindy_emma:
    if remembered_choice_is("day1_cindy", "cheeky"):
        $ about_sam = [
            them("Your husband's already said hello. He's so funny! I was laughing out loud on the bus."),
            me("Please don't tell him that. I have to live with him. :laughing:"),
        ]
    elif remembered_choice_is("day1_cindy", "polite"):
        $ about_sam = [
            them("Your husband's already said hello. He was so kind. I'd been worrying about it all morning, and he just made it easy."),
            me("He's good at that. It's why I keep him."),
        ]
    else:
        $ about_sam = [
            them("I haven't spoken to your husband yet. Is he scary? <tom_nm> says he isn't, but <tom_nm> thinks wasps are friendly."),
            me("He's the least scary man in the world. He cried at a dog food advert. :laughing:"),
        ]

    $ insta_chat("cindy", [
        me("Hello, <cindy_nm>! I'm <emma_nm>. I promised <tom_nm> I wouldn't interrogate you, so I'll just say that I'm very, very happy to meet you. :heart:"),
        them("Hi, <emma_nm>! I'm so happy to meet you too. He told me you'd be lovely, and he told me to mention handbags."),
        me("Did he now? Clever boy. Go on, then. How many?"),
        them("Eleven. Twelve, if you count the one I'm hiding from my mum."),
        me("Twelve! Oh, we're going to get on. I've got a whole wardrobe that <sam_nm> thinks is full of coats. :laughing:"),
    ] + about_sam + [
        choice([
            option("So tell me, is <tom_nm> looking after you properly? Because if he isn't, you come straight to me.", label="Look out for her", then=[
                them("He is. He was late last night, but he turned up with flowers, and he'd ironed his shirt. Only the front, but still."),
                me("Only the front! That's the most <tom_nm> thing I've ever heard."),
            ]),
            option("Chocolate. Milk, dark or white? Think carefully, this is the important one.", label="The big question", then=[
                them("Dark, with sea salt. In the bath, with the door locked, so I don't have to share."),
                me("That was the right answer. You're family now, and I'm not taking you back."),
            ]),
        ]),
        them("Thank you for being so nice to me. I was really nervous about today."),
        me("You had nothing to be nervous about. Come for dinner this week, and bring the bag you're hiding. :kiss:"),
        them("I will. I'll bring chocolate too. :heart_eyes:"),
    ])
    return


# 16:15  On Tom's phone. What she says about Sam depends on how he said hello.
label day1_cindy_tom:
    if remembered_choice_is("day1_cindy", "cheeky"):
        $ about_sam = [
            them("<sam_nm> is trouble. He opened with the word 'ball'. I nearly dropped my phone."),
            me("I told him that in CONFIDENCE. :shocked:"),
            them("He's really funny! You never told me he was funny."),
            me("He's not that funny."),
            them("Aww, are you jealous? Don't worry. You've got better arms. :wink:"),
        ]
    elif remembered_choice_is("day1_cindy", "polite"):
        $ about_sam = [
            them("<sam_nm> is a proper gentleman. He told me I couldn't get it wrong, because you're happy, so they're happy."),
            me("He said that?"),
            them("He did. I went a bit wobbly on the bus."),
            me("Yeah. He's good at saying the right thing. I wish I was."),
            them("You said 'ball', and look how well that went. :laughing:"),
        ]
    else:
        $ about_sam = [
            them("I haven't heard from <sam_nm> yet. Do you think he doesn't like the look of me?"),
            me("No! He's just old-fashioned. He'll want to shake your hand and offer you a biscuit."),
            them("I like biscuits."),
            me("Then you'll be fine. He'll love you, I promise."),
        ]

    $ current_contact = "cindy"
    $ current_status = "online"
    $ play_chat([
        them("You can come out from under the bed now. I've survived."),
        me("I wasn't under the bed. I was behind the sofa. How did it go?"),
        them("<emma_nm> is gorgeous, <tom_nm>. Inside and out. We talked about handbags, and now I think I'm getting adopted."),
        me("I told you she'd love you!"),
        them("She's invited me for dinner. I have to bring the bag I'm hiding from my mum."),
    ] + about_sam + [
        me("So you like them?"),
        them("I really like them. And they really love you, you know. It's sweet. You go all pink when I say that, don't you?"),
        me("No."),
        them("You're pink right now."),
        me("I'm a bit pink. :blush:"),
        them("Good. So... what are you doing tonight?"),
        me("Nothing. Why? What are you doing tonight?"),
        them("Well, my flatmate's away until tomorrow, I've got the whole place to myself, and it's far too cold to be on my own. :smirk:"),
        choice([
            option("I could bring a film round. And a blanket. A really small blanket, so we'd have to share.", label="Film and a blanket", value="film", then=[
                them("How small are we talking?"),
                me("Basically a flannel."),
                them("Perfect. You pick the film. I'll make sure you don't see the end of it. :kiss:"),
            ]),
            option("I could run you a bath. Sea salt chocolate, candles, all of it. I'll even wash your back.", label="Run her a bath", value="bath", then=[
                them("I normally lock that door, you know. So I don't have to share."),
                me("The chocolate or the bath?"),
                them("Both. But I might leave it open tonight, if you ask me nicely. :kiss:"),
            ]),
        ], remember="day1_tonight"),
        me("I can be there in ten minutes."),
        them("Come at seven. I want to put something nice on first."),
        me("What kind of something?"),
        them("The kind you only get to see if you're on time. You were ten minutes late for the last one, remember? :smirk:"),
        me("I'll be early. I'll be so early it's weird."),
        them("Bring your toothbrush, <tom_nm>. And charge your phone, it's always about to die. :heart:"),
    ])
    $ phone_think("She said toothbrush. That's the whole night. Okay. Stay calm. Where's my toothbrush?")
    jump day1_end
