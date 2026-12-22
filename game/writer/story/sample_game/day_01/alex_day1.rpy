##############################################################################
# alex_day1.rpy - WHAT ALEX SAYS ON DAY 1
##############################################################################

# 10:30  Sam's best friend, the day after the football.
label day1_alex_chat:
    $ current_contact = "alex"
    $ current_status = "online"
    $ play_chat([
        them("Are you alive?"),
        me("Alive, fed, and on my second coffee. How's the voice?"),
        them("Gone. I sound like a haunted door. <barbara_nm> says it's the most peaceful morning she's had in years. :laughing:"),
        me("That's what you get for singing for ninety minutes."),
        them("Chelsea don't win on their own, <sam_nk>. Somebody has to do the work."),
        them("Pint this afternoon? Just the one. Doctor's orders, for my throat."),
        choice([
            option("Go on, then. Two o'clock, usual table. You're buying, seeing as it's medical.", label="You're buying", then=[
                them("I'm the patient! Since when does the patient pay?"),
                me("Since always. That's how medicine works."),
            ]),
            option("I'm in. First round's on me, but only if you promise not to sing.", label="First round's on me", change={"alex_friendship": 1}, then=[
                them("I can't promise that. If the mood takes me, the mood takes me."),
                me("Then I'll bring earplugs."),
            ]),
        ]),
        them("Two o'clock. Don't be late, or I'm drinking yours."),
        me("You'd do that anyway."),
        them("True. :thumbs_up:"),
    ])
    jump day1_toms_news
