##############################################################################
# ig_emma.rpy - EMMA'S INSTAGAB PAGE
#
# One file per person on InstaGab, named after their character id. The game
# finds it by itself. What each line means is in ig_template.rpy (this folder).
# Names: never type a name. Use the tokens (<sam_nm>, <tammy_nk>...).
##############################################################################

init 1 python:

    ig_page("emma",
        bio       = "Wife. Mom. Business owner.",
        followers = 318,
        following = 142,

        # Who she follows at the start: her Following list, and whose posts are
        # in HER feed (seen on her own phone).
        follows   = ["sam", "tammy", "clyde"],

        posts = [
            # The red dress Clyde mentions in his first DM (her old chats, phone_emma.rpy).
            {"name": "emma_red_dress", "image": "emma_red_1",
             "caption": "Dusted off the red dress for New Year's Eve. Still fits :wink:",
             "likes": 96, "time": "New Year's Eve", "liked_by": ["tammy", "clyde"],
             "comment_list": [("tammy", "Va va VOOM :fire:")]},
        ],
    )
