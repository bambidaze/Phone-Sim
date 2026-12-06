##############################################################################
# test_phones.rpy - TEST ONLY: A SHORT CHAT ON EMMA'S PHONE
#
# This file is for testing the phones while they are being built. It is not
# part of the story, and it will be removed once the real scene with Emma's
# phone (Day 1) is written.
#
# HOW TO RUN A TEST
#   1. Start the game from the Ren'Py launcher and get to any phone screen.
#   2. Press Shift+O to open the console.
#   3. Type the test's line (below) and press Enter.
#   When the test ends, the game goes back to the main menu.
#
# THE TESTS
#   jump test_phones          Emma's phone knows it is hers (step 2)
#   jump test_phones_shared   Sam and Emma's chat is one chat, seen from both
#                             phones (step 3)
#   jump test_phones_step4    each phone's own gallery, names and battery (step 4)
#   jump test_phones_step4_emma   after the step 4 test: look around Emma's phone
#   jump test_phones_step5    what is already on Emma's phone (step 5). Start a
#                             NEW game first: the old chats are put in when a
#                             new game starts.
#   jump test_phones_step6    picking up Emma's phone, her code, looking around,
#                             snooping, Save to my phone, putting it down (step 6)
#
# WHAT YOU SHOULD SEE IN test_phones
#   - Emma's phone: her frame, her pink bubbles and colours.
#   - A chat between Emma and <tammy_nm>. Emma's messages are on the RIGHT
#     (she owns this phone), <tammy_nm>'s are on the left.
#   - Emma's own messages wait for a click, like Sam's do on his phone.
#   - The thought cards are labelled with the PLAYER'S name (Sam's), because
#     it is still the player looking at the phone.
#   - The reply buttons send as Emma, on the right.
#   - After the chat, Sam's own phone comes back.
##############################################################################

label test_phones:
    $ phone_owner("emma")
    $ current_contact = "tammy"
    $ current_status = "online"
    $ play_chat([
        them("Are you up yet? :laughing:"),
        me("Barely. Coffee first, then I'm all yours."),
        them("Pick you up at eleven. Wear something cute, we're hitting the good shops."),
        think("TEST: this thought should be labelled with the player's name."),
        choice([
            option("Deal. See you at eleven :kiss:"),
            option("Only if lunch is on you :smirk:"),
        ]),
        them("Ha! Fine. See you soon x"),
        me("TEST: this bubble is <emma_nm>'s, so it should be on the right."),
    ])
    $ renpy.notify("Test finished: back on the player's phone.")
    $ renpy.pause(2.0)
    return


# WHAT YOU SHOULD SEE IN test_phones_shared
#   Part 1, on Emma's phone: a chat with <sam_nm>. Emma's line is on the RIGHT,
#           <sam_nm>'s line is on the LEFT.
#   Part 2, on Sam's phone: the chat with Emma shows the SAME two lines, now
#           the other way round (Emma on the left, Sam on the right), and Sam
#           sends a new line.
#   Part 3, back on Emma's phone: Sam's new line from part 2 is there too,
#           on the LEFT.
#   A thought card between the parts says which phone comes next. At the end
#   Sam's phone stays open, so you can open Messages and read the chat yourself.
#   (<sam_nm> has no avatar picture yet, so the stand-in picture shows for him.)
label test_phones_shared:
    # Part 1: Emma's phone
    $ phone_owner("emma")
    $ current_contact = "sam"
    $ current_status = "online"
    $ play_chat([
        me("TEST part 1, on <emma_nm>'s phone: this is <emma_nm>. On her phone her line is on the RIGHT."),
        them("TEST part 1: and this is <sam_nm>, on the LEFT on <emma_nm>'s phone."),
    ])

    # Part 2: Sam's own phone (the chat above ends by giving Sam his phone back)
    $ phone_think("TEST: part 1 done. Click, and part 2 opens the same chat on <sam_nm>'s own phone.")
    $ current_contact = "emma"
    $ current_status = "online"
    $ play_chat([
        think("TEST part 2, on my phone: the two lines above should have swapped sides. <emma_nm> on the LEFT, me on the RIGHT."),
        me("TEST part 2: a new line, sent from my own phone."),
    ])

    # Part 3: Emma's phone again
    $ phone_think("TEST: part 2 done. Click, and part 3 opens the chat on <emma_nm>'s phone again.")
    $ phone_owner("emma")
    $ current_contact = "sam"
    $ current_status = "online"
    $ play_chat([
        think("TEST part 3, <emma_nm>'s phone again: my line from part 2 should be above, on the LEFT."),
    ])
    jump test_phones_look_around

# After the shared chat test: Sam's phone stays open so you can look around.
# Open Messages and tap Emma to read the whole chat from Sam's side.
# When you're done, close the game (or press Shift+O and type  jump start ).
label test_phones_look_around:
    $ phone_think("TEST finished. Look around <sam_nm>'s phone: open Messages and tap <emma_nm> to read the chat. Close the game when you're done.")
label test_phones_look_around_wait:
    $ set_free_roam_hint("Test finished. Look around, then close the game.")
    show screen phone_homescreen
    $ renpy.pause(hard=True)
    jump test_phones_look_around_wait


# WHAT YOU SHOULD SEE IN test_phones_step4
#   Part 1, Emma's phone: her battery shows 64% (from phone_emma.rpy).
#           <tammy_nm> sends Emma a picture. It goes in EMMA'S gallery only.
#   Part 2, Emma's phone: Emma has saved <sam_nm> as "Hubby (test)", so the
#           chat banner says that. Emma sends him a picture, which goes in
#           BOTH galleries (a shared chat).
#   Part 3, Sam's phone: his own battery level, and Emma still shows under
#           her own name. Sam's phone stays open to look around:
#             Gallery: the picture Emma sent IS there; <tammy_nm>'s is NOT.
#   Then, to look around Emma's phone:  jump test_phones_step4_emma
#             Gallery: <tammy_nm>'s picture AND the one she sent Sam.
#             Messages: her chat with <tammy_nm>. (Her chat with <sam_nm> only
#             shows in her list after step 5, when her own contacts exist.)
label test_phones_step4:
    # Part 1: Emma's phone, a chat with Tammy
    $ phone_owner("emma")
    $ current_contact = "tammy"
    $ current_status = "online"
    $ play_chat([
        think("TEST part 1, <emma_nm>'s phone: the battery at the top should say 64%."),
        them_pic("tammy_3", "TEST: a picture for <emma_nm> only. It should be in HER gallery, not <sam_nm>'s."),
        me("TEST: got it!"),
    ])

    # Part 2: Emma's phone, the shared chat with Sam, with her own name for him
    $ phone_think("TEST: part 1 done. Click, and part 2 opens <emma_nm>'s chat with <sam_nm>.")
    $ phone_owner("emma")
    $ set_contact_alias("sam", "Hubby (test)")
    $ current_contact = "sam"
    $ current_status = "online"
    $ play_chat([
        think("TEST part 2: <emma_nm> saved <sam_nm> as \"Hubby (test)\", so that is the name at the top."),
        me_pic("sam_1", "TEST: a picture in our shared chat. It goes in BOTH galleries."),
    ])

    # Part 3: Sam's own phone
    $ phone_think("TEST: part 2 done. <sam_nm>'s phone: his own battery, and <emma_nm> under her own name. Open Gallery: <emma_nm>'s picture is there, <tammy_nm>'s is not.")
    jump test_phones_look_around_wait

# Emma's phone, left open to look around (run test_phones_step4 first).
label test_phones_step4_emma:
    $ phone_owner("emma")
    $ phone_think("TEST: <emma_nm>'s phone. Open Gallery: <tammy_nm>'s picture AND the one <emma_nm> sent <sam_nm>. Close the game when you're done.")
    jump test_phones_look_around_wait


# WHAT YOU SHOULD SEE IN test_phones_step5 (start a NEW game first)
#   Emma's phone stays open to look around:
#     Messages: <tammy_nk>, with four old chats (Dom, the pancakes, the 01:47
#               picture, and the morning after). Once <sam_nm> and <emma_nm>
#               have chatted in the story (Day 1, 14:00), <sam_nm> is in her
#               list too, under his nickname.
#     Gallery:  the four stand-in pictures from those chats.
#   On <sam_nm>'s own phone (just play the game): Messages has the old chat
#   with <alex_nm> (the match and the florist), and his Gallery has the
#   florist picture.
label test_phones_step5:
    $ phone_owner("emma")
    $ phone_think("TEST: <emma_nm>'s phone. Open Messages and tap <tammy_nk> to read the old chats, then look in her Gallery. Close the game when you're done.")
    jump test_phones_look_around_wait


# WHAT YOU SHOULD SEE IN test_phones_step6 (best in a NEW game)
#   1. <sam_nm> picks up <emma_nm>'s phone: her lock screen.
#   2. Slide to unlock: the number pad comes up. The hint (top left) shows her
#      code; type it in and her phone opens.
#   3. A message from <tammy_nk> is waiting (the badge on Messages). Look
#      around freely: read it, open her Gallery, tap a picture and press
#      "Save to my phone". The button beside the phone ends the looking.
#   4. Back on <sam_nm>'s own phone. A thought says how far sam_snooping went
#      up (1 if you read the unread message, however many times; 0 if not).
#      His Gallery has the picture you saved.
#   5. become("emma"): a thought labelled with <emma_nm>'s name, then back.
#   Then <sam_nm>'s phone stays open to look around.
label test_phones_step6:
    $ test_snoop_before = get_counter("sam_snooping")
    $ phone_think("TEST: <sam_nm> spots <emma_nm>'s phone on the counter and picks it up.")
    $ borrow_phone("emma")
    $ phone_think("TEST: her lock screen. She still uses her birthday for everything...")
    $ unlock_phone("emma")
    # An unread message from Tammy is waiting on her phone.
    $ queue_chat("tammy", "test_phones_step6_unread")
    $ phone_think("TEST: look around her phone. Read the waiting message, open her Gallery, tap a picture and press Save to my phone. Press the button beside the phone when you're done.")
label test_phones_step6_browse:
    $ browse_phone("Put the phone down", hint="Read <tammy_nk>'s message, open the Gallery, tap a picture and press Save to my phone. Then press \"Put the phone down\".")
    $ put_phone_down()
    $ test_snoop_gain = get_counter("sam_snooping") - test_snoop_before
    $ phone_think("TEST: back on my own phone. sam_snooping went up by " + str(int(test_snoop_gain)) + ". Check my Gallery for the picture I saved.")
    $ become("emma")
    $ phone_think("TEST: become: this thought should be labelled with <emma_nm>'s name.")
    $ become("sam")
    $ phone_think("TEST: and this one with mine again. Step 6 test finished: look around, then close the game.")
    jump test_phones_look_around_wait

# The unread message on Emma's phone (tapped while browsing). It plays on her
# phone, then goes back to browsing.
label test_phones_step6_unread:
    $ current_contact = "tammy"
    $ current_status = "online"
    $ play_chat([
        them("Did you leave your phone at home AGAIN? :laughing:"),
        them("Call me when you get this. And Dom says hi. :smirk:"),
    ])
    jump test_phones_step6_browse


# WHAT YOU SHOULD SEE IN test_phones_step7 (start a NEW game first)
#   Part 1, <sam_nm>'s phone, a chat with <alex_nm> (he has no phone of his own):
#     - your first message has GREY ticks, and they turn BLUE the moment he replies
#     - your next message goes blue with no reply: that is a seen() line
#     - your last message stays GREY: he never read it
#   Part 2, <sam_nm> texts <emma_nm>. Above it is their old chat from
#     30 December (the lingerie picture). Your two new messages are GREY.
#     A "Carry on" button lets you look around first.
#   Part 3, later <emma_nm> reads them (mark_read). Open Messages, then her
#     chat: your two messages are BLUE now. Press "Carry on".
#   Part 4, <sam_nm> picks up <emma_nm>'s phone. The hint (top left) shows her
#     code: slide to unlock, then type it in yourself (a wrong code clears the
#     dots). A message from <tammy_nk> is waiting. Read it (or don't), then put the phone down. A thought says
#     whether read_by_someone_else("emma", "tammy") noticed.
#   Then <sam_nm>'s phone stays open to look around. His Gallery and <emma_nm>'s
#   both have the lingerie picture.
label test_phones_step7:
    $ phone_think("TEST step 7, part 1: a chat with <alex_nm>. Watch the ticks beside the time on YOUR messages.")
    $ current_contact = "alex"
    $ current_status = "online"
    $ play_chat([
        me("You up for five-a-side on Thursday?"),
        them("Course. Seven o'clock, same as always?"),
        me("Bring the ball this time. You owe us a ball."),
        seen(),
        me("Mate? The ball?"),
    ])
    $ phone_think("TEST: the first message went blue when he replied, the second with seen(), and the last one stays grey. He's ignoring me.")

    $ phone_think("TEST part 2: texting <emma_nm>. Their old chat from 30 December is above it.")
    $ current_contact = "emma"
    $ current_status = "online"
    $ play_chat([
        me("Leaving now. Twenty minutes, traffic permitting."),
        me("Need anything from the shop?"),
    ])
    $ phone_think("TEST: grey ticks, she hasn't read them yet. Look around if you like, then press Carry on.")
    $ browse_phone("Carry on", hint="Open Messages, then <emma_nk>'s chat: your two new messages have grey ticks. Then press \"Carry on\".")

    $ mark_read("emma", "sam")
    $ phone_think("TEST part 3: later, <emma_nm> reads them on her phone (mark_read). Open Messages, then her chat: the ticks are blue now. Then press Carry on.")
    $ browse_phone("Carry on", hint="Open Messages, then <emma_nk>'s chat: the ticks are blue now. Then press \"Carry on\".")

    $ phone_think("TEST part 4: <sam_nm> picks up <emma_nm>'s phone. Slide to unlock, then type in her code (the hint, top left, shows it). Read <tammy_nk>'s waiting message or leave it, then put the phone down.")
    $ borrow_phone("emma")
    $ unlock_phone("emma")
    $ queue_chat("tammy", "test_phones_step7_unread")
label test_phones_step7_browse:
    $ browse_phone("Put the phone down", hint="Read <tammy_nk>'s waiting message, or leave it. Then press \"Put the phone down\".")
    $ put_phone_down()
    $ test_reader = read_by_someone_else("emma", "tammy")
    if test_reader:
        $ phone_think("TEST: read_by_someone_else says it was read by <" + test_reader + "_nm>. <tammy_nk> sees blue ticks, but <emma_nm> never saw it. Step 7 test finished: look around, then close the game.")
    else:
        $ phone_think("TEST: read_by_someone_else says nobody else read it. Step 7 test finished: look around, then close the game.")
    jump test_phones_look_around_wait

# The waiting message on Emma's phone (tapped while browsing it).
label test_phones_step7_unread:
    $ current_contact = "tammy"
    $ current_status = "online"
    $ play_chat([
        them("Okay, Dom just asked me to go to Paris with him. PARIS. For New Year."),
        them("Ring me the second you see this. :heart_eyes:"),
    ])
    jump test_phones_step7_browse


# WHAT YOU SHOULD SEE IN test_phones_step8_1 (start a NEW game first)
# Each phone has its own InstaGab inbox, saved posts and notifications.
#   1. <sam_nm> picks up <emma_nm>'s phone (slide, then type the code).
#      A DM from <tammy_nk> pops up on HER InstaGab. Don't open it yet.
#      Open her InstaGab: the paper plane shows 1, and the DM is in her
#      Messages. Then put the phone down. (Saved posts are tested later:
#      the feed is empty at the start of a new game.)
#   2. <sam_nm>'s own InstaGab: no DM from <tammy_nk>. Its icon may be
#      switched off: that means it's empty. Press Carry on.
#   3. <emma_nm>'s phone again: her DM is still waiting. Open it if you like
#      (it plays on her phone).
#   The hint box (top left) says what to do at each step.
#   Then <sam_nm>'s phone stays open to look around.
label test_phones_step8_1:
    $ phone_think("TEST step 8 part 1: <sam_nm> picks up <emma_nm>'s phone.")
    $ borrow_phone("emma")
    $ unlock_phone("emma")
    $ ig_queue_dm("tammy", "test_phones_step8_1_dm", "Did you see what Dom posted?? :shocked:")
    $ phone_think("TEST: a DM from <tammy_nk> on HER InstaGab. Don't open it. Open her InstaGab and check the paper plane says 1, then put the phone down.")
    $ browse_phone("Put the phone down", hint="Open her InstaGab: the paper plane shows 1. Don't open the DM. Then press \"Put the phone down\".")
    $ put_phone_down()
    $ phone_think("TEST part 2: my own phone. My InstaGab has no DM from <tammy_nk> (its icon may be switched off: that means it's empty). Then press Carry on.")
    $ browse_phone("Carry on", hint="Check my InstaGab: no DM from <tammy_nk> (a switched-off icon means it's empty). Then press \"Carry on\".")
    $ phone_think("TEST part 3: <emma_nm>'s phone again. Her DM should still be waiting, and her saved post still saved.")
    $ borrow_phone("emma")
    $ unlock_phone("emma")
label test_phones_step8_1_browse:
    $ browse_phone("Put the phone down", hint="Her InstaGab: the DM is still waiting. Open it if you like. Then press \"Put the phone down\".")
    $ put_phone_down()
    $ phone_think("TEST: step 8 part 1 finished. Look around, then close the game.")
    jump test_phones_look_around_wait

# The DM on Emma's phone, if it is opened. Then back to browsing her phone.
label test_phones_step8_1_dm:
    $ current_contact = "tammy"
    $ current_status = "online"
    $ play_chat([
        them("Did you see what Dom posted?? :shocked:"),
        them("A photo of me ASLEEP on his sofa. With my mouth open. For the whole world to see."),
        me("I saw. I've already liked it. Twice. :laughing:"),
        them("I'm breaking up with both of you."),
    ], app="instagab")
    jump test_phones_step8_1_browse


# WHAT YOU SHOULD SEE IN test_phones_step8_2 (start a NEW game first)
# Posts by short name.
#   1. A new post goes on <emma_nm>'s page, named "test_emma_dress". The game
#      finds it by that name and opens its comments by itself. Look, then
#      press Carry on.
#   2. A thought says whose post it found, and lists every post that has a
#      name so far (Megan's and Bethany's starting posts, and the new one).
#   The real check: play Day 1 as normal. <emma_nm>'s tagged post and
#   <tammy_nm>'s club picture are now found by their names (emma_tagged,
#   tammy_club) and must play exactly as before.
label test_phones_step8_2:
    $ ig_add_post("emma", {"name": "test_emma_dress", "image": "emma_outfit_2", "caption": "New dress. Thoughts?", "likes": 12, "time": "just now"})
    $ phone_think("TEST step 8 part 2: a new post on <emma_nm>'s page, called test_emma_dress. The game finds it by name and opens its comments.")
    show screen phone_homescreen
    $ ig_open_comments("test_emma_dress")
    $ browse_phone("Carry on", hint="These are the comments of test_emma_dress, opened by its name. Look, then press \"Carry on\".")
    $ ig_leave_now()
    $ test_where = ig_find("test_emma_dress")
    $ phone_think("TEST: found it by name, on <" + test_where[0] + "_nm>'s page. Posts with names so far: " + ", ".join(ig_post_names()) + ". Step 8 part 2 test finished: look around, then close the game.")
    jump test_phones_look_around_wait


# WHAT YOU SHOULD SEE IN test_phones_step8_3 (start a NEW game first)
# Comment menus per person. One new post on <tammy_nm>'s page has a menu for
# <sam_nm> AND a different one for <emma_nm>.
#   1. <sam_nm>'s phone: the post's comments open. Tap "Add a comment...":
#      HIS buttons. Pick one: it goes up under his name, and <tammy_nm> replies.
#   2. <sam_nm> picks up <emma_nm>'s phone (slide, then her code). The same
#      post opens: his comment is there. "Add a comment..." now shows HER
#      buttons, and what you pick goes up under HER name.
#   The hint box (top left) says what to do at each step.
label test_phones_step8_3:
    $ ig_add_post("tammy", {
        "name": "test_tammy_paris",
        "image": "tammy_1",
        "caption": "Guess who's going to Paris for New Year?",
        "likes": 96,
        "time": "just now",
        "ratio": 1.25,
        "comment_menu": {
            "sam": [
                comment_option("Paris! Look at you. Have the best time.", label="Nice",
                               replies=[("tammy", "Thank you! I'll send you both a postcard.")]),
                comment_option("Does Dom know what he's in for?", label="Tease",
                               replies=[("tammy", "He has absolutely no idea.")]),
            ],
            "emma": [
                comment_option("I am SO jealous. Bring me back something French.", label="Jealous",
                               replies=[("tammy", "A macaron or a Frenchman?")]),
                comment_option("Who took this photo?? He's got a good eye.", label="Nosy",
                               replies=[("tammy", "Wouldn't you like to know.")]),
            ],
        },
    })
    $ phone_think("TEST step 8 part 3: <tammy_nm> has posted. First, my own phone: my comment buttons.")
    show screen phone_homescreen
    $ ig_open_comments("test_tammy_paris")
    $ ig_run_scene("Tap \"Add a comment...\": these are MY buttons. Pick one.")
    $ ig_leave_now()
    $ phone_think("TEST part 2: now the same post on <emma_nm>'s phone.")
    $ borrow_phone("emma")
    $ unlock_phone("emma")
    $ ig_open_comments("test_tammy_paris")
    $ ig_run_scene("My comment is there. Tap \"Add a comment...\": these are HER buttons. Pick one: it goes up under her name.")
    $ ig_leave_now()
    $ put_phone_down()
    $ phone_think("TEST: step 8 part 3 finished. Look around, then close the game.")
    jump test_phones_look_around_wait


# WHAT YOU SHOULD SEE IN test_phones_step8_4 (start a NEW game first)
# Likes by name. The hint box (top left) says what to do at each step.
#   1. <sam_nm>'s phone. Two new posts in his feed: <bethany_nm>'s glam picture
#      (bethany_glam) and <emma_nm>'s garden picture (test_emma_garden).
#      Tap the heart on both. Tap a likes count: the list of who liked it.
#      A few seconds after liking <bethany_nm>'s picture, her DM arrives:
#      open it. (bethany_to_sam goes up by 1 when he likes it.) Liking
#      <emma_nm>'s picture sends her DM too, and sam_to_emma goes up by 1.
#   2. Press Carry on: a thought says what liked("sam", "bethany_glam") found.
#      Then <megan_nm> likes <emma_nm>'s garden picture (ig_like, in the story).
#   3. <sam_nm> picks up <emma_nm>'s phone. Her bell has "liked your
#      picture" from <sam_nm> (if you liked it) and from <megan_nm>. Only her
#      phone gets these: they are notices for the person who posted.
label test_phones_step8_4:
    $ ig_follow("bethany")
    $ ig_add_post("emma", {
        "name": "test_emma_garden",
        "image": "emma_outfit_3",
        "caption": "Sunday in the garden. Coffee, sunshine, nobody needs me for an hour.",
        "likes": 31,
        "time": "just now",
        "liked_by": ["tammy"],
        "on_like": {
            "sam": like_reaction(change={"sam_to_emma": 1},
                                 dm=("emma", "test_phones_step8_4_emma_dm", "Saw that like, mister...")),
        },
    })
    $ ig_add_post("bethany", {
        "name": "bethany_glam",
        "image": "bethany_3",
        "caption": "Full glam tonight. Lashes, liner, wet-look gloss. Worth the two hours?",
        "likes": 143,
        "time": "just now",
        "ratio": 1.25,
        "liked_by": ["megan"],
        "on_like": {
            "sam": like_reaction(change={"bethany_to_sam": 1},
                                 remember="sam_liked_bethany_glam",
                                 dm=("bethany", "test_phones_step8_4_dm", "Oh, so you liked that one...")),
        },
    })
    $ phone_think("TEST step 8 part 4: likes by name. <bethany_nm> and <emma_nm> have both posted.")
    show screen phone_homescreen
label test_phones_step8_4_browse:
    $ browse_phone("Carry on", hint="Open InstaGab. Like <bethany_nm>'s glam picture and <emma_nm>'s garden picture (the heart). Tap a likes count to see who liked it. Each of them sends a DM a few seconds after you like hers: open them. Then press \"Carry on\".")
    $ test_liked = liked("sam", "bethany_glam")
    $ phone_think("TEST: liked(\"sam\", \"bethany_glam\") says " + ("YES, I like it." if test_liked else "NO, I don't like it (or I took it back).") + " Now, in the story, <megan_nm> likes <emma_nm>'s garden picture.")
    $ ig_like("megan", "test_emma_garden")
    $ phone_think("TEST part 3: <sam_nm> picks up <emma_nm>'s phone. Check her InstaGab bell.")
    $ borrow_phone("emma")
    $ unlock_phone("emma")
    $ browse_phone("Put the phone down", hint="Open her InstaGab and tap the bell: who liked her picture. Then press \"Put the phone down\".")
    $ put_phone_down()
    $ phone_think("TEST: step 8 part 4 finished. Look around, then close the game.")
    jump test_phones_look_around_wait

# Bethany's DM, set off by Sam liking her glam picture. It plays on Sam's
# phone, then goes back to browsing.
# Emma's DM, set off by Sam liking her garden picture (the outfit he picked).
label test_phones_step8_4_emma_dm:
    $ current_contact = "emma"
    $ current_status = "online"
    $ play_chat([
        them("Saw that like, mister. :smirk:"),
        them("Okay, fine. You were right. I DO look good in this."),
        me("Good enough to eat, honey."),
        them("Behave. Dinner first. :kiss:"),
    ], app="instagab")
    jump test_phones_step8_4_browse

label test_phones_step8_4_dm:
    $ current_contact = "bethany"
    $ current_status = "online"
    $ play_chat([
        them("Oh, so you liked that one... :smirk:"),
        them("Go on then. What did you like the most? The mascara, or the wet-look lips?"),
        me("Honestly? The lips. I zoomed in. More than once."),
        them("I knew it. Men always say the eyes, but they're always looking at the mouth. :devil:"),
        them("I'll wear that gloss again. Just for you."),
    ], app="instagab")
    jump test_phones_step8_4_browse


# WHAT YOU SHOULD SEE IN test_phones_step8_5 (start a NEW game first)
# Notices that behave like a real phone. The hint box (top left) says what to
# do at each step.
#   1. <sam_nm>'s home screen. <bethany_nm> posts (banner and sound), then
#      <emma_nm> posts (banner and sound), then <megan_nm> posts: no banner,
#      because <sam_nm> does not follow her. The red circle on InstaGab says 2.
#   2. Open the bell: two "posted a new picture" rows. Tap <bethany_nm>'s row:
#      her post opens. Back in the bell, only <emma_nm>'s row is left.
#   3. <tammy_nm> likes <sam_nm>'s abs picture. Like <emma_nm>'s new picture
#      (the heart counts as seeing it): her row goes. Open your own abs picture
#      big from your profile: <tammy_nm>'s row goes. The bell is empty.
#   4. <sam_nm> picks up <emma_nm>'s phone. She follows <bethany_nm> too, so her
#      bell has "posted a new picture" from <bethany_nm>, and "liked your
#      picture" from <sam_nm>.
label test_phones_step8_5:
    $ ig_follow("bethany")
    $ ig_follow("bethany", by="emma")
    show screen phone_homescreen
    $ phone_think("TEST step 8 part 5: notices. Watch the home screen: <bethany_nm>, <emma_nm> and <megan_nm> are about to post.")
    $ renpy.pause(1.0, hard=True)
    $ ig_add_post("bethany", {
        "name": "test_bethany_gym",
        "image": "bethany_2",
        "caption": "Leg day. Don't talk to me.",
        "likes": 96,
        "time": "just now",
        "ratio": 1.25,
    })
    $ renpy.pause(notify_time + 1.0, hard=True)
    $ ig_add_post("emma", {
        "name": "test_emma_coffee",
        "image": "emma_outfit_1",
        "caption": "First coffee of the day. Don't talk to me either.",
        "likes": 24,
        "time": "just now",
    })
    $ renpy.pause(notify_time + 1.0, hard=True)
    $ ig_add_post("megan", {
        "name": "test_megan_desk",
        "image": "megan_1",
        "caption": "Day three at the new desk.",
        "likes": 40,
        "time": "just now",
    })
    $ renpy.pause(1.0, hard=True)
    $ test_count = ig_pending_count()
    $ phone_think("TEST: the red circle on InstaGab should say 2. The game counts " + str(test_count) + ". (<megan_nm>'s post adds nothing: <sam_nm> does not follow her.)")
    $ browse_phone("Carry on", hint="Open InstaGab and tap the bell. Tap <bethany_nm>'s \"posted\" row: her post opens. Tap the bell again: only <emma_nm>'s row is left. Then press \"Carry on\".")
    $ test_emma_key = ":".join(ig_where("test_emma_coffee"))
    $ test_waiting = any(p.get("post") == test_emma_key for p in ig_pending_rows())
    $ phone_think("TEST: <emma_nm>'s notice is " + ("still waiting, good." if test_waiting else "GONE (it should still be waiting, unless you opened her post).") + " Now, in the story, <tammy_nm> likes <sam_nm>'s abs picture.")
    $ ig_like("tammy", "sam_abs")
    $ browse_phone("Carry on", hint="Open the bell: <tammy_nm> liked your picture. In the feed, like <emma_nm>'s coffee picture (the heart): her row goes. Then open your profile and tap your abs picture to see it big: <tammy_nm>'s row goes. The bell should be empty. Then press \"Carry on\".")
    $ test_count = ig_pending_count()
    $ phone_think("TEST: the bell now holds " + str(test_count) + " (0 if you looked at both). Now <sam_nm> picks up <emma_nm>'s phone.")
    $ borrow_phone("emma")
    $ unlock_phone("emma")
    $ browse_phone("Put the phone down", hint="Open her InstaGab and tap the bell: <bethany_nm> posted a new picture (she follows her too), and <sam_nm> liked her coffee picture. Then press \"Put the phone down\".")
    $ put_phone_down()
    $ phone_think("TEST: step 8 part 5 finished. Look around, then close the game.")
    jump test_phones_look_around_wait


# WHAT YOU SHOULD SEE IN test_phones_step8_6 (start a NEW game first)
# Part 6: every InstaGab person now has their own file in writer/instagab/.
# Nothing should look different. Plus the new read ticks.
#   1. A thought lists who has an InstaGab page (read from the new files).
#   2. Open InstaGab: <bethany_nm>'s selfie is in the feed. Open your own page
#      and hers: the same bios, numbers and pictures as before.
#   3. A chat with <bethany_nm> while she is online. Your first two messages
#      turn blue a moment after they go. The last one stays grey (it is
#      written with read=False), and she goes offline without reading it.
label test_phones_step8_6:
    $ ig_follow("bethany")
    show screen phone_homescreen
    $ phone_think("TEST step 8 part 6. The InstaGab pages found: " + ", ".join(sorted(ig_people)) + ". <sam_nm> follows at the start: " + ", ".join(ig_start_list("sam")) + ".")
    $ browse_phone("Carry on", hint="Open InstaGab. Look at your own page and <bethany_nm>'s (tap her name on her selfie): they should look just as before. Then press \"Carry on\".")
    $ phone_think("TEST part 3: the read ticks. <bethany_nm> is online. Watch the ticks on your messages.")
    $ current_contact = "bethany"
    $ current_status = "online"
    $ play_chat([
        them("You're up late. :smirk:"),
        me("Can't sleep. Watch these ticks go blue."),
        me("This one too. You're online, so you've read it."),
        me("And this one stays grey. You saw it pop up and ignored me.", read=False),
    ])
    $ phone_think("TEST: the first two of your messages turned blue while she was online. The last one stayed grey. Step 8 part 6 finished. Look around, then close the game.")
    jump test_phones_look_around_wait


# WHAT YOU SHOULD SEE IN test_phones_step8_7 (start a NEW game first)
#     jump test_phones_step8_7
# The Followers and Following lists. For the test, <tammy_nm> follows <sam_nm>
# and <emma_nm>, <megan_nm> follows <sam_nm>, and <emma_nm> follows <sam_nm>
# and <tammy_nm> (in a real story this is follows= in each person's file).
#   1. Open InstaGab and tap your avatar at the top: your page. Tap Followers:
#      <emma_nm>, <megan_nm> and <tammy_nm>, with a gold line between them,
#      and "and 64 others" under them.
#   2. Tap <tammy_nm>: her page. Tap her Following: <sam_nm> and <emma_nm>.
#      The back arrow goes back one page at a time.
#   3. Tap Following on your own page: <emma_nm>, <tammy_nm> and <bethany_nm>.
label test_phones_step8_7:
    $ ig_follow("bethany")      # so Sam's feed has a post and InstaGab can be opened
    $ ig_follow("sam", by="tammy")
    $ ig_follow("emma", by="tammy")
    $ ig_follow("sam", by="megan")
    $ ig_follow("sam", by="emma")
    $ ig_follow("tammy", by="emma")
    show screen phone_homescreen
    $ phone_think("TEST step 8 part 7: the Followers and Following lists. <sam_nm>'s followers in the game: " + ", ".join(ig_follower_ids("sam")) + ".")
    $ browse_phone("Carry on", hint=[
        hint_step("Open InstaGab.", screen="instagab_feed"),
        hint_step("Tap your avatar at the top: your own page.", screen="instagab_profile", who="sam"),
        hint_step("Tap Followers.", screen="instagab_follows", who="sam", which="followers"),
        hint_step("Tap <tammy_nm>.", screen="instagab_profile", who="tammy"),
        hint_step("Tap her Following.", screen="instagab_follows", who="tammy", which="following"),
        hint_step("Use the back arrow until you are on your own page again.", screen="instagab_profile", who="sam"),
        hint_step("Tap your own Following.", screen="instagab_follows", who="sam", which="following"),
    ])
    $ phone_think("TEST: step 8 part 7 finished. Look around, then close the game.")
    jump test_phones_look_around_wait


# WHAT YOU SHOULD SEE IN test_phones_step8_8 (start a NEW game first)
#     jump test_phones_step8_8
# Emma's InstaGab. <sam_nm> picks up her phone and looks through her InstaGab.
# The hint box gives one step at a time:
#   1. Her InstaGab icon has a red 1: an unread DM from <clyde_nm>.
#   2. Her page: the red dress picture (liked by <tammy_nm> and <clyde_nm>).
#   3. Her Following: <sam_nm>, <tammy_nm> and <clyde_nm>.
#   4. <clyde_nm>'s page: his gym picture, and he follows her.
#   5. Message: their Friday night DM with his two pictures, and his unread
#      message from 09:12 at the bottom. Opening it marks it read.
#   6. A thought says whether that counted as snooping.
label test_phones_step8_8:
    $ test_snoop_before = get_counter("sam_snooping")
    $ phone_think("TEST step 8 part 8: <emma_nm>'s InstaGab. <sam_nm> picks up her phone.")
    $ borrow_phone("emma")
    $ unlock_phone("emma")
    $ browse_phone("Put the phone down", hint=[
        hint_step("Open her InstaGab. (The red 1 is a DM waiting.)", screen="instagab_feed"),
        hint_step("Tap her avatar at the top: her page.", screen="instagab_profile", who="emma"),
        hint_step("Tap her Following.", screen="instagab_follows", who="emma", which="following"),
        hint_step("Tap <clyde_nm>.", screen="instagab_profile", who="clyde"),
        hint_step("Tap Message: their DMs.", screen="instagab_dm_history", who="clyde"),
        hint_step("Read his message from this morning, at the bottom."),
    ])
    $ put_phone_down()
    $ test_snoop_after = get_counter("sam_snooping")
    $ test_who = read_by_someone_else("emma", "clyde")
    $ phone_think("TEST: <clyde_nm>'s message was " + ("read by " + str(test_who) + " (not Emma)." if test_who else "not opened.") + " sam_snooping went from " + str(test_snoop_before) + " to " + str(test_snoop_after) + ".")
    $ phone_think("TEST: step 8 part 8 finished. Look around, then close the game.")
    jump test_phones_look_around_wait

