##############################################################################
# phone_emma.rpy - EMMA'S PHONE
#
# One file per phone, named after its owner. The game finds it by itself.
# Leave a line out and the phone uses the standard setting (engine/phone/settings: core_phone.rpy and
# core_chats.rpy).
# Names: never type a name. Use the tokens (<sam_nk>, <tammy_nm>...), so the
# names the player chose are used.
##############################################################################

init 1 python:

    # ----- 1. WHOSE PHONE -----
    new_phone("emma",                          # the owner's character id
        battery       = 64,
        lock_code     = "170989",              # her birthday, 17 Sep 1989 (typed in by unlock_phone)
        ringtone      = None,                  # her own call sound, like "engine/phone/sounds/emma_ring.mp3" (None = the standard one)
        message_sound = None,                   # her own new-message sound (None = the standard one)
    )

    # ----- 2. HOW IT LOOKS -----
    # Anything from core_phone.rpy or core_chats.rpy can be changed here.
    phone_look("emma",
        frame           = "writer/cast/emma/emma_phone/phone_look/phone_frame_candy_pink.png",   # shiny pink plastic
        lock_wallpaper  = "writer/cast/emma/emma_phone/emma_p_w.png",
        # home_wallpaper = "...",              # left out: her lock screen picture is used
        scroll_handle   = "engine/phone/images/scroll_handle_wife.png",
        lock_track_panel       = True,         # her slider's track looks like the panel behind her clock
        ig_feed_title   = "<emma_nm>'s Feed",  # her InstaGab header

        # HER CHATS: a soft, professional pink. Few pinks: a near-white blush
        # background, white bubbles for others, dusty rose for hers, dark
        # plum-brown words, and one deep mauve for the banners.
        # Her pictures are in writer/cast/emma/emma_phone/phone_look/.
        chat_background = "writer/cast/emma/emma_phone/phone_look/chat_background_blush_soft.png",   # blush #F2DFE6, light shapes (stronger shapes: chat_background_blush.png; paler: chat_background.png)
        sent_bubble     = "writer/cast/emma/emma_phone/phone_look/sent_bubble_deep.png",  # dusty rose #EBC0CF (paler one: sent_bubble.png)
        received_bubble = "writer/cast/emma/emma_phone/phone_look/received_bubble.png",   # white
        composer_bar    = "writer/cast/emma/emma_phone/phone_look/composer_bar.png",      # soft rose outline
        composer_emoji_image  = "writer/cast/emma/emma_phone/phone_look/icon_emoji.png",  # the typing bar's icons, rose #B0647F
        composer_attach_image = "writer/cast/emma/emma_phone/phone_look/icon_attach.png",
        composer_camera_image = "writer/cast/emma/emma_phone/phone_look/icon_camera.png",
        composer_mic_image    = "writer/cast/emma/emma_phone/phone_look/icon_mic.png",
        text_color      = "#3A2430",           # the words in a bubble (dark plum-brown)
        time_color      = "#9B7F8A",           # the time under a bubble
        system_line_color      = "#9B7F8A",    # grey lines like "5 minutes later"
        bubble_edge_sent_color = "#B0647F",    # a thin rose-mauve border on every bubble
        bubble_edge_recv_color = "#B0647F",
        bubble_edge_strength   = 0.85,         # how strong the border is: 0 = none, 1 = full colour
        read_tick_read_color   = "#1565C0",    # read ticks: a deeper blue, easy to see on her rose bubbles
        read_tick_unread_color = "#7A4A5E",    # not-read-yet ticks: dark plum

        # Her banners: rose with white words, so they stand out clearly.
        banner_color            = "#D14D7E",   # the body (rose; the old mauve was #8E3B5E)
        new_banner_alpha        = 0.97,        # how solid the body is
        new_banner_edge_color   = "#F07FA6",   # the thin border (lighter rose)
        new_banner_name_color   = "#FFFFFF",   # the name
        new_banner_status_color = "#FFF0F5",   # the small words under the name
        new_banner_dot_color    = "#F4B6C8",   # the dot on a notification
        new_banner_ring_color   = "#F4B6C8",   # the ring round the avatar (new and online)
    )

    # ----- 3. CONTACTS: who is in her phone, and the name she saved them as -----
    # None = the name the player chose. A saved name can use the name tokens.
    phone_contacts("emma", [
        ("sam",   "<sam_nk>"),                 # her husband, saved under his nickname
        ("tammy", "<tammy_nk>"),               # her best friend, saved under her nickname
        ("barbara", "<barbara_nk>"),           # her friend, Alex's wife
        ("tom", None),
    ])

    # ----- 4. GALLERY: pictures and videos already on her phone -----
    # Short names from writer_pictures_and_videos.rpy. The pictures in her old
    # chats (below) go into her gallery by themselves, so they aren't listed.
    phone_gallery("emma", [
        # "emma_1",                            # example: an everyday picture of her
    ])

    # Her InstaGab page (bio, pictures, who she follows) is in
    # writer/cast/emma/emma_phone/ig_emma.rpy. Her old DMs are in her old chats below.
    # Still to come: calls.


##############################################################################
# 5. OLD CHATS: conversations already on her phone when the story starts.
# Written like any chat: them(...) is the other person, me(...) is Emma.
# when= is the grey line above it, at= the time on its messages (a line's own
# time="..." wins). Pictures go into her gallery by themselves.
##############################################################################
label emma_phone_start:

    # Thursday 18 December: Tammy has met someone.
    $ old_chat("tammy", when="Thursday 18 December", at="21:38", lines=[
        them("Okay. Are you sitting down?", time="21:38"),
        them("Because I need you sitting down for this."),
        me("I'm in the bath with a glass of red. That's as sat down as I get. What happened?", time="21:41"),
        them("I met someone.", time="21:41"),
        them("Like, actually met someone. Not an app. Not a friend-of-a-friend setup. A real man, out in the wild."),
        me("SHUT UP. Where??", time="21:42"),
        them("The Ellery, after the supplier meeting. I went in for one glass because that meeting was hell, and he was at the bar arguing with the barman about whisky."),
        them("I told him he was wrong. He bought me a drink to prove he wasn't. He was still wrong. :laughing:"),
        me("This is the most you thing I have ever heard. Name. Age. Job. Picture. Go.", time="21:43"),
        them("Dominic. Dom. Forty-one. Architect, which I know is a cliché, so don't start."),
        them_pic_note("PICTURE PLACEHOLDER: a candid photo across a dim wine-bar table. A broad-shouldered man in his early forties, short dark beard going grey at the chin, white shirt open at the collar, sleeves rolled up, laughing at something off camera with a tumbler of whisky in his hand", "Sneaky photo while he was at the bar. Don't judge me.", time="21:44"),
        me(":heart_eyes: <tammy_nk>!!!", time="21:45"),
        me("Those forearms. That beard. Is he real? Did you check?"),
        them("I checked. Thoroughly. :smirk:", time="21:46"),
        me("You did NOT. On the first night?"),
        them("Kissing! Only kissing! In the car park, like teenagers, until the security guard shone his torch at us."),
        them("Then he walked me to a taxi and asked for my number like a gentleman. Who even does that anymore?"),
        me("Nobody. That's who. Marry him.", time="21:48"),
        them("Slow down. He's taking me to dinner on Saturday."),
        them_pic_note("PICTURE PLACEHOLDER: a selfie, faces close together in the corner of a dimly lit bar. Her cheek pressed against his shoulder, both of them a little flushed, and he is looking down at her instead of at the camera", "Okay, one more. He took this one.", time="21:52"),
        me("<tammy_nk>. He's looking at you, not the camera. Do you understand what that means?", time="21:53"),
        them("It means he doesn't know how selfies work."),
        me("It means he LIKES you. Thirty years I've known you, and I've never seen you look this pleased with yourself."),
        them("I am not pleased with myself.", time="21:55"),
        them("Okay, I'm a little bit pleased with myself. :blush:"),
        me("Text me the second Saturday is over. I want every detail. <sam_nm> can go to bed without me."),
        them("Love you. Go, before your bath goes cold. xx", time="22:03"),
    ])

    # Sunday 21 December: the morning after the dinner date.
    $ old_chat("tammy", when="Sunday 21 December", at="10:12", lines=[
        them_pic_note("PICTURE PLACEHOLDER: a man from behind in a sunlit modern kitchen, barefoot in grey sweatpants and no shirt, flipping pancakes in a pan. Broad back and shoulders, a mug of coffee steaming on the counter beside him", time="10:12"),
        them("Guess whose kitchen I'm in."),
        me("NO.", time="10:15"),
        me("<tammy_nk>! Dinner was supposed to be DINNER!"),
        them("Dinner was dinner. Then there was dessert. Then there was... well. More dessert. :smirk:", time="10:16"),
        them("And now he's making me pancakes. From scratch. With blueberries he went out and bought this morning while I was still asleep."),
        me("I need you to stop, because <sam_nm> just made me toast and called it breakfast.", time="10:18"),
        them("Poor <sam_nk>. Don't tell him I said that."),
        me("Is he good, though? Actually good, not just good-looking?"),
        them("He's kind. He listens. He asked about the business, <emma_nk>, and then he asked a follow-up question. A FOLLOW-UP QUESTION.", time="10:20"),
        me("Okay, now I'm actually emotional. Be careful with your heart, alright?"),
        them("I'm always careful."),
        me("You are never careful. That's why I love you. xx", time="10:23"),
    ])

    # Saturday 27 December, 01:47: Tammy, drunk, after his work's Christmas party.
    # Emma is asleep and doesn't answer.
    $ old_chat("tammy", when="Saturday 27 December", at="01:47", lines=[
        them("<emma_nk>!!!!", time="01:47"),
        them("<emma_nk> are u awake"),
        them("we went to the christmas thing at his work and ther was a free bar and i was VERY good and only had like 6", time="01:48"),
        them("7"),
        them("hes so fit i cant cope. look what im doing tonite :devil:", time="01:52"),
        them_pic_note("PICTURE PLACEHOLDER: a blurry, badly lit phone photo taken from above. She is on her knees on a hotel room carpet, mascara smudged, looking up into the camera with his cock in her mouth. His hand is wound into her hair, and one of her heels lies on its side in the corner of the frame", time="01:53"),
        them("hes amazing", time="01:53"),
        them("goodnight", time="01:58"),
        them(":kiss: :kiss: :kiss:", time="01:58"),
    ])

    # Saturday 27 December, late morning: how much trouble is she in?
    $ old_chat("tammy", when="Later that morning", at="11:24", lines=[
        them("Morning.", time="11:24"),
        them("Quick question."),
        them("On a scale of one to ten, how much trouble am I in?"),
        me("For which part? The seven drinks, the spelling, or the picture? :laughing:", time="11:31"),
        them("Oh god. So you saw it."),
        them("I was hoping you were asleep and I could delete it before you woke up. I tried. It says I can't delete it for everyone anymore. Who designs these things??"),
        me("I was asleep. I saw it when I got up at seven, and I nearly dropped my phone in the toilet.", time="11:33"),
        them("I'm so sorry. I'm mortified. I woke up, saw the chat, and went and sat on the bathroom floor for twenty minutes."),
        them("He thinks it's hilarious, by the way. Which is somehow worse."),
        me("<tammy_nk>. Breathe.", time="11:35"),
        me("It's not even the first time. Do you remember Mallorca? The waiter? The photo you sent me from his balcony?"),
        them("We agreed we would never speak of Mallorca."),
        me("Exactly my point. Thirty years. There is nothing you can send me that I haven't already seen, survived, and laughed about the next day."),
        me("Was it a shock at seven in the morning? Yes. Did I laugh until I cried? Also yes. :laughing:", time="11:37"),
        them(":crying:"),
        me("And honestly? You looked happy. Messy, but happy. That's all I care about."),
        them("I am happy. Like, scarily happy.", time="11:39"),
        me("Then I'm happy. Just maybe check which chat you're in next time."),
        them("Noted. Absolutely noted."),
        them("Thank god it was you and not the work group."),
        me("Thank god <sam_nm> didn't pick up my phone. He'd never look at you the same way again. :smirk:", time="11:42"),
        them("Don't. I can't even think about that. :shocked:"),
        me("Lunch on Monday. You're paying. And I want to hear everything, except that part."),
        them("Deal. Love you. xx", time="11:46"),
    ])

    # Tuesday 30 December: she finds a picture from their summer holiday and sends
    # it to him at work. A chat between two phone owners, so it is on his phone too,
    # and the picture goes into both galleries.
    $ old_chat("sam", when="Tuesday 30 December", at="13:12", lines=[
        me("Are you busy?", time="13:12"),
        them("Only pretending to be. Why, what are you up to?", time="13:14"),
        me("Going through our holiday photos. It's freezing outside and I miss the beach."),
        me("Look what I found. :smirk:", time="13:16"),
        me_pic("emma_dm_1", "Remember this one?", time="13:17"),
        them("Do I remember it? I took it! :heart_eyes:", time="13:18"),
        them("You in that white bikini. I forgot how to work the camera."),
        me("You took about forty photos and your thumb was in half of them. :laughing:", time="13:19"),
        them("I was distracted. You can't blame a man for that.", time="13:20"),
        me("So you like the bikini, then?"),
        them("I like who's in it. The bikini's a bonus.", time="13:21"),
        me("Smooth, <sam_nk>. Very smooth. :blush:"),
        them("Let's go back this summer. Same beach, same bikini.", time="13:22"),
        me("Deal. But this time I'm taking the photos, and you're the one posing on the rocks.", time="13:23"),
        them("Nobody needs to see that. :laughing:"),
        me("I do. See you tonight, handsome. :kiss:", time="13:24"),
        them("See you tonight, gorgeous. :heart:", time="13:25"),
    ])

    # Saturday 3 January: Emma tells Tammy her InstaGab was hacked and she has made a
    # brand new one. (She tells Sam the next morning.)
    $ old_chat("tammy", when="Saturday 3 January", at="15:20", lines=[
        me("<tammy_nk>. Emergency.", time="15:20"),
        me("My InstaGab has been hacked. Somebody's been posting dodgy crypto links as me. :shocked:"),
        them("WHAT? Is that why I got a message from you about Bitcoin?? I thought you'd been on the prosecco again.", time="15:22"),
        me("Not this time. :eyeroll: I can't even log in. I'm making a brand new one."),
        them("Send me the name when you've got it. I'll follow you straight away and tell everyone it's the real you.", time="15:24"),
        me("You're an angel. I'll tell <sam_nk> later. He'll say 'told you to use a better password'.", time="15:25"),
        them("Because he's right. :laughing: Love you. xx"),
        me("Love you. xx", time="15:26"),
    ])

    # Saturday 3 January, late: a private message on InstaGab from Clyde, who she
    # followed that afternoon. app="instagab" puts it there and not in WhatsHup.
    $ old_chat("clyde", app="instagab", when="Saturday 3 January", at="22:47", lines=[
        them("Hey, you. Don't mind me sliding in. I just had to say, that picture of you in the red dress? Unreal.", time="22:47"),
        me("Oh! Hi. Um, this is a bit awkward, but... do I know you?", time="22:49"),
        them(":laughing: Not yet. You followed me this afternoon. A brand new account, two people on your list, and I'm one of them. I took it as a sign.", time="22:49"),
        me("Oh god. I was setting it up in a hurry and it kept suggesting people. I think my thumb slipped. :shocked:", time="22:50"),
        them("Your thumb's got good taste. It slipped on the like button too.", time="22:51"),
        me("That's very funny. But I should tell you before this goes anywhere, I'm married. Very married.", time="22:53"),
        them("Lucky man. I'm not trying to steal anybody. Just saying hello to a beautiful woman who liked my picture. That's allowed, right?", time="22:54"),
        me("I suppose hello is allowed. :eyeroll:", time="22:54"),
        them("So what's a married lady doing on InstaGab at quarter to eleven on a Saturday?", time="22:55"),
        me("Honestly? Lying in bed scrolling, while my husband falls asleep in front of a documentary downstairs. Living the dream.", time="22:57"),
        them("You're up there on your own? The man's got his priorities wrong.", time="22:57"),
        me("Hey. Be nice. He works hard.", time="22:58"),
        them("Alright, alright, I'll be nice. I work hard too, you know.", time="22:58"),
        them_pic("clyde_dm_1", "Just so you know the follow wasn't wasted. :smirk:", time="23:00"),
        me("<clyde_nm>!", time="23:02"),
        me("Okay. That's... very impressive. You clearly live in the gym. But you really don't need to send me pictures.", time="23:02"),
        them("You said hello was allowed. That was a hello. A friendly one.", time="23:03"),
        me("That is NOT what friendly looks like where I'm from. :laughing:", time="23:04"),
        them("Be honest. You looked twice.", time="23:05"),
        me("I'm not answering that.", time="23:05"),
        them("That's a yes. :fire: One more, and then I'll let you sleep. You've seen the front. Fair's fair.", time="23:07"),
        them_pic("clyde_dm_2", time="23:07"),
        me("Oh my GOD.", time="23:09"),
        me("You can't just... I'm in BED. My husband could have walked in!", time="23:09"),
        them("Could have. Didn't. And you're still typing. :smirk:", time="23:10"),
        me("Because I'm in shock! I'm going to pretend I didn't see that.", time="23:11"),
        them("You saw it.", time="23:11"),
        me("...I saw it. Goodnight, <clyde_nm>. And I mean it this time.", time="23:12"),
        them("Sweet dreams, <emma_nm>. Bet I'm in them. :kiss:", time="23:13"),
    ])

    return
