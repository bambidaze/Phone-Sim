##############################################################################
# babs_day1.rpy - WHAT BABS SAYS ON DAY 1 (she is Emma's friend, on Emma's phone)
##############################################################################

# 12:00  Girl talk.
label day1_babs_chat:
    $ current_contact = "barbara"
    $ current_status = "online"
    $ play_chat([
        them("Please tell me you're still in your pyjamas, so I don't feel so guilty."),
        me("Pyjamas, dressing gown, and a blanket. I've had chocolate for breakfast and I'm not even sorry."),
        them("You're my hero. I've got a face mask on and I frightened the postman's dog through the window. :laughing:"),
        me("That lip gloss was gorgeous, by the way. Where did you get it?"),
        them("The little place next to the bakery. I'll get you one. It tastes of cherries, which <alex_nm> found out about four seconds after I put it on."),
        choice([
            option("Four seconds? He's slowing down. :smirk:", label="Tease her", then=[
                them("He's thirty-six, <emma_nk>. He has to warm up first now, like an old car. :laughing:"),
            ]),
            option("That's so sweet. You two are still like teenagers.", label="Say it's sweet", then=[
                them("We have our days. Today is a good one. He can't speak, so I've won every argument since breakfast."),
            ]),
        ]),
        me("And I meant what I said about that lilac top. I'm coming round to steal it."),
        them("You can borrow it if I can borrow the red dress."),
        me("The New Year one? You'd look amazing in it. Deal."),
        them("<alex_nm> won't know what's hit him. Coffee on Tuesday? I'll bring the top and the gossip."),
        me("I'll bring the dress and the cake. :kiss:"),
    ])
    jump day1_emma_instagab
