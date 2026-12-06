##############################################################################
# ig_megan.rpy - MEGAN'S INSTAGAB PAGE
#
# One file per person on InstaGab, named after their character id. The game
# finds it by itself. What each line means is in ig_template.rpy (this folder).
# Names: never type a name. Use the tokens (<sam_nm>, <tammy_nk>...).
##############################################################################

init 1 python:

    # Megan's picture is the one Alex sends in his chat (megan_1).
    ig_page("megan",
        bio       = "New job, new start.",
        followers = 212,
        following = 187,
        posts = [
            {"name": "megan_new_job", "image": "megan_1", "caption": "starting job on Monday how do I look?",
             "likes": 24, "time": "Monday"},
        ],
    )
