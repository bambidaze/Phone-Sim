##############################################################################
# bethany_day2.rpy - DAY 2: BETHANY'S CALL AT WORK AND HER LATE-NIGHT CHAT
#
# THE CHATS IN THIS FILE, IN THE ORDER THEY PLAY
#   1. bethany_call_day2          13:40        she phones Sam at work (a call played like a chat)
#   2. bethany_chat_day2_missed   13:41        she messages instead, if Sam did not answer
#   3. bethany_wa_day2            01:00        she messages Sam after Emma has gone to sleep
#   4. bethany_goodnight_day2     01:30        Sam is in bed beside Emma; her last message
#                                              (only if he decided to meet her for sex)
#
# The day file that plays them: game/writer/story/days/day_two.rpy
#
# The chat changes with: whether Sam has her number, the white lie he told Alex,
# and the Hot answer to "are you alone?", which opens the long cheating-talk scene.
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
# CHAT 1 OF 4 | 13:40 | BETHANY CALLS SAM AT WORK (a phone call, played like a chat)
##############################################################################
# Day 2, 13:40. The phone rings (d2_bethany_call in day_two.rpy). If Sam answers with the
# green button this call plays. The scene depends on how much Bethany likes Sam so far
# (counter bethany_to_sam, read once when the call starts):
#   HIGH  6 or more   the long, filthy scene
#   MID   3 to 5      the same questions, softer, nothing explicit
#   LOW   0 to 2      friendly and short
# The most Bethany's interest can be before this call is 8.
#
# PACING: Day 2 is early on Sam's corruption path ("straight-laced", under 25), so the call stays
# in his private office with the door shut, and he never finishes. The heavier steps are held for
# later days (see the gates in the 01:00 chat: beth_panties_at and beth_sex_at).
#
# THE STATS (what the code moves. "interest" is bethany_to_sam)
#   lunch, "Just having lunch":          bethany_to_sam +1
#   lunch, "Kind of busy":               bethany_to_sam -1
#   match, "Extra energy" (value energy): bethany_to_sam +2, sam_horny +1   (Wife path: celebrated upstairs; Football path: in the doghouse)
#   match, "Scored twice" (value twice): bethany_to_sam +1
#   match, "We won" (value won):         nothing moves
#   HIGH, "I imagined you":              sam_loyalty -1, sam_corruption +1, bethany_to_sam +3
#   HIGH, "You're distracting me":       bethany_to_sam +1
#   HIGH, "Never again":                 sam_loyalty +1, bethany_to_sam -1
#   STEP 1  "Give in":                   sam_loyalty -1, sam_corruption +1, bethany_to_sam +3
#           "Keep talking":              sam_loyalty -1, bethany_to_sam +2, sam_horny +2
#           "Not at work":               sam_loyalty +1
#   STEP 2  "Hard as a rock":            bethany_to_sam +1, sam_horny +1   (leads to the pictures, Alex, then DAVE knocks)
#           "Hand on top":               sam_horny +1                      (ends the scene)
#           "Take my hand away":         sam_loyalty +1                    (ends the scene)
#   BEAT A  "Show me" (she sends a picture): bethany_to_sam +2, sam_horny +1
#           "Tease her back":            nothing moves
#           "Just listen":               nothing moves
#   BEAT B  "And Alex?":                 sam_loyalty -1, sam_corruption +2, bethany_to_sam +1
#           "Our secret":                sam_corruption +2, bethany_to_sam +1
#           "Leave Alex out":            sam_loyalty +1
#   STEP 3  "Confess it":                sam_loyalty -1, sam_corruption +1, bethany_to_sam +3   (no one finishes; he steadies himself)
#           "Talk dirty back":           sam_loyalty -1, bethany_to_sam +2, sam_horny +2        (no one finishes)
#           "Slow down":                 sam_loyalty +1
#   MID, "Sometimes. Mostly one person": sam_loyalty -1, bethany_to_sam +1
#   MID, "I plead the fifth":            bethany_to_sam +1
#   MID, "I'm a one-woman man":          sam_loyalty +1
#   drink, "Name the time and place":    sam_loyalty -1, sam_corruption +2, bethany_to_sam +2
#   drink, "Maybe":                      sam_loyalty -1, sam_corruption +1, bethany_to_sam +1
#   drink, "Maybe not":                  sam_loyalty +1
# The drink answer is remembered as day2_beth_drink ("meet", "maybe" or "no").
# Her 01:00 chat reads these remembered choices: day2_beth_call ("answered"), _band, _match,
# _hi1, _mid, _s1 (step 1), _s2 (step 2), _s3 (step 3), _pics, _alex and _drink.
label bethany_call_day2:
    $ beth_pts = get_counter("bethany_to_sam")
    $ beth_band = "high" if beth_pts >= 6 else ("mid" if beth_pts >= 3 else "low")
    # What the 01:00 chat will remember: that he answered, and how interested she was.
    $ remember_choice("day2_beth_call", "answered")
    $ remember_choice("day2_beth_band", beth_band)
    $ beth_hi = (beth_band == "high")

    # How she opens: a little extra in the HIGH band.
    $ beth_hello = [
        them("Hey <sam_nk>, I'm not disturbing you, am I?" + (" :smirk:" if beth_hi else "")),
        choice([
            option("No, I'm just having lunch. How are you doing?",
                label="Just having lunch", value="lunch",
                change={"bethany_to_sam": 1},
                then=[
                    them("Well, that's cool. :smile:"),
                ]),
            option("Yeah, I'm kind of busy. What can I help you with?",
                label="Kind of busy", value="busy",
                change={"bethany_to_sam": -1},
                then=[
                    them("Oh! Sorry. I won't keep you long, promise."),
                ]),
        ]),
        them("I was just kinda bored and thought I'd see how you are."),
    ]
    if beth_hi:
        $ beth_hello = beth_hello + [
            them("Bored, and thinking about you. Mostly the second one. :smirk:"),
        ]

    # ------------------------------------------------------------------
    # THE LONG SCENE (HIGH band, after "I imagined you"). It is built from the bottom up,
    # because each step holds the next one: step 3, then Alex, then pictures, then step 2,
    # then step 1 (beth_long). Three pills at every step, the hottest one first.
    # ------------------------------------------------------------------

    # STEP 3: the end of the call. Confess / talk dirty back / slow down.
    # Nobody finishes at his desk on Day 2. At this point in the story Sam is still "straight-laced",
    # so the call peaks and then he steadies himself (the later chat teases him about it).
    $ beth_climax = [
        them("You're being very good at this, you know. Is there something you'd like to tell me before I let you go back to work?"),
        choice([
            option("I'm thinking about you, not her. God help me, I'm cheating on her in my head, <bethany_nk>.",
                label="Confess it", value="confess",
                change={"sam_loyalty": -1, "sam_corruption": 1, "bethany_to_sam": 3},
                then=[
                    them("Would you say it again? With my name on it this time. :drool:"),
                    me("I'm cheating on her in my head. With you, <bethany_nk>."),
                    them("And does it feel as good as you thought it would?"),
                    me("Worse. Better. I honestly can't tell."),
                    them("That's the best answer you could have given me. :smirk:", pause=4.0),
                    think("My pulse is so loud I'm sure the whole floor can hear it. I press my free hand flat on the desk and stare at the closed door."),
                    me("Give me a second. If I say another word, I'm going to do something stupid in my father's building."),
                    them("Take all the time you need, handsome. I'm not going anywhere. :devil:"),
                ]),
            option("Tunic halfway down, my hands on your waist. I'd have you up against that styling chair.",
                label="Talk dirty back", value="dirtyback",
                change={"sam_loyalty": -1, "bethany_to_sam": 2, "sam_horny": 2},
                then=[
                    them("Oh. There he is. The cocky one. :smirk:"),
                    them("Go on. Tell me exactly where your mouth is."),
                    me("On your neck. Then lower. Slowly. Until you can't stand."),
                    them("Fuck. I'm very glad I'm in the back room and not behind the front desk. :horny:", pause=4.0),
                    think("My heart is hammering. My hand is back on the arm of the chair, where it should have been all along. I'm not proud of how hard that was."),
                    them("God, you're good at that. :horny:"),
                    them("Take a breath with me, handsome. In, out. There. You can go back to being a respectable department head now."),
                ]),
            option("I should get back to work. I'm sorry, <bethany_nk>.",
                label="Slow down", value="slowdown",
                change={"sam_loyalty": 1},
                pause=4.0,
                then=[
                    think("I straighten my tie and look at the closed door as if it might open again. My hand has finally remembered whose it is."),
                    them("Sorry? You never have to apologize to me. :laughing: Caught red-handed. Almost. Next time, then."),
                ]),
        ], remember="day2_beth_s3"),
    ]

    # DAVE FROM ACCOUNTS: only the "Hard as a rock" route reaches this (it is the only route
    # where Sam's hand stays on his pants). Sam is the head of a department with his own office,
    # so the scene is a knock on the door, not an open-plan office. The 01:00 chat only mentions Dave
    # when this scene played (the "Slow down" route; see bethany_wa_day2).
    $ beth_dave = [
        them("You've gone quiet again. I'm taking that as a compliment. Is your hand still where I left it? :smirk:"),
        me("...Might be."),
        them("And the door's definitely shut?"),
        me("It's shut."),
        them("Mm. So how does it feel? My voice, your hand, your wife thinking her husband is hard at work. :devil:", pause=4.0),
        think("The leather chair creaks. My hand is pressing harder than I meant it to. That's the problem with hands. They have their own opinions."),
        me("It feels like a lot. It feels like I'm about to do something I can't take back."),
        them("That is the best thing you could have said to me, handsome. :horny:"),
        think("Two sharp knocks on the door. My hand is flat on the desk before my brain catches up."),
        them("What was that?"),
        me("Hold on. Someone's at the door."),
        think("The door opens a few inches and Dave from accounts pops his head round it, a folder under his arm."),
        think("\"Quick signature on the Q3 numbers, boss?\" Dave is a nice guy. Dave has the worst timing in the building."),
        me("Leave it on the corner of the desk, Dave. I'm on a call. I'll sign it in five."),
        think("He looks at my face, then at the phone, then at the folder. \"You okay? You look kind of flushed.\" \"Tough client. Thanks, Dave.\" He nods, sets the folder down and backs out. The door clicks shut."),
        them("Hah! Was that the poor man from accounts? He has no idea what he just walked in on. :laughing:"),
        them("Your voice went up about an octave, you know. I love that I did that. :smirk:"),
        me("Don't. I nearly died."),
        them("Nearly. I like nearly. Nearly is where all the best things happen."),
        them("Do you know what I'd do with an empty salon after hours? I'd lock the door, flip the sign, and sit you in my styling chair. Then I'd take my time. A lot of time. :sexy:"),
        me("<bethany_nk>..."),
        them("And afterwards you'd go home and kiss her, and you wouldn't be able to stop smiling. A little secret. A little piece of you that's mine. :smirk:"),
        me("God, that's so wrong."),
        them("I know. That's why you like it. :drool:", pause=4.0),
        think("She's right, and I hate that she's right. The guilt and the thrill are sitting on the same side of the desk."),
    ] + beth_climax

    # BEAT B: Alex. Does it feel like cheating on a friend too?
    $ beth_alex = [
        them("You're quiet. What's on your mind, <sam_nk>?"),
        choice([
            option("And Alex? You fuck him every week. How does this feel, behind his back?",
                label="And Alex?", value="alex",
                change={"sam_loyalty": -1, "sam_corruption": 2, "bethany_to_sam": 1},
                then=[
                    them("Oh, that's a sneaky one. :smirk:"),
                    them("Alex and I are friends who fuck. No promises. But you know the bro code. A man never touches his buddy's girl."),
                    them("That's what makes it dirty. You'd be fucking his Bethany, then going to the bar with him on Friday."),
                    me("Christ."),
                    them("Does that make you hard, or guilty? Be honest."),
                    me("Both. Again."),
                    them("That's my boy. :devil:"),
                ] + beth_dave),
            option("Promise you'll never tell Alex.",
                label="Our secret", value="secret",
                change={"sam_corruption": 2, "bethany_to_sam": 1},
                then=[
                    them("Cross my heart. Our dirty little secret. :sexy:"),
                ] + beth_dave),
            option("Leave Alex out of this. I like him.",
                label="Leave Alex out", value="noalex",
                change={"sam_loyalty": 1},
                then=[
                    them("Fair. Loyal to your friends. I like that. Back to you then."),
                ] + beth_dave),
        ], remember="day2_beth_alex"),
    ]

    # BEAT A: Sam fights back. He asks for a picture.
    $ beth_fightback = [
        them("Hold that thought."),
        me("No. Your turn."),
        choice([
            option("Your turn. I want a picture. Right now. Tunic undone.",
                label="Show me", value="show",
                change={"bethany_to_sam": 2, "sam_horny": 1},
                then=[
                    them("Oh, the little rabbit grows teeth. :laughing:"),
                    them("Fine. You've earned this one, handsome."),
                    them_pic_note("Bethany in a mirror selfie in the back room of her salon, her work tunic open down to her bra, one strap slipping off her shoulder, grinning at the camera", "Happy now? :smirk:"),
                    me("Fuck. Very. Don't stop.", pause=4.0),
                    think("She is in the back room of a hair salon in a bra, and I'm in my office with the door closed and half the floor on the other side of it. How is this my life?"),
                ] + beth_alex),
            option("Is this how you get all your clients to book a second appointment?",
                label="Tease her back", value="tease",
                then=[
                    them("Only the ones who can't stop thinking about my scissors. :wink:"),
                    me("That's the worst line I've ever heard. Do go on."),
                ] + beth_alex),
            option("I'd rather just listen to you.",
                label="Just listen", value="listen",
                then=[
                    them("Then I'll do the talking. :devil:"),
                ] + beth_alex),
        ], remember="day2_beth_pics"),
    ]

    # STEP 2: the hand on his pants. Sam has his own office; the door is closed.
    $ beth_hand = [
        them("Good. So sit back for me, and tell me: what is your wife doing right now?"),
        me("I don't know. Work, I guess. Why?"),
        them("Because she thinks her husband is hard at work. And he's got me in his ear instead. :devil:"),
        them("Does that make you feel guilty, <sam_nk>? Or does it turn you on?", pause=4.0),
        think("Both. Fuck, both. And the second one is winning."),
        me("...Turns me on."),
        them("Mm. Would you say it properly?"),
        me("It turns me on, <bethany_nk>. Knowing she'd hate this."),
        them("She would. She'd hate that you can feel my voice from across town. The door's shut, isn't it? I think you could rest a hand on your pants. Just resting there, nothing more. Tell me what you feel.", pause=4.0),
        think("I tell myself I'm only resting it there. My hand knows better."),
        choice([
            option("I'm... hard as a rock.",
                label="Hard as a rock", value="hard",
                change={"bethany_to_sam": 1, "sam_horny": 1},
                then=[
                    them("Of course you are. A married man at his desk, hard for the girl who isn't his wife. That's so fucking dirty. I love it. :horny:"),
                ] + beth_fightback),
            option("It's resting there. That's all I'm doing.",
                label="Hand on top", value="resting",
                change={"sam_horny": 1},
                then=[
                    them("Liar. You're pressing. I can hear it in your breathing. :smirk:"),
                    them("Fine, stay good. But I'd like you walking around this afternoon knowing what I made you want."),
                ]),
            option("No. This is wrong. I'm taking my hand away.",
                label="Take my hand away", value="handaway",
                change={"sam_loyalty": 1},
                then=[
                    them("Mm. The guilt's loud in you today, isn't it? It's kind of sweet. :smile:"),
                    them("Fine, I'll behave. For now."),
                ]),
        ], remember="day2_beth_s2"),
    ]

    # STEP 1: the long scene starts here. Give in / keep talking / not at work.
    $ beth_long = [
        them("Mm. Would you say that again? Slowly this time?"),
        me("It wasn't her face I saw. It was your mouth."),
        them("Where are you right now, <sam_nk>?"),
        me("At work. At my desk."),
        them("Is anyone near you right now? Can anyone see your hands?"),
        choice([
            option("No. My door's shut and everyone's at lunch. Go on... tell me everything.",
                label="Give in", value="givein",
                change={"sam_loyalty": -1, "sam_corruption": 1, "bethany_to_sam": 3},
                then=beth_hand),
            option("Not here, the whole floor is out there. But keep talking. :smirk:",
                label="Keep talking", value="talk",
                change={"sam_loyalty": -1, "bethany_to_sam": 2, "sam_horny": 2},
                then=[
                    them("Oh, you tease. Fine. I'll talk, and you can sit very still at that desk. :devil:"),
                    them("I'm thinking about your hands. About what they'd do to me if you ever got me alone in a room with a lock on the door."),
                    them("I'd make you wait, you know. Make you beg a little. And then I'd let you do absolutely everything. :sexy:"),
                    me("You're going to make me walk funny when I stand up."),
                    them("Good. I'd like you to think of me when you do. :wink:"),
                ]),
            option("Not at work. I can't risk it.",
                label="Not at work", value="careful",
                change={"sam_loyalty": 1},
                then=[
                    them("Always so careful. It's kind of sweet. :smile:"),
                    them("Maybe I like a man who needs a little persuading."),
                ]),
        ], remember="day2_beth_s1"),
    ]

    # Which Day 1 night Sam had (remembered as day1_sex_emma): "yes" = Wife path (he went upstairs
    # after the match), anything else = Football path (he stayed for the second half and Emma gave
    # him the cold shoulder). The match question, her follow-ups and the 01:00 openers all change with it.
    $ beth_wife_path = remembered_choice_is("day1_sex_emma", "yes")

    # What she asks after "extra energy", by band and by path.
    if beth_band == "high" and beth_wife_path:
        $ beth_after_energy = [
            them("Hmm. I bet you did. :smirk:"),
            them("But tell me, when she was sucking your cock... were you looking at her, or imagining me?"),
            choice([
                option("Honestly? I closed my eyes. And it wasn't her face I saw.",
                    label="I imagined you", value="imagined",
                    change={"sam_loyalty": -1, "sam_corruption": 1, "bethany_to_sam": 3},
                    then=beth_long),
                option("And here we go again. You're taking my concentration away. :laughing:",
                    label="You're distracting me", value="distract",
                    change={"bethany_to_sam": 1},
                    then=[
                        them("Oh, now don't get all excited, we're just having some fun. Bet you aren't bored now, are you? :wink:"),
                        me("No. I certainly am not bored."),
                    ]),
                option("Listen, <bethany_nk>, I love flirting, but I don't cheat on my wife. I almost lost control once before, and it nearly cost me everything.",
                    label="Never again", value="loyal",
                    change={"sam_loyalty": 1, "bethany_to_sam": -1},
                    then=[
                        them("Almost lost control. Mm. Now I really want to know what that looked like. :smirk:"),
                        me("It's not a story I tell, and I'd rather not repeat it."),
                        them("Keep it, then. I'll just have to find out what makes you tick. :wink:"),
                        me("Oh, I'm not a complicated man at all, <bethany_nk>."),
                        them("Oh, I don't know. I already get a feeling you're not at all what you seem. :smirk:"),
                    ]),
            ], remember="day2_beth_hi1"),
        ]
    elif beth_band == "high":
        $ beth_after_energy = [
            them("Hmm. Extra energy, and a wife who isn't talking to you. Nowhere to put it. :smirk:"),
            them("But tell me, when you were supposed to be watching that game... were you thinking about her, or about me?"),
            choice([
                option("Honestly? I couldn't tell you the score. And it wasn't her face I kept seeing.",
                    label="I imagined you", value="imagined",
                    change={"sam_loyalty": -1, "sam_corruption": 1, "bethany_to_sam": 3},
                    then=beth_long),
                option("And here we go again. You're taking my concentration away. :laughing:",
                    label="You're distracting me", value="distract",
                    change={"bethany_to_sam": 1},
                    then=[
                        them("Oh, now don't get all excited, we're just having some fun. Bet you aren't bored now, are you? :wink:"),
                        me("No. I certainly am not bored."),
                    ]),
                option("Listen, <bethany_nk>, I love flirting, but I don't cheat on my wife. I almost lost control once before, and it nearly cost me everything.",
                    label="Never again", value="loyal",
                    change={"sam_loyalty": 1, "bethany_to_sam": -1},
                    then=[
                        them("Almost lost control. Mm. Now I really want to know what that looked like. :smirk:"),
                        me("It's not a story I tell, and I'd rather not repeat it."),
                        them("Keep it, then. I'll just have to find out what makes you tick. :wink:"),
                        me("Oh, I'm not a complicated man at all, <bethany_nk>."),
                        them("Oh, I don't know. I already get a feeling you're not at all what you seem. :smirk:"),
                    ]),
            ], remember="day2_beth_hi1"),
        ]
    elif beth_band == "mid":
        $ beth_after_energy = [
            them("Hah! Someone's feeling cocky. Lucky wife. :wink:" if beth_wife_path else "Hah! A man with extra energy and nowhere to put it. Poor baby. :wink:"),
            them("Tell me honestly, do you ever think of anyone else when you're supposed to be thinking of her?"),
            choice([
                option("Sometimes. Mostly one person.",
                    label="Sometimes. Mostly one person", value="sometimes",
                    change={"sam_loyalty": -1, "bethany_to_sam": 1},
                    then=[
                        them("Ooh. Mostly one person. Should I guess who? :smirk:"),
                    ]),
                option("I plead the fifth. :laughing:",
                    label="I plead the fifth", value="fifth",
                    change={"bethany_to_sam": 1},
                    then=[
                        them("The fifth! That's a yes, then. :laughing:"),
                    ]),
                option("No. I'm a one-woman man these days.",
                    label="One-woman man", value="loyal",
                    change={"sam_loyalty": 1},
                    then=[
                        them("Ha. Fair play. That's sweet, really. :smile:"),
                    ]),
            ], remember="day2_beth_mid"),
        ]
    else:
        $ beth_after_energy = [
            them("Okay, too much information! :laughing: Glad you had a good one." if beth_wife_path else "Aw, a sulky wife and a happy team. That's a mixed night. :laughing:"),
        ]

    # The three answers to "how was the match?". Sam WATCHED the game on TV (he did not play in it).
    # Bethany's "did you score?" is a double meaning, and she jokes that she herself is easy to score with.
    # The three answers differ by path; the first one is always value "energy" (it opens the hot routes).
    if beth_wife_path:
        $ beth_match_options = [
            option("We won. Then I went upstairs and my wife celebrated with me. I had extra energy from somewhere. :smirk:",
                label="We won, my wife celebrated", value="energy",
                change={"bethany_to_sam": 2, "sam_horny": 1},
                then=beth_after_energy),
            option("We won. And I scored too. Twice. Don't tell anyone how smug I am about it. :wink:",
                label="We won, and I scored twice", value="twice",
                change={"bethany_to_sam": 1},
                then=[
                    them("Twice! Look at you. :laughing:" if not beth_hi else "Twice? Greedy. I like a man who finishes what he starts. :smirk:"),
                ]),
            option("We won. Sore throat from yelling at the TV, but a good night. Thanks for asking.",
                label="We won", value="won",
                then=[
                    them("Aw, good. I'm glad you had a good night. :smile:"),
                ]),
        ]
    else:
        $ beth_match_options = [
            option("We won. My wife isn't speaking to me because of it, so I've got a lot of extra energy and nowhere to put it. :smirk:",
                label="We won, in the doghouse, extra energy", value="energy",
                change={"bethany_to_sam": 2, "sam_horny": 1},
                then=beth_after_energy),
            option("We won. The cold shoulder at home was worth it. Don't tell anyone how smug I am about it. :wink:",
                label="We won, the cold shoulder was worth it", value="twice",
                change={"bethany_to_sam": 1},
                then=[
                    them("A cold shoulder? Poor baby. :laughing:" if not beth_hi else "Her loss. A man who's that good at winning deserves better than a cold shoulder. :smirk:"),
                ]),
            option("We won. Sore throat from yelling at the TV, but a good night. Thanks for asking.",
                label="We won", value="won",
                then=[
                    them("Aw, good. I'm glad you had a good night. :smile:"),
                ]),
        ]
    $ beth_match = [
        them("So how was the match? Did you score? :wink:"),
    ] + ([
        them("Asking for a friend. I'm told I'm very easy to score with. :smirk:"),
    ] if beth_band != "low" else []) + [
        choice(beth_match_options, remember="day2_beth_match"),
    ]

    # Everyone gets the drink question.
    $ beth_drink = [
        them("So, have you had any thoughts about that drink with me? Just a drink. No sex. Promise. :drool:" if beth_band != "low" else "So, how about that drink? Just a drink, to say hi properly. :smile:"),
        choice([
            option("Thursday. Seven. Somewhere nobody knows us.",
                label="Name the time and place", value="meet",
                change={"sam_loyalty": -1, "sam_corruption": 2, "bethany_to_sam": 2},
                then=[
                    them("Thursday. Seven. I'll text you where. Wear the shirt that makes you look dangerous. :kiss:"),
                ]),
            option("Maybe.",
                label="Maybe", value="maybe",
                change={"sam_loyalty": -1, "sam_corruption": 1, "bethany_to_sam": 1},
                then=[
                    them("Maybe's a very good word. I'll take maybe. :wink:"),
                ]),
            option("Maybe not.",
                label="Maybe not", value="no",
                change={"sam_loyalty": 1},
                then=[
                    them("Oh. Okay. :sad: Well, the offer stays open. You know where I am."),
                ]),
        ], remember="day2_beth_drink"),
        them("Go on, back to work. Be good... or don't. :wink:"),
    ]

    $ play_call(beth_hello + beth_match + beth_drink)
    jump d2_after_bethany_call


##############################################################################
# CHAT 2 OF 4 | 13:41 | SAM DID NOT ANSWER (he pressed red, or let it ring out)
##############################################################################
label bethany_chat_day2_missed:
    $ current_contact = "bethany"
    $ current_status = "online"
    $ play_chat([
        them("hey sorry <sam_nk>, I guess you are busy, maybe call me back later?"),
    ])
    jump d2_after_bethany_call


##############################################################################
# CHAT 3 OF 4 | 01:00 | SHE MESSAGES SAM AFTER EMMA HAS GONE TO SLEEP
##############################################################################
# Day 2, 01:00. She remembers the lunchtime call. At the start the chat works out HOW FAR
# the call went (b_level) from the choices the call remembered:
#   1  missed        Sam did not answer (she only messaged him)
#   2  friendly      he answered, and it stayed light (or he said "we won" / "scored twice")
#   3  teasing       he answered at the middle interest level
#   4  backed away   high interest, but he stayed loyal or pulled back
#   5  heated        high interest, he got hot but stopped (Keep talking / Hand on top / Slow down)
#   6  peak          high interest, he went to the end of the call (Confess it / Talk dirty back). Nobody finishes.
# Levels 5 and 6 are "hot": they get the aftermath. The heavier steps (the panties raid, the
# naked picture and the "sex" decision) only play once Sam's corruption has climbed far enough
# (beth_panties_at and beth_sex_at, set in the chat). On Day 2 he is still straight-laced, so he gets
# the softer picture exchange instead.
# EVERY opener below is keyed to the route Sam took, never just to the level, and Dave is only
# mentioned on the "Slow down" route (the only route where the Dave scene played).
# The call's choices are remembered as day2_beth_call, _band, _match, _hi1, _mid, _s1, _s2,
# _s3, _pics, _alex and _drink (see bethany_call_day2).
#
# THE STATS HERE (what the code moves. "interest" is bethany_to_sam)
#   dress (day2_beth_dress):
#     Hot  "Closer angle, please":        sam_loyalty -1, bethany_to_sam +2, sam_horny +2
#     Warm "Hard to tell, but a good match": bethany_to_sam +1
#     Safe "Lovely color, where's the party?": nothing moves
#   Thursday (day2_beth_thursday, only if he named a time at the drink):
#     "He'll be furious, I love it":      sam_corruption +1
#     "Alex will kill me":                sam_corruption +1
#     "We shouldn't do this to him":      nothing moves
#   alone (day2_beth_alone):
#     Hot  "Alone, in the dark, thinking about trouble": sam_loyalty -2, sam_corruption +1, bethany_to_sam +2
#          and then the cheat talk (day2_beth_cheat):
#            Hot  "It feels wrong, and I can't stop":    sam_loyalty -3, sam_corruption +2, bethany_to_sam +2
#            Warm "Like getting away with something":    sam_loyalty -2, sam_corruption +1, bethany_to_sam +1
#            Safe "I should go to bed":                  sam_loyalty +1
#     Warm "Couldn't switch off":                        sam_loyalty -1, bethany_to_sam +1
#     Safe "I'm about to follow her to bed":             sam_loyalty +1
#   (levels 1 to 4) picture (day2_beth_pic):
#     Hot  "Send her the picture":        sam_loyalty -2, sam_corruption +1, bethany_to_sam +3
#     Warm "Not tonight, ask nicely tomorrow": bethany_to_sam +1
#     Safe "I can't, she knows my passcode":   nothing moves
#   (levels 5 and 6, instead of the picture) THE PANTIES (day2_panties):
#     "Fetch them":                       sam_loyalty -2, sam_corruption +4, sam_horny +3
#     "Just describe it":                 sam_loyalty -1
#     "No, that's Emma's":                sam_loyalty +1
#       the picture (day2_panties_pic):
#         "Send it":                      sam_loyalty -2, sam_corruption +2, bethany_to_sam +3, he comes (orgasm "sam")
#         "Describe it":                  sam_horny +1
#         "I can't, the flash":           sam_loyalty +1, he finishes alone (orgasm "sam")
#       what he does with them (day2_panties_fate):
#         "Keep them":                    sam_corruption +2, bethany_to_sam +2, emma_suspicion +1
#         "Rinse them now":               emma_suspicion +1
#         "Back in the basket":           emma_suspicion +3
#   AFTERMATH (levels 5 and 6): Sam asks her for a picture and she chooses it from her
#   interest in him (beth_pic_naked = 30 and beth_pic_topless = 20, set in the label):
#     naked (30 or more, and sam_corruption at beth_sex_at): he decides to meet her for sex
#                  (day2_beth_decision = "sex"): sam_loyalty -3, sam_corruption +3, sam_horny +2
#     topless (20 to 29): he asks for a drink ("drink"): sam_loyalty -1, sam_corruption +1
#     underwear (under 20): he asks for a drink ("drink"): sam_loyalty -1
# FLAGS for later days: day2_panties ("took", "describe" or "no"), day2_panties_pic,
# day2_panties_fate ("keep", "rinsed" or "basket"), day2_beth_thursday, day2_beth_decision ("sex" or "drink").
label bethany_wa_day2:
    $ current_contact = "bethany"
    $ current_status = "online"

    # ----- what happened on the call -----
    python:
        b_match = remembered_choice("day2_beth_match")
        # A save made before the call remembered these: if he played the call at all,
        # the "did you score?" answer exists, so he answered.
        b_call  = remembered_choice("day2_beth_call")
        if b_call is None:
            b_call = "answered" if b_match is not None else "missed"
        b_band  = remembered_choice("day2_beth_band")
        if b_band is None:
            if remembered_choice("day2_beth_hi1") is not None:
                b_band = "high"
            elif remembered_choice("day2_beth_mid") is not None:
                b_band = "mid"
            else:
                b_band = "low"
        b_s1    = remembered_choice("day2_beth_s1")
        b_s2    = remembered_choice("day2_beth_s2")
        b_s3    = remembered_choice("day2_beth_s3")
        b_drink = remembered_choice("day2_beth_drink")
        b_alex  = remembered_choice("day2_beth_alex")
        b_pics  = remembered_choice("day2_beth_pics")
        if b_call != "answered":
            b_level = 1
        elif b_match != "energy" or b_band == "low":
            b_level = 2
        elif b_band == "mid":
            b_level = 3
        elif b_s3 in ("confess", "dirtyback"):
            b_level = 6
        elif b_s1 == "talk" or b_s2 == "resting" or b_s3 == "slowdown":
            b_level = 5
        else:
            b_level = 4
        b_hot = (b_level >= 5)
        # Wife path (he went upstairs on Day 1) or Football path (he stayed for the second half).
        b_wife = remembered_choice_is("day1_sex_emma", "yes")

    # ----- how she opens -----
    if b_level == 1:
        $ beth_open = [
            them("Hey handsome. I rang you at lunch and you didn't pick up. Avoiding me? :wink:"),
            me("I was working. Some of us have to."),
            them("Mm. Working. I wanted to hear your voice. Now I'll have to settle for text."),
        ]
    elif b_level == 2:
        $ beth_open = [
            them("Hey you. Sorry for ringing you at lunch. You must think I'm a stalker. :laughing:"),
            me("A friendly one."),
            them("Hah. Mostly friendly. :wink:"),
        ]
    elif b_level == 3 and b_wife:
        $ beth_open = [
            them("Hey handsome. Still thinking about your cocky little speech at lunch. 'Lucky wife.' Is she? :wink:"),
            me("Ask her tomorrow."),
            them("Oh, I will. In my own special way."),
        ]
    elif b_level == 3:
        $ beth_open = [
            them("Hey handsome. Still thinking about 'extra energy and nowhere to put it.' Did she thaw out? :wink:"),
            me("Ask me tomorrow."),
            them("Oh, I will. In my own special way."),
        ]
    elif b_level == 4:
        $ beth_open = [
            them("Hey handsome. I was a bit much at lunch, wasn't I? You went all noble on me. :wink:"),
            them("I respect that. I'd also quite like to corrupt it."),
            me("Of course you would."),
        ]
    elif b_level == 5 and b_s3 == "slowdown":
        # Only this route played the Dave scene, so only this route mentions him.
        $ beth_open = [
            them("Hey handsome. Did Dave get his signature? :smirk:"),
            me("Five minutes later. He's none the wiser."),
            them("And you sent me back to my scissors with nothing but a sorry. Honorable. Annoying. :wink:"),
        ]
    elif b_level == 5 and b_s2 == "resting":
        $ beth_open = [
            them("Hey handsome. Did you manage to concentrate after lunch? You went very quiet in a very interesting way. :smirk:"),
            me("I had a three o'clock meeting. It didn't go well."),
            them("Good. I'd like to think I was sitting in it with you. :devil:"),
        ]
    elif b_level == 5:
        $ beth_open = [
            them("Hey handsome. Did you manage to walk normally after lunch? I smiled for an hour. :smirk:"),
            me("I stayed in my chair until two."),
            them("A man who thinks ahead. Tell me you thought about it all afternoon."),
            me("Every minute."),
        ]
    elif b_s3 == "confess":
        $ beth_open = [
            them("Hey. I've got your voice on a loop. 'I'm cheating on her in my head.' Fuck. I played it back all the way home. :horny:"),
            me("I walked around with a jacket in front of me for twenty minutes."),
            them("Did you need the men's room? :smirk:"),
            me("Cold water. A lot of cold water."),
        ]
    else:
        $ beth_open = [
            them("Hey. Still thinking about my styling chair. You were very specific. :smirk:"),
            me("I'm told I have a gift."),
            them("You have a mouth, that's for sure. Did you need a cold shower afterwards? :devil:"),
            me("Cold water. A lot of cold water."),
        ]

    # ----- what she remembers from the call (only the parts that happened) -----
    $ beth_back = []
    if b_drink == "meet":
        $ beth_back = beth_back + [
            them("And Thursday. I've canceled Alex. Told him I had a client who wouldn't leave. A hair emergency. :devil:", pause=4.0),
            think("I'm the hair emergency. I've just taken my best friend's Thursday off him."),
            choice([
                option("He'll be furious. God, I love that.",
                    label="He'll be furious, I love it", value="thrill",
                    change={"sam_corruption": 1},
                    then=[
                        them("Mm. A boy who likes winning. Even from his buddy. :smirk:"),
                    ]),
                option("Alex is going to kill me, you know.",
                    label="Alex will kill me", value="scared",
                    change={"sam_corruption": 1},
                    then=[
                        them("Alex will sulk. And then he'll get over it. Men like him always do."),
                    ]),
                option("Maybe we shouldn't do this to him.",
                    label="We shouldn't do this to him", value="guilty",
                    then=[
                        them("Too late for that, handsome. You already said yes. :wink:"),
                    ]),
            ], remember="day2_beth_thursday"),
        ]
    elif b_drink == "maybe":
        $ beth_back = beth_back + [them("Still on 'maybe'? Maybe is a start, handsome. :wink:")]
    elif b_drink == "no":
        $ beth_back = beth_back + [them("After all that, you still said no to the drink. I'm hurt. And intrigued. :sad:")]
    if b_pics == "show":
        $ beth_back = beth_back + [them("Delete that picture of me in the salon. Or don't. I won't tell. :wink:")]
    if b_alex == "alex":
        $ beth_back = beth_back + [them("You asked how it felt, doing it behind Alex's back. Honest answer? It's half of why I like it.")]
    elif b_alex == "secret":
        $ beth_back = beth_back + [them("Our secret's safe. Cross my heart.")]
    elif b_alex == "noalex":
        $ beth_back = beth_back + [them("You told me to leave Alex out. And then you kept talking to me anyway. :smirk:")]

    # ----- the story of the evening (Sam's white lie to Alex) -----
    if remembered_choice("day2_alex_lie") == "hot":
        $ beth_lie = [
            them("So. <alex_nk> asked me something funny tonight. He asked if I'd said he's 'good in the sack, but uglier than a dead dog'."),
            them("I did NOT say that, <sam_nk>. :laughing: I said he was lovely. Lovely! You made up a whole quote about me."),
            me("In my defense, it was a very good quote."),
            them("It was! And you lied to your best friend, to cover for me. That's very naughty. :devil:"),
            them("I like a man who lies well. It means he's got practice. :smirk:"),
        ]
    elif remembered_choice("day2_alex_lie") == "warm":
        $ beth_lie = [
            them("<alex_nk> told me you said I'd been saying nice things about him. :laughing:"),
            them("Did I? I don't remember saying anything about him. I remember saying plenty about YOU. :wink:"),
            me("A man's allowed one white lie."),
            them("You lied to your best friend to protect me. That's the sexiest thing anyone's done all week."),
        ]
    else:
        $ beth_lie = [
            them("<alex_nk> says you told him we barely spoke. Barely spoke? :laughing: We were talking about your abs!"),
            me("I panicked. He's my friend."),
            them("You panicked and lied. Mm. I like that. A man who feels guilty is a man who's thinking about it. :smirk:"),
        ]

    # ----- the AFTERMATH (levels 5 and 6 only): the come-down, the final message, her picture -----
    # She decides what to send from how much she wants him (her interest at this moment).
    # beth_pic_naked and beth_pic_topless are the two numbers to change if you want it
    # easier or harder to earn: naked at or above the first, topless at or above the second,
    # underwear below that.
    $ beth_pic_naked = 30
    $ beth_pic_topless = 20
    # PACING GATES. These two numbers are Sam's corruption (0 to 100). On Day 2 he is still
    # "straight-laced" (under 25), so the heavier steps below stay locked until a later day, when his
    # corruption has climbed far enough. Lower the numbers to unlock them sooner, raise them to hold them back.
    #   beth_panties_at: the basket raid and the panties scene (otherwise he gets the softer picture exchange)
    #   beth_sex_at:      the naked picture and "I want to fuck you" (otherwise the most she sends is topless and he asks for a drink)
    $ beth_panties_at = 25
    $ beth_sex_at = 50
    $ beth_panties_ok = (get_counter("sam_corruption") >= beth_panties_at)
    $ beth_sex_ok = (get_counter("sam_corruption") >= beth_sex_at)
    $ aft_naked = [
        them("Let me see... yes. I think you've earned the lot. :horny:"),
        them_pic_note("Bethany completely naked on her bed, one knee raised, her fingers pressed between her legs, her head back and her lips parted, looking straight into the camera", "That's what you've earned. All of me. :fire:", pause=4.0),
        think("Fuck. Fuck. She's completely naked, touching herself, and she's looking at me. At me."),
        think("And just like that every argument I had is gone. Eighteen years, two women, one rule. It all burns off."),
        me("Not a drink, Beth. I want to fuck you. When and where, you choose. No more pretending."),
        them("Say that again."),
        them("No. Don't. I've already read it six times. :horny:"),
        them("I'm grinning at my phone like an idiot, <sam_nk>. In bed. In the dark. Alone."),
        them("Do you know how long I've wanted to hear you say that? Since the very first message."),
        them("A married man, fucking his best friend's side piece. I'm going to be so fucking bad, and I've never wanted anything more. :fire:"),
        them("Somewhere with a lock, a big bed and no clocks. I'm going to ruin you, handsome. Slowly. Thoroughly."),
        them("And don't you dare change your mind. Or I'll tell Alex you called me beautiful. :devil:"),
        me("Just don't tell him I'm going to creampie you."),
        them("Oh, you fucking didn't just say that, you dirty bastard. :horny:"),
        them("Well, that's me set for another hour. I hope my vibrator has fresh batteries in it. :kiss:", pause=4.0),
        think("I've said it. In words. To her. There's no taking it back, and I don't want to."),
        think("Nobody has been this happy about anything I've done in years. And that's the most dangerous part."),
    ]
    $ aft_topless = [
        them("Hmm. Not the whole thing yet. But you've earned the top half. :wink:"),
        them_pic_note("Bethany topless on the edge of her bed, her bare breasts cupped in her own hands, a teasing smile at the camera", "Half of me. The other half takes a drink. :smirk:", pause=4.0),
        think("God, she's beautiful. And she's holding the rest back on purpose. She's making me want it."),
        me("Let's have that drink, Beth. Properly. Just us."),
        them("A drink. Mm. I'll order something strong. :kiss:", pause=4.0),
        think("A drink. That's all I've agreed to. That's what I keep telling myself."),
    ]
    $ aft_underwear = [
        them("Let's start slowly, handsome. You haven't quite earned the rest. :wink:"),
        them_pic_note("Bethany in matching black lace underwear on her bed, one hip tilted towards the camera, her hair loose over her shoulder", "A little something to dream about. :sexy:", pause=4.0),
        think("Black lace. A teasing smile. And an invitation I'm very much not going to refuse."),
        me("Let's have that drink, Beth. Properly. Just us."),
        them("A drink. Good. I'll wear something worth taking off. :devil:", pause=4.0),
        think("A drink. That's all I've agreed to. That's all."),
    ]
    if beth_sex_ok:
        $ aft_decision = [
            them("Oh, you want me to choose? Dangerous. :devil:"),
            them("Hmm. Let me see how much you've earned, handsome."),
            if_counter("bethany_to_sam", at_least=beth_pic_naked,
                then=aft_naked,
                otherwise=[
                    if_counter("bethany_to_sam", at_least=beth_pic_topless,
                        then=aft_topless,
                        otherwise=aft_underwear),
                ]),
        ]
    else:
        # Not far enough along yet: the most she sends is topless, and he only asks for a drink.
        $ aft_decision = [
            them("Oh, you want me to choose? Dangerous. :devil:"),
            them("Hmm. Let me see how much you've earned, handsome."),
            if_counter("bethany_to_sam", at_least=beth_pic_topless,
                then=aft_topless,
                otherwise=aft_underwear),
        ]
    $ aft_body = [
        think("The chat goes quiet. And so do I. The only light in the room is the phone, and it's shaking in my hand."),
        think("Eighteen years with Emma. Two women in my whole life. One of them was Tammy, once, years ago, at one of Emma's birthday parties. We both swore never again."),
        think("And now this. Not a slip. Not a drunken accident. A choice I keep making, one message at a time."),
        think("So what do I actually want? I honestly can't tell. So I do the one thing I know how to do. I ask her."),
        me("Hey <bethany_nk>, I have a serious decision to make here and, if I'm honest, I need some encouragement. Send me your picture. You choose what it shows. :smirk:"),
    ] + aft_decision
    $ aft_light = ([
        them("Naughty boy! But I like you. :kiss:"),
        them("Good night, handsome. Kiss your wife for me."),
    ] + aft_body) if b_hot else [
        them("Naughty boy! But I like you. :kiss:"),
        them("Good night, handsome. Kiss your wife for me.", pause=4.0),
        think("That woman is trouble. And I haven't said no once."),
    ]

    # ----- the PANTIES (levels 5 and 6): what he does with them -----
    $ pan_fate = [
        them("Now you've got a problem, handsome. Where are you going to hide them?"),
        them("Or don't hide them. Keep them. Bring them to me, and I'll wear them for you when we have that drink together. :devil:", pause=4.0),
        think("Her wearing my wife's panties. The thought of it is obscene. I should be disgusted. I'm not."),
        choice([
            option("I'll keep them. For you.",
                label="Keep them", value="keep",
                change={"sam_corruption": 2, "bethany_to_sam": 2, "emma_suspicion": 1},
                then=[
                    them("Good boy. Hide them somewhere she'd never look. :sexy:", pause=4.0),
                    think("A pair of my wife's panties, in the bottom of my gym bag, and a date with Alex's piece on the side. What have I turned into?"),
                ]),
            option("I'll rinse them in the sink now.",
                label="Rinse them now", value="rinsed",
                change={"emma_suspicion": 1},
                then=[
                    them("Careful. Wet panties in the morning raise questions. :wink:", pause=4.0),
                    think("The tap sounds like a waterfall in the silent house. They'll still be damp by morning."),
                ]),
            option("I'll put them back in the basket.",
                label="Back in the basket", value="basket",
                change={"emma_suspicion": 3},
                then=[
                    them("Brave. Or stupid. She does the laundry, doesn't she? :laughing:", pause=4.0),
                    think("They're still covered in my come, and I've just buried them in the laundry. What the fuck have I done?"),
                ]),
        ], remember="day2_panties_fate"),
    ] + ([
        them("Good night, handsome. Kiss your wife for me."),
    ] + aft_body if b_hot else [])

    $ pan_pic = [
        them("Wrap them round your cock. Slowly. Then send me a picture so I can watch. I'll send you mine."),
        choice([
            option("Here. It's all for you.",
                label="Send it", value="send",
                send=me_pic_note("Sam on the dark couch, his wife's panties wrapped round his hard cock, his hand tight over them, no face in the shot"),
                change={"sam_loyalty": -2, "sam_corruption": 2, "bethany_to_sam": 3, "orgasm": "sam"},
                then=[
                    them_pic_note("Bethany in bed, one hand between her legs, her head back on the pillow and her lips parted, the sheet kicked to the floor", "This is what you do to me. :horny:"),
                    them("Oh my fucking God. Your wife's panties, and you're hard in them."),
                    me("I'm going to come, Beth."),
                    them("Do it. Into them. Make a mess of them. Make them ruined. :fire:", pause=4.0),
                    think("I come hard into my wife's panties, biting my arm so I don't wake her."),
                    them("Oh fuck. You didn't. Tell me you didn't. ...You did. :horny:"),
                ] + pan_fate),
            option("I'll describe it instead.",
                label="Describe it", value="describe",
                change={"sam_horny": 1},
                then=[
                    me("Tight. Soft. Wet with me. I can't send it, but I can tell you every second."),
                    them("Fine. Tell me. I'm listening. All of it. :devil:", pause=4.0),
                    think("I tell her. And she listens. And my voice breaks twice."),
                    them("Good night, handsome. Kiss your wife for me."),
                ] + aft_body if b_hot else []),
            option("I can't, there's the camera flash.",
                label="I can't, the flash", value="no",
                change={"sam_loyalty": 1, "orgasm": "sam"},
                then=[
                    them("Hah. Cautious. I like that you're thinking. :wink:"),
                    them("Fine. Finish for me anyway, handsome. I'll wait.", pause=4.0),
                    think("I finish alone in the dark with a pair of my wife's panties in my fist. I've never felt so guilty and so alive."),
                    them("Good night, handsome. Kiss your wife for me."),
                ] + aft_body if b_hot else []),
        ], remember="day2_panties_pic"),
    ]

    $ pan_fetch = [
        think("I creep past the bedroom door. Emma's breathing is slow and warm. The basket lid is loud. I take the first pair my hand finds and I hate how fast my heart is going."),
        me("I've got them."),
        them("Tell me what they feel like."),
        me("Soft. They smell of her."),
        them("Good. Keep going. Now sit back on the couch."),
    ] + pan_pic

    $ beth_panties = [
        them("Listen carefully. Is there a laundry basket in your house?"),
        me("Upstairs, in the bathroom. Why?"),
        them("Because you're going to fetch me something of hers. A pair of her panties. Whichever she wore today.", pause=4.0),
        think("She's asking me to... Jesus Christ."),
        choice([
            option("Don't move. Give me two minutes.",
                label="Fetch them", value="took",
                change={"sam_loyalty": -2, "sam_corruption": 4, "sam_horny": 3},
                then=pan_fetch),
            option("Not hers. That's a step too far. Tell me what you'd do instead.",
                label="Just describe it", value="describe",
                change={"sam_loyalty": -1},
                then=[
                    them("Mm. A line. I like a man with a line. I'll cross it for you later."),
                    them("For now, I'll just tell you where my hands are. :devil:", pause=4.0),
                    think("She tells me. Slowly. And I listen like a man at his own trial."),
                    them("Good night, handsome. Kiss your wife for me."),
                ] + aft_body if b_hot else []),
            option("No. That's Emma's. I can't.",
                label="No, that's Emma's", value="no",
                change={"sam_loyalty": 1},
                then=[
                    them("Fair line. I like a man who has one."),
                    them("But you'll cross it eventually. They all do. :wink:"),
                    them("Good night, handsome. Kiss your wife for me."),
                ] + aft_body if b_hot else []),
        ], remember="day2_panties"),
    ]

    # ----- the "wrong, and I can't stop" scene: the softer picture exchange (Day 2), or the panties (once Sam is far enough along) -----
    $ beth_brazen = [
        them("And I haven't stopped thinking about your voice going up an octave at that desk. Do you know how hard it is to blow-dry a client's hair with your knees shaking? :horny:"),
    ] if b_level == 6 else []

    $ beth_old_hot = [
        them("Do you know what I'd do if I were there? If I sneaked in past your wife's door, in this dress, and sat in your lap on that couch?"),
        me("Tell me."),
        them("I'd put a finger to my lips, because we'd have to be quiet. So quiet."),
        them("And then I'd kiss you until you forgot you were holding a phone. And you'd have to bite your arm to stop yourself saying my name."),
        me("Jesus Christ, <bethany_nk>."),
        them("Your wife would be one thin wall away. That's what makes it so good, isn't it? She doesn't know. She's dreaming about you. And you're thinking about my mouth.", pause=4.0),
        think("She's right. God help me, she's right. The danger is what's making my pulse go like this."),
        them("Show me, handsome. One picture. Something I can keep. No face, if you're nervous. :devil:"),
        choice([
            option("Here. Don't ever let anyone see it.",
                label="Send her the picture", value="send",
                send=me_pic_note("Sam on the dark couch, the TV's blue light across his bare chest and stomach, his boxers on, one hand resting low on his stomach, no face in the shot"),
                change={"sam_loyalty": -2, "sam_corruption": 1, "bethany_to_sam": 3},
                then=[
                    them("Oh my God. :heart_eyes:"),
                    them("I'm in the back of a cab, <sam_nk>. The driver keeps looking in his mirror, because I just gasped."),
                    them_pic_note("Bethany in the back of a cab at night, the red dress riding up her thighs, one hand on her knee, her head tipped against the window, lips parted, the street lights across her face"),
                    them("That's what you do to me. A married man on a couch with his wife asleep upstairs, and a picture like that. I haven't been this flustered in a cab since I was nineteen. :horny:"),
                    me("Fuck, Beth."),
                    them("You'd better not tell <alex_nk> I said that. Actually, he'd hate it. That's the best part."),
                    them("I'm going home to take a very long shower. And I'm going to think about you biting your arm so you don't wake your wife.", pause=4.0),
                    think("I've just sent a picture of myself to my best friend's girlfriend. And the guilt isn't anywhere near as loud as the thrill."),
                ]),
            option("Not tonight. But ask me nicely tomorrow. :wink:",
                label="Not tonight, ask nicely tomorrow", value="wait",
                change={"bethany_to_sam": 1},
                then=[
                    them("Tomorrow. Mm. A promise. I'm going to hold you to it."),
                    them("You're a tease. I like teases. :devil:", pause=4.0),
                    think("Tomorrow. I've just promised her something. What the fuck is wrong with me?"),
                ]),
            option("I can't, Beth. I've got a wife upstairs, and this phone's got a passcode she knows.",
                label="I can't, she knows my passcode", value="no",
                then=[
                    them("Smart. Careful men last longer. :wink:"),
                    them("But it's a shame. I'd have framed it.", pause=4.0),
                    think("Careful. I'm being careful. That's what I keep telling myself."),
                ]),
        ], remember="day2_beth_pic"),
    ]

    $ beth_hot_core = [
        them("..."),
        them("Fuck, <sam_nk>. :horny: Say that again."),
        me("It feels wrong, and I can't stop. I'm thinking about you, and she's right upstairs."),
        them("That's the most honest thing a married man's ever said to me, and I've heard a few. :smirk:"),
    ] + beth_brazen + (beth_panties if (b_hot and beth_panties_ok) else (beth_old_hot + (aft_body if b_hot else [])))

    $ play_chat(beth_open + beth_back + beth_lie + [
        them_pic_note("Bethany in a short, tight club dress in the mirror of a bar bathroom, one hip cocked, one hand on her thigh, lips pursed at the camera, the dress a deep red against her skin"),
        them("Anyway. Does this suit my skin tone? Be honest. :sexy:"),
        choice([
            option("Honestly? There's so little of it that it's hard to tell. But I'd say it's a perfect match, and I'd happily check from a closer angle. :smirk:",
                label="Closer angle, please", value="hot",
                change={"sam_loyalty": -1, "bethany_to_sam": 2, "sam_horny": 2},
                then=[
                    them("Oh, you're bold tonight. I like it. :horny:"),
                    them("A closer angle would be dangerous for both of us."),
                ]),
            option("It's hard to tell, there's so little of it. But yeah, I'd say it's a good match.",
                label="Hard to tell, but a good match", value="warm",
                change={"bethany_to_sam": 1},
                then=[
                    them("Hahaha. Bold. :wink: I'll take that."),
                ]),
            option("It's lovely. Great color on you. Where's the party?",
                label="Lovely color, where's the party?", value="safe",
                then=[
                    them("A club in town. Boring, loud, and I'm leaving because I'm bored. :sad:"),
                ]),
        ], remember="day2_beth_dress"),
        them("So. What are you doing up at this hour, handsome? Is the wife asleep? Are you alone downstairs?"),
        choice([
            option("Wife's asleep upstairs, and I'm alone on the couch in the dark. Wearing a lot less than I should be. Thinking about trouble. :smirk:",
                label="Alone, in the dark, thinking about trouble", value="hot",
                change={"sam_loyalty": -2, "sam_corruption": 1, "bethany_to_sam": 2},
                then=[
                    them("Oh. Oh, <sam_nk>. :horny:"),
                    them("A little less than you should be wearing. And your wife just upstairs, asleep. Does it feel dangerous?"),
                    me("She made sure of me earlier. I'm still up talking to you."),
                    them("Ooh. A husband who's just had his fill and is STILL awake for me. That's a dangerous kind of greedy. :devil:"),
                    them("Tell me honestly. What does it feel like? Lying there, her smell still on your skin, and thinking about someone else?"),
                    choice([
                        option("It feels wrong. Which is exactly why I can't stop thinking about you.",
                            label="It feels wrong, and I can't stop", value="hot",
                            change={"sam_loyalty": -3, "sam_corruption": 2, "bethany_to_sam": 2},
                            then=beth_hot_core),
                        option("It feels like I'm getting away with something. And I like it.",
                            label="Like getting away with something", value="warm",
                            change={"sam_loyalty": -2, "sam_corruption": 1, "bethany_to_sam": 1},
                            then=[
                                them("Getting away with it. Hm. That's exactly how it feels, the first few times."),
                                them("Then it feels like a drug. :smirk:"),
                                me("I'm not on anything."),
                                them("Not yet. :wink:", pause=4.0),
                                think("Not yet. She has a way of putting things."),
                            ] + aft_light),
                        option("It feels like I should go to bed. I shouldn't be doing this.",
                            label="I should go to bed", value="safe",
                            change={"sam_loyalty": 1},
                            then=[
                                them("Then go. I won't stop you. I never push."),
                                them("But you answered at one in the morning. You know that, don't you? :wink:", pause=4.0),
                                think("She's right. I did answer."),
                            ] + aft_light),
                    ], remember="day2_beth_cheat"),
                ]),
            option("She's asleep upstairs. I'm watching TV in the dark. Couldn't switch off.",
                label="Couldn't switch off", value="warm",
                change={"sam_loyalty": -1, "bethany_to_sam": 1},
                then=[
                    them("Couldn't switch off, or didn't want to? :wink:"),
                    me("Maybe a bit of both."),
                    them("Mm. I like that answer."),
                    them("Next time you can't switch off, message me first. I'm much better than the TV. :devil:"),
                ] + aft_light),
            option("She's asleep and I'm about to follow her. It's late for you, isn't it?",
                label="I'm about to follow her to bed", value="safe",
                change={"sam_loyalty": 1},
                then=[
                    them("Late for good girls. Not for me. :wink:"),
                    them("Go to bed, handsome. Cuddle your wife. Think of me."),
                ] + aft_light),
        ], remember="day2_beth_alone"),
    ])

    # ----- Sam's decision (levels 5 and 6): decided by the picture she sent -----
    # The chat has just read her interest to choose the picture, and nothing has changed it
    # since, so the same numbers give the same answer here.
    if b_hot:
        if get_counter("bethany_to_sam") >= beth_pic_naked and beth_sex_ok:
            $ remember_choice("day2_beth_decision", "sex")
            $ apply_counter_changes({"sam_loyalty": -3, "sam_corruption": 3, "sam_horny": 2}, why="decision: sex")
        elif get_counter("bethany_to_sam") >= beth_pic_topless:
            $ remember_choice("day2_beth_decision", "drink")
            $ apply_counter_changes({"sam_loyalty": -1, "sam_corruption": 1}, why="decision: drink")
        else:
            $ remember_choice("day2_beth_decision", "drink")
            $ apply_counter_changes({"sam_loyalty": -1}, why="decision: drink")
    # He decided to meet her for sex: one last message reaches him in bed.
    if remembered_choice("day2_beth_decision") == "sex":
        $ new_message("bethany", "bethany_goodnight_day2", lock=True)
    jump d2_end


##############################################################################
# CHAT 4 OF 4 | about 01:30 | HER LAST MESSAGE, WITH EMMA ASLEEP BESIDE HIM
##############################################################################
# Day 2, after the 01:00 chat, only if Sam decided to meet her for sex (day2_beth_decision
# is "sex"). Sam is in bed beside Emma. Bethany's last message arrives. Emma stirs and
# hugs him in her sleep. He puts the phone on silent and the day ends.
# Her message about the panties depends on what he did with them (day2_panties_fate:
# "keep", "rinsed" or "basket"); with no panties scene it is left out.
# The chat ends by jumping to d2_end. sam_corruption +2 in all: +1 for smiling at her message and +1 for
# lusting after her beside his sleeping wife.
label bethany_goodnight_day2:
    $ current_contact = "bethany"
    $ current_status = "online"
    $ pan_fate_seen = remembered_choice("day2_panties_fate")
    if pan_fate_seen == "keep":
        $ night_panties = [
            them("See you Thursday. Don't forget to bring her panties. :devil:"),
            them("But hand wash them first, okay? Your cum will be icky by then and I am a classy girl. :laughing: :laughing: :laughing: :laughing:"),
        ]
    elif pan_fate_seen == "rinsed":
        $ night_panties = [
            them("See you Thursday. And bring her panties, the ones you rinsed. Good boy. :devil:"),
            them("I'm a classy girl. Hand-washed is just about acceptable. :laughing: :laughing: :laughing:"),
        ]
    elif pan_fate_seen == "basket":
        $ night_panties = [
            them("See you Thursday. Shame about her panties in the wash. Hope she doesn't ask questions. :laughing: :laughing:"),
            them("Next time you keep them for me. I'm a classy girl, but I'm not THAT classy. :laughing: :laughing: :laughing:"),
        ]
    else:
        $ night_panties = [
            them("See you Thursday. Wear something that comes off easily. I'm a classy girl, so I'll be polite about it. :laughing: :laughing: :laughing:"),
        ]
    $ play_chat([
        think("I climb into bed beside Emma. The sheets are warm from her body. Her smell is so familiar. So loving. So normal."),
        think("Eighteen years of this warmth. I put the phone on the bedside table, screen down, and close my eyes."),
        think("It beeps. Fuck. I reach for it before the light can fill the room."),
        think("Emma stirs. She turns over, still asleep, and wraps her arms round me. Her soft body presses against mine. Her soft breasts, warm against my chest."),
        think("I look at the screen."),
        them("I am totally gonna let you creampie me... :laughing: :laughing: :laughing: :laughing: :laughing:"),
        them("Kiss your wife goodnight for me, babe. :kiss:"),
    ] + night_panties + [
        think("Classy. She's about as classy as gas-station sushi. And I'm smiling in the dark with my wife's arms round me."),
        think("Emma mumbles something into my neck. \"Sam...\" Just my name, half asleep. Her hand finds my chest."),
        think("I switch the phone to silent. The screen goes dark. And my wife holds me tighter."),
    ])
    $ change_counter("sam_corruption", 1, "smiling at Bethany's message beside Emma")
    $ change_counter("sam_corruption", 1, "lusting after Bethany beside his sleeping wife")
    jump d2_end
