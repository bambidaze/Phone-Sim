##############################################################################
# tammy_day1.rpy - WHAT TAMMY SAYS ON DAY 1
#
# She knows them both. She is playful with Sam, and says what she likes to Emma.
##############################################################################

# 09:30  To Sam, a private message on InstaGab. It arrives when he likes her picture.
label day1_tammy_dm_sam:
    $ insta_chat("tammy", [
        them("Well, good morning. Up early, and liking pictures of my sofa. :smirk:"),
        me("It's a very handsome sofa."),
        them("It is, isn't it? People keep telling me so. Funny how nobody ever mentions the woman on it."),
        choice([
            option("The woman's not bad either. Don't tell her I said so, though. She'd be impossible to live with.", label="Flirt a little", value="flirt", change={"tammy_to_sam": 1}, then=[
                them("Too late. She heard, and she's already impossible. :laughing:"),
            ]),
            option("I was being a gentleman. How are you, <tammy_nm>? How was your New Year?", label="Be a gentleman", value="gentleman", then=[
                them("Loud, sparkly, and I lost a shoe. So, perfect. Thank you for asking, you lovely man."),
            ]),
        ], remember="day1_tammy"),
        them("Is my best friend awake yet?"),
        me("Awake, in bed, and drinking the coffee I made her."),
        them("In bed with coffee, at this hour. You're ruining her for the rest of us, <sam_nm>. Tell her I'll message her later. :kiss:"),
    ])

# 12:40  To Emma, on WhatsHup.
label day1_tammy_chat:
    $ current_contact = "tammy"
    $ current_status = "online"

    if remembered_choice_is("day1_tammy", "flirt"):
        $ about_sam = them("He told me the woman on it wasn't bad either. I'm having that printed on a cushion. :laughing:")
    else:
        $ about_sam = them("I went fishing for a compliment, and he asked me how my New Year was. That man has the manners of a duke.")

    $ play_chat([
        them("Your husband likes my sofa."),
        me("I know. He told me. He also told me you'd be messaging me about it."),
        about_sam,
        me("That's my boy. :laughing:"),
        them("I'm serious, <emma_nk>. Coffee in bed, on a Sunday, without being asked? Where did you find him, and are there any left?"),
        choice([
            option("There was only one, and I've hidden the receipt. Hands off. :kiss:", label="All mine", then=[
                them("Can't blame a girl for looking. It's a nice view. :wink:"),
                me("Oh, look all you like. I do."),
            ]),
            option("I did ask, actually. I lay there and sighed until he noticed.", label="Tell the truth", then=[
                them("Sighing! Of course. I've been using words, like an idiot."),
            ]),
        ]),
        me("Anyway, what about yours? How's Dom?"),
        them("Asleep on the other end of the sofa with his mouth open. Still gorgeous. It's very annoying."),
        me("You're happy. I can hear it from here."),
        them("I am. Don't tell anyone, I've got a reputation. :blush:"),
        them("See you at work tomorrow, partner. Wear the good shoes. We've got the new client at ten."),
        me("The good shoes are already by the door. Love you. xx"),
    ])
    jump day1_emma_toms_news
