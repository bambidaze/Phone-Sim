##############################################################################
# ig_bethany.rpy - BETHANY'S INSTAGAB PAGE
#
# One file per person on InstaGab, named after their character id. The game
# finds it by itself. What each line means is in ig_template.rpy (this folder).
# Names: never type a name. Use the tokens (<sam_nm>, <tammy_nk>...).
##############################################################################

init 1 python:

    # A placeholder page. Change her bio and numbers as you like.
    ig_page("bethany",
        bio       = "",
        followers = 140,
        following = 160,
        posts = [
            {"name": "bethany_selfie", "image": "bethany_2", "likes": 87, "time": "3 days ago", "ratio": 1.25},
            2,
            3,
        ],
    )
