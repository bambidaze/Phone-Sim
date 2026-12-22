##############################################################################
# tom_day1.rpy - WHAT TOM SAYS ON DAY 1
#
# <tom_calls_sam> and <tom_calls_emma> are what the player typed in the names table.
##############################################################################

# 11:15  He tells Sam about his girlfriend.
label day1_tom_tells_sam:
    $ current_contact = "tom"
    $ current_status = "online"
    $ play_chat([
        them("Morning, <tom_calls_sam>. Are you busy?"),
        me("Never too busy for you. What have you broken?"),
        them("Nothing! Why does everybody always think I've broken something?"),
        me("Experience."),
        them("Fair. Okay, so... I've got some news. I've met someone. :blush:"),
        choice([
            option("That's brilliant, <tom_nm>. I'm really pleased for you. Come on, then, tell me all about her.", label="Be pleased", then=[
                them("Thanks. That means a lot, actually."),
            ]),
            option("I knew it! You've been smiling at your phone for weeks. I thought you'd won the lottery.", label="Tease him", then=[
                them("Have I? Oh no. How long has everybody known?"),
                me("Since about November."),
            ]),
        ]),
        them("Her name's <cindy_nm>. She plays football on the pitch next to ours, and she's better than me. I went over to ask for our ball back and forgot what I'd come for."),
        me("What did you say?"),
        them("I said 'ball'. Just the one word. And then I stood there."),
        me(":laughing: And she still went out with you?"),
        them("She said it was the best chat-up line she'd heard all year. I took her to dinner last night. I was only ten minutes late."),
        me("Only ten? You must really like her."),
        them("I do. I really, really do."),
        them("Will you have a look at her page? She's on InstaGab, and she's in my followers. I want you to like her, <tom_calls_sam>. It matters what you think."),
        me("I'm sure I will. Leave it with me."),
        them("And be nice! No stories about me when I was younger!"),
        me("I'm promising nothing. :smirk:"),
    ])
    jump day1_meet_cindy


# 13:00  He tells Emma.
label day1_tom_tells_emma:
    $ current_contact = "tom"
    $ current_status = "online"
    $ play_chat([
        them("Hi, <tom_calls_emma>. Has <tom_calls_sam> said anything to you yet?"),
        me("About what? What's happened?"),
        them("Nothing bad! I've got a girlfriend. Her name's <cindy_nm>."),
        me("<tom_nm>!!! :heart_eyes: Since when? Is she nice? Is she eating properly? When do I meet her?"),
        them("That's four questions. Since November, yes, yes, and soon. I hope."),
        me("I want to know everything. What's she like?"),
        them("Funny. Clever. She's always cold, so she's stolen half my clothes. And she's got more handbags than I've got socks."),
        me("Handbags? Oh, I like her already."),
        them("I thought you might. :laughing: I've told her about you. She's a bit nervous, so be nice, <tom_calls_emma>. Please don't interrogate her."),
        me("I'm always nice! I'll follow her right now and say hello."),
        them("You're the best. Okay, I'm going to go and hide until it's over. :shocked:"),
    ])
    jump day1_emma_meets
