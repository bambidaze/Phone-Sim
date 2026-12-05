##############################################################################
# instagab_profiles.rpy - the people on InstaGab, and what is on their pages
#
# WRITER'S CHEAT SHEET
# This file holds who is on InstaGab and the pictures they had posted BEFORE the
# game starts. Anything that happens DURING the story (a new post, a new
# follower) is written in the character's day file, next to their chats. See
# the lines at the bottom of this box.
#
#   id          the character's id (from writer_game_setup.rpy, section
#               CHARACTERS). The avatar is found by itself:
#               writer/media/avatars/<id>_avatar.png
#   name        (leave it out) the name is the player's own choice for that
#               character, so it is never written in by hand. To force one,
#               add "name": "Some Name".
#   handle      (leave it out) the user name, such as sam_sharpe. It is made
#               from the character's name. To force one, add "handle": "..."
#   bio         the words under the avatar (names like <sam_nm> work)
#   followers   the number they start with. Nobody has to be created for them.
#   following   the same
#   posts       the pictures already on their page, newest first. A plain
#               number is an empty placeholder picture. A real post looks like:
#                   {"image": "wife_1", "caption": "text under the picture"}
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
#     if ig_commented("tammy", "a0"):  ...      has Sam commented on that post at all?
# ("s0" is the first post in a person's starting list, as in "posts" above. "a0" is the
# first post the story added to that person's page with ig_add_post.)
#
# STORY LINES (a new post, a new follower, a like, a DM banner...) are written in the
# day file, at the moment they happen. Their list is in the header of day_one.rpy.
# The number of posts on a page counts itself.
#
# How InstaGab looks (colours, sizes, wording) is in core_instagab.rpy.
##############################################################################

define ig_sam = {
    "id": "sam",
    "bio": "Husband. Dad. Coffee first, questions later.",
    "followers": 64,
    "following": 91,
    "posts": [1, 2, 3, 4, 5, 6],
}

define ig_emma = {
    "id": "emma",
    "bio": "Wife. Mom. Business owner.",
    "followers": 318,
    "following": 142,
    "posts": [],
}

# Megan's picture is the one Alex sends in his chat (megan_1).
define ig_megan = {
    "id": "megan",
    "bio": "New job, new start.",
    "followers": 212,
    "following": 187,
    "posts": [
        {"image": "megan_1", "caption": "starting job on Monday how do I look?", "likes": 24, "time": "Monday"},
    ],
}

# Bethany: a placeholder page. Change her bio and numbers as you like.
define ig_bethany = {
    "id": "bethany",
    "bio": "",
    "followers": 140,
    "following": 160,
    "posts": [
        {"image": "bethany_2", "likes": 87, "time": "3 days ago", "ratio": 1.25},
        2,
        3,
    ],
}

# Tammy: her club picture is added at 23:00 (day_one.rpy, d1_emma_post), so her page starts
# empty. Change her bio and numbers as you like.
define ig_tammy = {
    "id": "tammy",
    "bio": "Emma's business partner. Shopping, sparkle and the odd night out.",
    "followers": 1204,
    "following": 389,
    "posts": [],
}

# Everyone who has an InstaGab page. To add a person: make a profile like the
# ones above and add a line here.
define ig_people = {
    "sam": ig_sam,
    "emma": ig_emma,
    "megan": ig_megan,
    "bethany": ig_bethany,
    "tammy": ig_tammy,
}

# WHOSE POSTS APPEAR IN SAM'S FEED. The newest post comes first (posts that were
# there from the start keep the order of this list). Megan's post is on her own
# page, but is not in Sam's feed yet.
define ig_feed_from = ["emma", "tammy"]

# SAM'S MESSAGES: the conversations in his InstaGab inbox. A DM the story sends
# (ig_notify, in a day file) and every DM chat already played add themselves, so
# this list is only for extra rows that are shown and not opened. A line looks
# like this:
#     {"id": "emma", "text": "Love you x", "time": "9:14", "unread": True},
define ig_dm_items = [
]
