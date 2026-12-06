##############################################################################
# ig_template.rpy - HOW AN INSTAGAB PAGE FILE WORKS (and one to copy)
#
# This file does nothing in the game: every line is a note.
#
# WRITER'S CHEAT SHEET
# Each file in this folder is one person's InstaGab page: who they are, who they
# follow, and the pictures they had posted BEFORE the game starts. Anything that
# happens DURING the story (a new post, a new follower) is written in the day
# file, next to the chats. See the lines at the bottom of this box.
#
# TO ADD A PERSON: copy the example at the bottom of this file into a new file
# called ig_<their id>.rpy (like ig_clyde.rpy), take the # off the front of its
# lines, and fill it in. Nothing else needs changing.
#
#   id          (the first thing in ig_page) the character's id (from writer_game_setup.rpy, section
#               CHARACTERS). The avatar is found by itself:
#               writer/media/avatars/<id>_avatar.png
#   name        (leave it out) the name is the player's own choice for that
#               character, so it is never written in by hand. To force one,
#               add  name = "Some Name",
#   handle      (leave it out) the user name, such as sam_sharpe. It is made
#               from the character's name. To force one, add  handle = "...",
#   bio         the words under the avatar (names like <sam_nm> work)
#   followers   the number they start with. Nobody has to be created for them.
#   following   the same
#   follows     who they follow at the start, like ["emma", "tammy"]. These people
#               show in their Following list, and they show in each of those
#               people's Followers list. For someone with a phone (the player,
#               Emma...) it is also whose posts are in their feed.
#               (Tap Followers or Following on a page in the game to see the lists.
#               The numbers above are the totals; anyone not named here shows as
#               "and 60 others".)
#   inbox       the player only: extra rows on the InstaGab messages page
#                   {"id": "emma", "text": "Love you x", "time": "9:14", "unread": True},
#   posts       the pictures already on their page, newest first. A plain
#               number is an empty placeholder picture. A real post looks like:
#                   {"name": "emma_beach", "image": "wife_1", "caption": "text under the picture"}
#               "name" is the post's SHORT NAME: the story finds the post by it
#               (ig_open_comments("emma_beach"), ig_commented("emma_beach")).
#               Any words with no spaces; each post needs its own.
#               "image" is a picture's short name from
#               writer_pictures_and_videos.rpy, the same one the chats use.
#               A post can also have
#                   "likes": 24            the likes it starts with
#                   "time": "2 hours ago"  the words under the post
#                   "ratio": 1.25          its own picture shape
#                   "comment_list": [("tammy", "Lovely!"), ("alex", "Nice one")]
#                                          who commented (their character id) and what
#                   "comment_menu": [...]  the pill menu Sam gets when he taps "Add a comment..."
#                                          on this post. See COMMENT MENUS below.
#                   "liked_by": ["clyde", "tammy"]   who already liked it (part of "likes");
#                                          tap the likes count in the game to see them
#                   "on_like": {"sam": like_reaction(...)}   what happens when that person
#                                          likes it: counters, a DM. See phone/instagab.rpy,
#                                          WHAT A LIKE SETS OFF.
#                   "comment_menu": {"sam": [...], "emma": [...]}
#                                          a menu for each person: whoever holds the phone
#                                          gets their own, and the comment goes up under
#                                          their name (on Emma's phone, as Emma)
#
# COMMENT MENUS. Each line in the menu is one pill:
#     comment_option("the comment Sam posts", label="short pill word",
#                    change={"tammy_to_sam": 1},        counters to move (optional)
#                    remember="tammy_pic_comment",     a name to remember it by (optional)
#                    value="racy",                     what to remember it as (leave out = the label)
#                    replies=[("tammy", "her reply")], comments that drop in afterwards (optional)
#                    then=[comment_option(...), ...],  the next menu, once the replies are in (optional)
#                    dm=("tammy", "tammy_dm_night1", "words in the inbox"))
#                                                      a DM lands in Sam's inbox at once, but only when
#                                                      the day's story is over and he is just browsing (optional)
#                    ends_browsing=True)               when its replies have landed, the browsing time the day
#                                                      file gave Sam ends at once (optional)
# Sam's comment goes to the TOP of the list, with the newest replies above it.
# In the day file, ask what he did:
#     if remembered_choice_is("tammy_pic_comment", "racy"):
#         $ ig_notify("dm", "tammy", chat="tammy_dm_night1")
#     if ig_commented("tammy_club"):  ...      has Sam commented on that post at all?
# (A post is always found by its short name, its "name". The old way, a person and a
# place like ig_commented("tammy", "a0"), still works.)
#
# STORY LINES (a new post, a new follower, a like, a DM banner...) are written in the
# day file, at the moment they happen. Their list is in the header of day_one.rpy.
# The number of posts on a page counts itself.
#
# How InstaGab looks (colours, sizes, wording) is in core_instagab.rpy.
##############################################################################

# THE EXAMPLE TO COPY (into ig_clyde.rpy, say, then take the # off each line):
#
# init 1 python:
#
#     ig_page("clyde",
#         bio       = "Gym. Golf. Grill.",
#         followers = 410,
#         following = 280,
#         follows   = ["emma"],              # who he follows at the start
#         posts = [
#             {"name": "clyde_golf", "image": "clyde_1", "caption": "Hole in one. Nearly.",
#              "likes": 52, "time": "yesterday", "liked_by": ["emma"]},
#             2, 3,
#         ],
#     )
