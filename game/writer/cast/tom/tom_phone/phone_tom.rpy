##############################################################################
# phone_tom.rpy - TOM'S PHONE
#
# One file per phone, named after its owner. The game finds it by itself.
# Leave a line out and the phone uses the standard setting (engine/phone/settings: core_phone.rpy and
# core_chats.rpy).
# Names: never type a name. Use the tokens (<sam_nm>, <emma_nm>...), so the
# names the player chose are used.
##############################################################################

init 1 python:

    # ----- 1. WHOSE PHONE -----
    new_phone("tom",                           # the owner's character id
        battery       = 23,                    # always nearly flat
        lock_code     = "112233",
    )

    # ----- 2. HOW IT LOOKS -----
    phone_look("tom",
        frame           = "writer/cast/tom/tom_phone/phone_look/phone_frame_electric_blue.png",   # shiny blue plastic
        lock_wallpaper  = "writer/cast/tom/tom_phone/tom_p_w.png",   # his home screen shows it too
        ig_feed_title   = "<tom_nm>'s Feed",   # his InstaGab header
    )

    # ----- 3. CONTACTS: who is in his phone, and the name he saved them as -----
    # None = the name the player chose.
    phone_contacts("tom", [
        ("cindy", None),                       # his girlfriend
        ("sam",   None),
        ("emma",  None),
    ])

    # His InstaGab page is in writer/cast/tom/tom_phone/ig_tom.rpy.


##############################################################################
# OLD CHATS: conversations already on his phone when the story starts.
# Written like any chat: them(...) is the other person, me(...) is Tom.
##############################################################################
label tom_phone_start:

    # Saturday 3 January: a night out they are both getting ready for.
    $ old_chat("cindy", when="Saturday 3 January", at="18:12", lines=[
        them("Are you actually getting ready, or are you still on the sofa in your football kit?", time="18:12"),
        me("I'm in the shower.", time="18:14"),
        them("You're texting me from the shower?"),
        me("I'm near the shower. I can see it from here.", time="18:15"),
        them("<tom_nm>. The table's at eight. I've got a new dress on, and I've done my hair and everything. :eyeroll:"),
        me("A new dress? What kind of new dress?", time="18:16"),
        them("The kind you only get to see if you're on time. :smirk:", time="18:17"),
        me("I'm in the shower. Properly this time.", time="18:17"),
        them("Good boy. Wear the blue shirt, the one that makes your arms look nice. :kiss:", time="18:18"),
    ])

    return
