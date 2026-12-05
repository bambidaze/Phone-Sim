##############################################################################
# tammy_day2.rpy - DAY 2: TAMMY'S LATE-NIGHT AND MORNING CHATS
#
# THE CHATS IN THIS FILE, IN THE ORDER THEY PLAY
#   1. tammy_dm_late1             03:48        drunk, racy route only
#   2. tammy_chat_morning_send    08:20        sober and mortified, if Sam sent his picture
#   3. tammy_chat_morning_sleep   08:20        sober and mortified, if Sam sent her to bed
#
# The day file that plays them: game/writer/story/days/day_two.rpy
#
# These chats only play on the Racy route (Sam left a racy comment on Tammy's
# picture in Day 1). They happen after midnight, so they belong to Day 2.
# The long morning heart-to-heart that chats 2 and 3 both play is at the BOTTOM of
# this file, so the two morning versions play exactly the same scene.
#
# THE LINES YOU USE (the full list is at the top of chat_helpers.rpy)
#   them("text"),                the other person sends a message
#   me("text"),                  the player sends a message
#   think("text"),               the player's private thought
#   them_pic("name", "words"),   a picture (the words are optional)
#   choice([option("..."), ...]) reply buttons; change={...} moves counters
#                                (the guide is at the top of chat_choices.rpy)
#   <sam_nm> <emma_nm> <tammy_nk> ...   the names the player chose
# Every line inside a chat ends with a comma. Typing dots, pauses and times
# are automatic.
#
# HOW A CHAT WORKS
#   1. It is a label that starts with   $ current_contact = "emma"
#   2. It plays its lines with           $ play_chat([ ... ])
#   3. It ends by jumping back to the day file, which moves the clock on.
#
# IF SOMETHING GOES WRONG
#   Look at the line the error names AND the lines just above it. The usual
#   causes: a missing comma, a missing quote mark, a missing bracket. The user
#   manual has a full rescue guide under "When something goes wrong".
##############################################################################

##############################################################################
# CHAT 1 OF 3 | 03:48 | DRUNK, RACY ROUTE ONLY
##############################################################################
# Day 2, 03:48 in the morning. Tammy is wasted and sends Sam a topless picture, then
# the real drunken flirting. Sam can send his abs picture back (the same picture
# as his InstaGab post) or send her to bed. The chat ends by jumping to
# d2_tammy_late_end (day_two.rpy). The clock is moved to 03:48 in the day file.
label tammy_dm_late1:
    $ current_contact = "tammy"
    $ current_status = "online"
    $ play_chat([
        them("sammmmm"),
        them("r u awake", pause=4.0),
        think("Thirty-one percent? Fuck. I must have yanked the charger out in my sleep. Dozed off on the couch watching the recorded second half, after Emma and I... I only came down for a snack."),
        me("It's nearly 4am, Tammy. Everything okay?"),
        them("im sooo drunk :laughing: just got home. cant stop thinking about ur comment"),
        them("'that dress should come with a warning' hehehehe"),
        me("It did. You ignored it."),
        them("i ignore alllll the warnings :devil:"),
        them("want to hear a secret"),
        me("Go on."),
        them("i looked at ur abs pic in the cab. like 5 times. the driver saw. i dont care :drool:"),
        me("Poor driver."),
        them("poor MEEEE. im so horny sam :horny: its ur fault"),
        them("i keep saying im being good. im NOT being good :sexy:"),
        them("hang on"),
        them_pic("tammy_3", "dont say i never give u anything"),
        them("omg did i just send that"),
        them("i did. i definitely sent that :laughing:"),
        them("dont u dare delete it"),
        choice([
            option(None, label="Send the abs pic", value="send",
                send=me_pic("sam_1", "Fair's fair. :smirk:"),
                change={"sam_loyalty": -1, "tammy_to_sam": 3, "sam_horny": 8},
                then=[
                    them("OH MY GOD :heart_eyes: :heart_eyes:"),
                    them("sam. SAM. look what u do to me"),
                    them("im lying here in the dark thinking about those abs and ur stupid smug face"),
                    me("Jesus, Tammy."),
                    them("tell me u want me. i need to hear it :horny:"),
                    me("You are trouble. You know that? :smirk:"),
                    them("u have no idea. im so hot and bothered and ur the only one i can think about :devil:"),
                    them("i should not be saying any of this :laughing:"),
                    them("ok the room is spinning :laughing:"),
                    them("nightnight sexy man. dont tell em :wink: :kiss:", pause=4.0),
                    think("Fuck. What am I doing?"),
                ]),
            option("Go to sleep, Tammy. We'll pretend this never happened.", label="Send her to bed", value="sleep",
                change={"tammy_to_sam": 1},
                then=[
                    them("pretend. ha. ur such a spoilsport :sad:"),
                    them("ok ok. night night. i hope u dream about me :kiss:", pause=4.0),
                    think("Delete it, Sam. ...Not yet."),
                ]),
        ], remember="day1_tammy_late"),
    ])
    jump d2_tammy_late_end


##############################################################################
# CHAT 2 OF 3 | 08:20 | SOBER AND MORTIFIED, IF SAM SENT HIS PICTURE
##############################################################################
# Day 2, 08:20 in the morning. Tammy is sober and mortified. Two versions, depending on
# what Sam did at 03:48 (remembered as day1_tammy_late): he sent his abs picture back
# (tammy_chat_morning_send) or sent her to bed (tammy_chat_morning_sleep).
# Both end by jumping to d2_tammy_morning_end (day_two.rpy).
label tammy_chat_morning_send:
    $ current_contact = "tammy"
    $ current_status = "online"
    $ play_chat([
        them("Sam. Please tell me I didn't do what I think I did last night."),
        them("Oh god. I did. I can see the whole conversation. :crying:"),
        them("I am SO sorry. I was absolutely hammered."),
        them("Emma is my best friend. I would never normally... I don't know what got into me. :sad:"),
        them("She texted me at seven. 'Love you, hope you got home safe xx'. I read it and nearly threw up. :crying:"),
        them("Thirty years of being her best friend, and last night I sent her husband that. I can't even look at the photo of us on my lock screen."),
        them("Please delete that picture. Please. And forget everything I said. :crying:"),
        choice([
            option("Delete it? Why would I do that? Best thing I've seen all week.", label="Flirty", value="flirty",
                change={"sam_loyalty": -1, "tammy_to_sam": 2, "emma_suspicion": 1},
                then=[
                    them("SAM. :blush: Stop it. I'm trying to feel guilty here."),
                    me("Then I'll make it worse. I think about you too much, Tam. Always have."),
                    me("And if I'm honest, I liked what happened last night way too much."),
                    them("Sam... :blush:"),
                    them("I liked it too. That's the problem. I woke up with my phone on my chest, guilty AND turned on. What is wrong with me? :sad: :horny:"),
                    me("Nothing. Maybe there's something about it being wrong."),
                    them("Oh my god, you said it. :laughing: It's the worst part. Emma's best friend, Emma's husband. The guilt is what makes it hot. :devil:"),
                    choice([
                        option("I'll go first, then.", label="Push", value="push",
                            change={"sam_horny": 2, "tammy_to_sam": 2},
                            then=tammy_push_lines()),
                        option("We'd better stop before one of us says something we can't take back.", label="Hold back", value="hold",
                            change={"sam_horny": 3},
                            then=[
                                them("Too late. I'm already burning. :sexy:"),
                                them("Same time tomorrow? ...I'm joking. Mostly. :devil:"),
                            ]),
                    ], remember="day1_tammy_flirty2"),
                ]),
            option("Hey, it happens. Don't beat yourself up.", label="Kind", value="kind",
                change={"tammy_to_sam": 1},
                then=[
                    them("You're being so nice about it, and that somehow makes it worse. :sad:"),
                    them("Please don't tell Emma. I couldn't bear it."),
                    me("Our secret."),
                    me("Honestly, last night took me back. Remember school? You in my old hoodie, sneaking off behind the gym?"),
                    them("Oh my god, the hoodie. I still have it somewhere. :laughing:"),
                    me("I think about it more than I should. I miss it. I miss you, a bit. Not in a bad way."),
                    them("Stop it, you'll make me cry again. :blush:"),
                    them("I miss you too. I always did. I just never said it. :sad:"),
                    choice([
                        option("Remember the cigarettes behind the big sheds? We never smoked much.", label="Flirt", value="flirt",
                            change={"tammy_to_sam": 1},
                            then=[
                                them("We smoked ONE and spent the rest of the time making out. :laughing:"),
                                them("I tasted of Marlboro Lights and desperation."),
                                me("Best kisses of my life."),
                                them("Liar. ...Okay, they were pretty good. :blush:"),
                                me("Bet we could still sneak off if we tried."),
                                them("Emma would kill us. :devil:"),
                                them("Go to work, trouble. Before I say something else. :kiss:"),
                            ]),
                        option("We were good together, weren't we?", label="Warm", value="warm",
                            then=[
                                them("We were the best. :heart:"),
                                them("And we still are, just differently. Friends. Always."),
                                me("Always."),
                            ]),
                    ], remember="day1_tammy_kind2"),
                ]),
            option("Let's just forget it happened, Tammy.", label="Distant", value="distant",
                change={"tammy_to_sam": -1},
                then=[
                    them("Right. Yeah. Of course. You're right. :sad:"),
                    me("Hey. I'm not angry. You're too important to me for that."),
                    me("But it can't happen again. For Emma's sake, and yours."),
                    them("I know. Thank you for being kind about it. I don't deserve it."),
                    me("Go and drink some water, and a coffee. Look after yourself, Tam."),
                    them("I will. You're a good man, Sam. :heart:"),
                ]),
        ], remember="day1_tammy_morning"),
    ])
    jump d2_tammy_morning_end


##############################################################################
# CHAT 3 OF 3 | 08:20 | SOBER AND MORTIFIED, IF SAM SENT HER TO BED
##############################################################################
label tammy_chat_morning_sleep:
    $ current_contact = "tammy"
    $ current_status = "online"
    $ play_chat([
        them("Morning, Sam. Please tell me I didn't do what I think I did last night."),
        them("I can see the whole conversation. Oh god. :crying:"),
        them("I'm so sorry. I was completely hammered."),
        them("And you were a gentleman about it. Which makes me feel even worse. :sad:"),
        them("Emma is my best friend. I don't know what I was thinking. :crying:"),
        them("She texted me at seven. 'Love you, hope you got home safe xx'. I read it and nearly threw up. :crying:"),
        them("Thirty years of being her best friend, and last night I messaged her husband at four in the morning. I can't even look at the photo of us on my lock screen."),
        choice([
            option("Don't apologize. I haven't deleted the picture. :wink:", label="Flirty", value="flirty",
                change={"sam_loyalty": -1, "tammy_to_sam": 2, "emma_suspicion": 1},
                then=[
                    them("SAM. :blush: You're terrible. Stop it, I'm trying to feel guilty here."),
                    me("Then I'll make it worse. I think about you too much, Tam. Always have."),
                    me("And if I'm honest, I liked what happened last night way too much."),
                    them("Sam... :blush:"),
                    them("I liked it too. That's the problem. I woke up with my phone on my chest, guilty AND turned on. What is wrong with me? :sad: :horny:"),
                    me("Nothing. Maybe there's something about it being wrong."),
                    them("Oh my god, you said it. :laughing: It's the worst part. Emma's best friend, Emma's husband. The guilt is what makes it hot. :devil:"),
                    choice([
                        option("I'll go first, then.", label="Push", value="push",
                            change={"sam_horny": 2, "tammy_to_sam": 2},
                            then=tammy_push_lines()),
                        option("We'd better stop before one of us says something we can't take back.", label="Hold back", value="hold",
                            change={"sam_horny": 3},
                            then=[
                                them("Too late. I'm already burning. :sexy:"),
                                them("Same time tomorrow? ...I'm joking. Mostly. :devil:"),
                            ]),
                    ], remember="day1_tammy_flirty2"),
                ]),
            option("Hey, it happens. Don't beat yourself up.", label="Kind", value="kind",
                change={"tammy_to_sam": 1},
                then=[
                    them("Thank you. Seriously. Not everyone would have been so decent. :kiss:"),
                    them("Please don't tell Emma. I couldn't bear it."),
                    me("Our secret."),
                    me("Honestly, last night took me back. Remember school? You in my old hoodie, sneaking off behind the gym?"),
                    them("Oh my god, the hoodie. I still have it somewhere. :laughing:"),
                    me("I think about it more than I should. I miss it. I miss you, a bit. Not in a bad way."),
                    them("Stop it, you'll make me cry again. :blush:"),
                    them("I miss you too. I always did. I just never said it. :sad:"),
                    choice([
                        option("Remember the cigarettes behind the big sheds? We never smoked much.", label="Flirt", value="flirt",
                            change={"tammy_to_sam": 1},
                            then=[
                                them("We smoked ONE and spent the rest of the time making out. :laughing:"),
                                them("I tasted of Marlboro Lights and desperation."),
                                me("Best kisses of my life."),
                                them("Liar. ...Okay, they were pretty good. :blush:"),
                                me("Bet we could still sneak off if we tried."),
                                them("Emma would kill us. :devil:"),
                                them("Go to work, trouble. Before I say something else. :kiss:"),
                            ]),
                        option("We were good together, weren't we?", label="Warm", value="warm",
                            then=[
                                them("We were the best. :heart:"),
                                them("And we still are, just differently. Friends. Always."),
                                me("Always."),
                            ]),
                    ], remember="day1_tammy_kind2"),
                ]),
            option("Let's just forget it happened, Tammy.", label="Distant", value="distant",
                change={"tammy_to_sam": -1},
                then=[
                    them("Right. Yeah. Of course. You're right. :sad:"),
                    me("Hey. I'm not angry. You're too important to me for that."),
                    me("But it can't happen again. For Emma's sake, and yours."),
                    them("I know. Thank you for being kind about it. I don't deserve it."),
                    me("Go and drink some water, and a coffee. Look after yourself, Tam."),
                    them("I will. You're a good man, Sam. :heart:"),
                ]),
        ], remember="day1_tammy_morning"),
    ])
    jump d2_tammy_morning_end


##############################################################################
# THE MORNING HEART-TO-HEART | SHARED BY CHATS 2 AND 3 | 08:20
##############################################################################
# Sam and Tammy talk it through. Both morning chats above play this scene, so
# change it here and both change. It is written as two blocks of lines, one
# after the other:
#   tammy_push_lines()     the "Push" part: Sam goes first, then Be honest or Calm it down
#   tammy_honest_lines()   the long, honest conversation

# TAMMY AND SAM, THE MORNING AFTER: THE LONG HEART-TO-HEART.
#
# This is the "Push" part of Tammy's morning chat (the Flirty reply). It lives here as
# one block so the two morning versions above (Sam sent the abs picture back,
# or Sam sent her to bed) play exactly the same scene. Change it here and both change.

init python:

    # What happens after Sam says "I'll go first, then." Returns the lines.
    def tammy_push_lines():
        return [
            me("Honestly? I looked at your picture this morning more than once. I'm not proud of it."),
            them("Oh my god, Sam. :blush:"),
            them("I looked at yours too. In bed, before I'd even got up. And then I felt sick, and then I looked again. What kind of person does that? :sad:"),
            me("The human kind."),
            them("The kind who's Emma's best friend. :crying:"),
            them("I'm sitting in my kitchen with a cup of coffee I can't drink. We're awful people."),
            me("The best kind."),
            choice([
                option("Be honest with me, Tam. What do you actually want?", label="Be honest", value="honest",
                    change={"sam_corruption": 1, "tammy_to_sam": 3, "emma_suspicion": 1},
                    then=tammy_honest_lines()),
                option("We should stop. Seriously.", label="Calm it down", value="calm",
                    change={"sam_horny": 1, "tammy_to_sam": 1},
                    then=[
                        them("You're right. You're always the sensible one. :sad:"),
                        them("But if we're awful people, at least we're honest awful people. :wink:"),
                        me("Go and drink a huge glass of water."),
                        them("Yes, boss. :kiss:"),
                    ]),
            ], remember="day1_tammy_push3"),
        ]

    # The long, honest conversation. Warm, funny, guilty, a bit flirty, nothing explicit.
    def tammy_honest_lines():
        return [
            them("That's not a fair question at nine in the morning."),
            me("It's the only one I care about."),
            them("Okay. Give me a minute. I want to get this right."),
            add_mins(1),
            them("I don't just want the picture, Sam. Or the flirting, or the stupid 'that dress should come with a warning' comment, although I have read that comment about forty times. :blush:"),
            them("I want to be looked at the way you looked at me in the kitchen at the barbecue."),
            me("What way?"),
            them("Like I was the only person in the room and you'd forgotten you were supposed to be talking to anyone else."),
            me("I did forget."),
            them("I know. I saw. And I went home and thought about it for a week."),
            them("Nobody's looked at me like that in a long time. I didn't even know I missed it until you did."),
            me("Tam."),
            them("Don't. If you're kind I'll cry into my coffee. :sad:"),
            me("I'm not being kind. I'm being honest, like you asked."),
            me("I love Emma. That isn't the question and it never was. We're good, Tam. We're really good. That's what makes this so stupid."),
            them("I know. She tells me everything. How happy she is, how much she still wants you. Sometimes it's way too much information, and I smile and nod and pour more wine. :laughing:"),
            me("That makes it worse, doesn't it."),
            them("So much worse. If you two were miserable I could tell myself I was rescuing somebody. You're not. I'm not. We're just... us, and a really bad idea. :sad:"),
            me("I'd rather know that than pretend."),
            them("And now I feel like Emma's best friend sitting here with no excuse at all. Not even a bad one. :crying:"),
            me("You're not. You're the person who happened to be honest at the wrong time."),
            them("Is there a right time for this?"),
            me("I don't think so."),
            them("Then we've got a problem. :sad:"),
            me("We have."),
            them("Can I say one more honest thing?"),
            me("Please."),
            them("If you came round right now, I wouldn't be able to say no. And you know I don't mean that as a hypothetical."),
            me("I know. We've been there."),
            them("One night. Emma's birthday, too much wine, and two people who should have known better. And we swore never again, and for sixteen years we've been so good. So fucking good. Sorry. Language. :blush:"),
            me("We were good. It's not easy."),
            them("That's the part that scares me. Not the picture. Not the flirting. That this time neither of us would stop it."),
            me("So we stop it for both of us."),
            them("Yes. Stop it. For Emma."),
            me("For Emma."),
            them("And for us. Because if it ever happens again, I want it to be because we meant it, not because I was drunk and you were bored."),
            me("I wasn't bored. I was never bored. That's the problem."),
            them("Stop it. You're going to make me say something worse. :blush:"),
            me("Say it."),
            them("I think I've been a little bit in love with you since school. And since that night, I've been lying about it for sixteen years.", pause=4.0),
            think("Sixteen years. And I walked past it every Christmas."),
            me("That might be the most honest thing anyone's ever said to me."),
            them("It's awful, isn't it. :laughing: I'm crying and laughing and I've burned my toast."),
            me("Do you remember the hoodie?"),
            them("The gray one with the ink on the sleeve. I still have it, Sam. It's in the bottom of my closet."),
            me("You're joking."),
            them("I wish I were. I took it out last night after I got home. Before I messaged you."),
            me("Tam."),
            them("I know. I'm a mess. :crying:"),
            them("What do we do?"),
            me("I honestly don't know. Nothing today. We're both tired and we've both had a shock."),
            them("Today we behave."),
            me("Today we behave. And we tell nobody."),
            them("And we don't message each other at four in the morning."),
            me("Not unless it's an emergency."),
            them("What counts as an emergency?"),
            me("Burned toast."),
            them("HAHAHA. :laughing: I hate you. I really do."),
            me("No you don't."),
            them("No. I don't. :heart:"),
            them("Oh god. Emma's calling. EMMA IS CALLING. :crying:"),
            me("Answer it. Sound normal."),
            them("I'll sound like a woman who's burned her toast and had the worst, best morning of her life."),
            them("Go and be a good husband. I'll be a good friend. We'll try, anyway. :kiss:", pause=4.0),
            think("A good husband. I'm going to try. God help me."),
        ]
