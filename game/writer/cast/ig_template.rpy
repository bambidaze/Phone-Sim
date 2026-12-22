##############################################################################
# ig_template.rpy - THE WRITER'S GUIDE TO INSTAGAB
#
# This file does nothing in the game: every line is a note. Copy from it.
# To see it working, play writer/story/examples/example_instagab.rpy.
#
# THREE RULES
#   1. One line for each thing that happens.
#   2. WHO comes first, then the picture, then the words.
#   3. WHO is the person's id ("sam", "emma"). It never changes. A name INSIDE the
#      words is a tag, because the player can change names:
#          Wrong:  $ insta_reply("emma", "Behave, Tammy!")
#          Right:  $ insta_reply("emma", "Behave, <tammy_nm>!")
#      <tammy_nm> is the first name, <tammy_nk> the nickname.
#
#
# 1. ADDING A PERSON
# ------------------
#   a. Give them a character line in writer/settings/writer_game_setup.rpy.
#   b. Their profile picture:  writer/cast/<id>/<id>_phone/<id>_avatar.png
#   c. Their page:             writer/cast/<id>/<id>_phone/ig_<id>.rpy
#      It holds what is there BEFORE the game starts:
#
#   init 1:
#       $ insta_profile("emma", "Wife. Mom. Business owner.", followers=32, following=18)
#       $ insta_follow("emma", "tammy")
#       $ insta_post("emma", "emma_ig_red", "Still fits :wink:", likes=96, days=4)
#       $ insta_like("tammy", "emma_ig_red")
#       $ insta_comment("tammy", "emma_ig_red", "Va va VOOM :fire:")
#
#   A post is known by its picture's short name (writer_pictures_and_videos.rpy), so
#   each picture can be posted once.
#   days=4 means posted 4 days before the story starts. The game writes the words ("4 days
#   ago") and puts the feed in order, newest first. For your own words, add time= as well:
#       days=4, time="New Year's Eve"
#   ratio=1.25 at the end of insta_post makes the picture taller.
#
#
# 2. IN THE STORY: OTHER PEOPLE
# -----------------------------
#   $ insta_post("emma", "emma_1", "Lazy Sunday.")       a new post, at the top of the feed
#   $ insta_like("tammy", "emma_1")
#   $ insta_comment("tammy", "emma_1", "Stunning!")
#   $ insta_tag("emma", "emma_1")                        "tagged you in a post"
#   $ insta_follow("emma", "sam")                        Emma follows Sam
#   $ insta_unfollow("emma", "sam")
#   $ insta_follow_request("emma")                       the player accepts or declines
#   $ insta_followers("sam", 3)                          3 more followers
#   $ insta_online("tammy", True)                        green circle (False = red)
#
#   A person's posts are in the player's feed only if the player follows them.
#
#
# 3. COMMENT BUTTONS: AN EXAMPLE TO COPY
# --------------------------------------
#   The path. Finish one button and everything under it before you start the next.
#
#       BEAUTIFUL           Emma: "Charmer."                         the end
#       HAPPY MEMORIES      Emma: "Hehe, shhh! Don't tell everyone that!"
#                           Tammy: "Get a room, you guys!"
#           TONIGHT?        Emma: "Thought you'd never ask."         the end
#
#   # BEAUTIFUL
#   $ insta_button("sam", "emma_ig_red", "Beautiful", "You look beautiful.")
#   $ insta_reply("emma", "Charmer.")
#
#   # HAPPY MEMORIES
#   $ insta_button("sam", "emma_ig_red", "Happy memories", "It looked really good on the floor of our bedroom, honey.")
#   $ insta_reply("emma", "Hehe, shhh! Don't tell everyone that!")
#   $ insta_reply("tammy", "Get a room, you guys!")
#
#   # HAPPY MEMORIES > TONIGHT?
#   $ insta_button("sam", "emma_ig_red", "Tonight?", "Shall we put it back there tonight?", after="Happy memories")
#   $ insta_reply("emma", "Thought you'd never ask.")
#
#   insta_button:  who comments, the picture, the words on the button, the comment
#   insta_reply:   who answers the button above, and what they say
#
#   Extras, at the end of an insta_button line:
#       after="Happy memories"        a follow-up: shows once that button was picked
#       optional=True                 the story doesn't wait for this button
#       change={"emma_to_sam": 1}     moves a counter
#
#
# 4. OTHER THINGS THE PLAYER CAN DO
# ---------------------------------
#   A thought instead of buttons, when they tap "Add a comment...":
#       $ insta_thought("sam", "tammy_2", "Better not. That's a bit too hot.")
#
#   The player posts a picture and picks its caption (2 to 4 captions):
#       $ insta_caption("Beach bonus", "Six months of 6am alarms.")
#       $ insta_caption("Not bad", "Not bad for 36, right?")
#       $ insta_my_post("sam", "sam_1")
#
#
# 5. PRIVATE MESSAGES
# -------------------
#   $ insta_dm("tammy", "tammy_chat")                    Tammy's message arrives
#   $ insta_reply_dm("tammy", "tammy_chat")              under a button: her answer is private
#   $ insta_when_liked("sam", "tammy_1", "tammy_chat")   it arrives if Sam likes her picture
#   Add words at the end for the line in the inbox: "Saw that like :smirk:"
#
#   The chat is written like a WhatsHup chat, in a label of its own. When it ends,
#   the game goes back to where it was by itself. Each label can be used once.
#       label tammy_chat:
#           $ insta_chat("tammy", [
#               them("Saw that like."),
#               me("What like?"),
#           ])
#
#
# 6. WAITING
# ----------
#   You don't need to do anything: the game waits until the player has commented, had
#   the thought and read the message, and the hint box says what to do.
#     Before a message, a call, a clock change or a day card, the player is then asked
#     to go back to the home screen. Before more InstaGab, they stay in InstaGab.
#
#   Write $ insta_wait() yourself only
#     - before a face-to-face scene
#     - between two pictures, if the first must be finished before the second
#   $ insta_wait(like="emma_1")                          they must like this picture
#   $ insta_wait(follow="emma")                          they must follow Emma
#   Your own hint: $ insta_wait(like="emma_1", hint="Emma is waiting for a like...")
#
#
# 7. MOVING THE PLAYER
# --------------------
#   $ insta_open("feed")            or "messages", a person's id, or a picture
#   $ insta_close()                 out of InstaGab, to the home screen
#   $ insta_browse("Done")          they look around until they press Done; nothing is required
#
#
# 8. WHAT DID THE PLAYER DO?
# --------------------------
#   if insta_picked("sam", "emma_ig_red", "Beautiful"):     picked that button (or caption)
#   if insta_commented("sam", "emma_ig_red"):               commented at all
#   if insta_liked("sam", "emma_ig_red"):
#   if insta_follows("sam", "emma"):
#
#
# IF SOMETHING GOES WRONG
# -----------------------
#   - The game stops with an error: read its last line. It names the line you wrote and
#     what is wrong (a misspelled id, a picture that was not posted, a missing label).
#   - Each line needs its $, its closing ) and a comma between its parts.
#   - The picture isn't in the feed: the player doesn't follow that person.
#   - No button shows: it belongs to whoever is first in the line, on their own phone.
#
# InstaGab's wording is in writer/settings/phone.rpy.
##############################################################################
