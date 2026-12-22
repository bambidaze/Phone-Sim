##############################################################################
# phone_sam.rpy - SAM'S PHONE (the player's phone)
#
# One file per phone, named after its owner. The game finds it by itself.
# Leave a line out and the phone uses the standard setting (engine/phone/settings: core_phone.rpy and
# core_chats.rpy).
# Names: never type a name. Use the tokens (<emma_nk>, <tammy_nm>...), so the
# names the player chose are used.
##############################################################################

init 1 python:

    # ----- 1. WHOSE PHONE -----
    new_phone("sam")                           # the owner's character id

    # ----- 2. HOW IT LOOKS -----
    phone_look("sam",
        frame          = "engine/phone/images/phone_frame.png",
        lock_wallpaper = "writer/media/wallpapers/bugatti_1_w.png",
        home_wallpaper = "bugatti_1",          # a short name from the wallpaper lists (writer/settings/phone.rpy)
    )

    # Sections still to come (contacts, gallery, InstaGab, calls, old chats)
    # are added in the next steps.


##############################################################################
# OLD CHATS: conversations already on <sam_nm>'s phone when the story starts.
# Written like any chat: them(...) is the other person, me(...) is the owner.
# when= is the grey line above it, at= the time on its messages (a line's own
# time="..." wins). Pictures go into the gallery by themselves.
##############################################################################
label sam_phone_start:

    # Saturday 27 December: the comeback win, then the girl at the florist.
    $ old_chat("alex", when="Saturday 27 December", at="17:04", lines=[
        them("DID YOU SEE THAT?!", time="17:04"),
        them("Ninety-fourth minute. NINETY. FOURTH."),
        me("I saw it. I was on my feet. <tom_nm> thought I'd been shot.", time="17:05"),
        them("Two down at half time and we win 3-2. I am never doubting this team again."),
        me("You said that in October. Then you said you were burning your season ticket."),
        them("That was a different, worse team.", time="17:06"),
        me("Same eleven players, mate."),
        them("Spiritually different."),
        me("Credit where it's due, though. That free kick was filthy. Their keeper didn't even move.", time="17:08"),
        them("He's still standing there now. Somebody should go and check on him."),
        me("Pub for the derby next Saturday? My round."),
        them("You're on.", time="17:09"),
        them("Okay. Different topic. Don't judge me.", time="17:12"),
        me("That's never a good start."),
        them("You know I went to get <barbara_nm>'s flowers for Christmas? The florist on Mill Lane?"),
        me("The ones she sent <emma_nm> about ten pictures of? She sounded thrilled.", time="17:13"),
        them("She was. Big win. But that's not the point."),
        them_pic_note("PICTURE PLACEHOLDER: a photo taken a little too obviously from across a florist's shop. A young woman in her mid-twenties with a messy auburn bun and a green canvas apron, laughing as she trims the stems of a bunch of white roses at a wooden counter, fairy lights strung up behind her", "This is the point.", time="17:14"),
        me("<alex_nm>.", time="17:15"),
        them("I know."),
        me("Did you take that from behind a pot plant?"),
        them("A very large fern. It was tasteful."),
        them("Her name's Lily. She works at a florist and her name is Lily. I mean, come on. That's fate.", time="17:16"),
        me("Or it's a name badge."),
        them("Fate wears a name badge sometimes."),
        them("I've been back three times this week. <barbara_nm> thinks I've turned into a flower guy. The house looks like a funeral.", time="17:18"),
        me("Mate. Breathe for a second.", time="17:20"),
        me("I'm not going to lecture you. You're a grown man, and I know what December's like. Everyone's tired and a bit lost."),
        me("But you've got <barbara_nm> at home, who loved those flowers, and you're hiding behind a fern taking pictures of a girl who's probably ten years younger than you."),
        them("Twelve. Probably.", time="17:22"),
        me("That's not helping your case."),
        them("I know, I know. It's just nice, you know? Someone laughing at my jokes. It's been a while."),
        me("I get it. I do. Maybe just buy the next bunch somewhere else?", time="17:24"),
        them("You're no fun."),
        me("I'm loads of fun. I'm also the one who'll be helping you move into a one-bed flat if this goes wrong."),
        me("Talk to me before you do anything stupid. Deal?", time="17:26"),
        them("Deal. Pub next Saturday. You can lecture me properly then."),
        me("I'm not lecturing. I'm caring. Loudly."),
        them(":laughing: Love you too, brother.", time="17:31"),
    ])
    return

