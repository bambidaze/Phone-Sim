##############################################################################
# phone_emma.rpy - EMMA'S PHONE
#
# One file per phone, named after its owner. The game finds it by itself.
# Leave a line out and the phone uses the standard setting (core_phone.rpy and
# core_chats.rpy).
# Names: never type a name. Use the tokens (<sam_nk>, <tammy_nm>...), so the
# names the player chose are used.
##############################################################################

init 1 python:

    # ----- 1. WHOSE PHONE -----
    new_phone("emma",                          # the owner's character id
        battery       = 64,
        lock_code     = "170989",              # her birthday, 17 Sep 1989 (typed in by unlock_phone)
        ringtone      = None,                  # her own call sound, like "audio/emma_ring.mp3" (None = the standard one)
        message_sound = None,                   # her own new-message sound (None = the standard one)
    )

    # ----- 2. HOW IT LOOKS -----
    # Anything from core_phone.rpy or core_chats.rpy can be changed here.
    phone_look("emma",
        frame           = "images/phone/phone_frame_wife.png",
        lock_wallpaper  = "writer/media/wallpapers/wife_w/wife_p_w.png",
        # home_wallpaper = "...",              # left out: her lock screen picture is used
        sent_bubble     = "images/phone/sent_bubble_wife.png",
        received_bubble = "images/phone/received_bubble_wife.png",
        chat_background = "images/phone/background_chat_wife.png",
        composer_bar    = "images/phone/composer_bar_wife.png",
        scroll_handle   = "images/phone/scroll_handle_wife.png",
        text_color      = "#5a1f3d",           # the words in a bubble
        time_color      = "#a8607f",           # the time under a bubble
        system_line_color      = "#b07a92",    # grey lines like "5 minutes later"
        bubble_edge_sent_color = "#e58bb0",
        bubble_edge_recv_color = "#f0b7cf",
        bubble_edge_strength   = 0.5,
        lock_track_panel       = True,         # her slider's track looks like the panel behind her clock
        ig_feed_title   = "<emma_nm>'s Feed",  # her InstaGab header
    )

    # ----- 3. CONTACTS: who is in her phone, and the name she saved them as -----
    # None = the name the player chose. A saved name can use the name tokens.
    phone_contacts("emma", [
        ("sam",   "<sam_nk>"),                 # her husband, saved under his nickname
        ("tammy", "<tammy_nk>"),               # her best friend, saved under her nickname
    ])

    # ----- 4. GALLERY: pictures and videos already on her phone -----
    # Short names from writer_pictures_and_videos.rpy. The pictures in her old
    # chats (below) go into her gallery by themselves, so they aren't listed.
    phone_gallery("emma", [
        # "wife_1",                            # example: an everyday picture of her
    ])

    # Her InstaGab page (bio, pictures, who she follows) is in
    # writer/instagab/ig_emma.rpy. Her old DMs are in her old chats below.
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

    # Tuesday 30 December: a late Christmas present for her husband, sent to
    # him at work. A chat between two phone owners, so it is on his phone too,
    # and the picture goes into both galleries.
    $ old_chat("sam", when="Tuesday 30 December", at="13:12", lines=[
        me("Are you busy?", time="13:12"),
        them("Budget review until two. Why?", time="13:14"),
        me("No reason."),
        me("Santa came late this year. :smirk:", time="13:16"),
        them("Santa?"),
        me_pic("emma_lingerie_1", "Thoughts?", time="13:17"),
        them("...", time="13:19"),
        them("<emma_nk>."),
        them("I'm sitting in a meeting room with eleven people and a spreadsheet."),
        me("I know. That's why I sent it now. :blush:", time="13:20"),
        them("Where did you even get that?"),
        me("The Boxing Day sales. Seventy percent off. Best money I've ever spent."),
        them("Is that the patio? In December? You'll freeze.", time="13:21"),
        me("Twenty seconds, one photo, then straight back in by the radiator. I suffered for that picture, <sam_nk>."),
        them("Worth every second.", time="13:22"),
        them("I'm leaving early. Don't you dare change."),
        me("You said that last week and walked in at eight."),
        them("Five o'clock. Quarter past at the absolute latest. I'll tell them the boiler's broken."),
        me("Our boiler is fine.", time="13:23"),
        them("They don't know that."),
        me("Bring wine. The red one. :kiss:", time="13:24"),
        them("That view is mine. Nobody else's.", time="13:25"),
        me("For you only. Promise. :kiss:", time="13:25"),
    ])

    # Friday 2 January, late: an InstaGab DM from <clyde_nm>. Emma followed him at
    # 2:14 on New Year's morning after too much prosecco, and he slid into her DMs.
    # app="instagab": it is in her InstaGab messages, not WhatsHup.
    $ old_chat("clyde", app="instagab", when="Friday 2 January", at="22:47", lines=[
        them("Hey you. Don't mind me sliding in. I just had to say, that picture of you in the red dress? Unreal.", time="22:47"),
        me("Oh! Hi. Um, this is a bit awkward, but... do I know you?", time="22:49"),
        them(":laughing: Not yet. You followed me on New Year's Eve. 2:14 in the morning, three likes and a follow. I took it as a sign."),
        me("Oh god. :shocked:", time="22:50"),
        me("I am SO sorry. I was at a party and I'd had far more prosecco than any woman my age should. I don't even remember picking up my phone."),
        them("Don't apologise. Best thing that happened to me all week.", time="22:51"),
        them("And for the record, whatever age you are, it's working."),
        me("That's very sweet of you. But I should tell you before this goes anywhere, I'm married. Very married. Husband, son, the whole package :smile:", time="22:53"),
        them("Lucky man."),
        them("I'm not trying to steal anybody. Just saying hello to a beautiful woman who liked my pictures. That's allowed, right?", time="22:54"),
        me("I suppose hello is allowed :eyeroll:"),
        them("So what's a married lady doing on InstaGab at quarter to eleven on a Friday?", time="22:55"),
        me("Honestly? Lying in bed scrolling while my husband falls asleep in front of some documentary downstairs. Living the dream.", time="22:57"),
        them("He's downstairs and you're up there on your own? Man's got his priorities wrong."),
        me("Hey. Be nice. He works hard.", time="22:58"),
        them("Alright, alright. I'll be nice."),
        them("I work hard too, you know. Chest day, leg day, abs every day.", time="22:59"),
        them_pic("clyde_dm_1", "Just so you know the follow wasn't wasted :smirk:", time="23:00"),
        me("<clyde_nm>!", time="23:02"),
        me("Okay. That's... very impressive. You clearly live in the gym."),
        me("But you really don't need to send me pictures. I'm flattered, honestly I am, but I meant what I said."),
        them("You said hello was allowed. That was a hello.", time="23:03"),
        them("A friendly one."),
        me("That is NOT what friendly looks like where I'm from :laughing:", time="23:04"),
        them("Where you're from, nobody tells a woman who looks like you how good she looks. Where I'm from, we do."),
        them("Come on. Be honest. You looked twice.", time="23:05"),
        me("I'm not answering that."),
        them("That's a yes :fire:"),
        me("It's an 'I'm a grown woman and I'm going to sleep'. Goodnight, <clyde_nm>.", time="23:06"),
        them("Wait wait wait. One more and then I'll let you sleep."),
        them("You've seen the front. Fair's fair.", time="23:07"),
        them_pic("clyde_dm_2", time="23:07"),
        me("Oh my GOD.", time="23:09"),
        me(":shocked: :shocked:"),
        me("<clyde_nm>, you can't just... I'm in BED. My husband could have walked in!"),
        them("Could have. Didn't. :smirk:", time="23:10"),
        them("You're still typing though."),
        me("Because I'm in shock!"),
        me("I'm going to pretend I didn't see that.", time="23:11"),
        them("You saw it."),
        me("...I saw it.", time="23:12"),
        me("Goodnight. And I mean it this time."),
        them("Sweet dreams, <emma_nm>. Bet I'm in them :kiss:", time="23:13"),
    ])

    # This morning, 09:12: one more from <clyde_nm>, still unread when Sam picks up
    # her phone. Her bell and paper plane show it waiting. Opening it plays
    # d1_emma_clyde_dm (emma_phone_day1.rpy), where Sam answers as Emma.
    $ unread_dm("clyde", them("Morning gorgeous. You went quiet on me. Still blushing? :smirk:"), at="09:12", chat="d1_emma_clyde_dm")
    return
