##############################################################################
# ig_clyde.rpy - CLYDE'S INSTAGAB PAGE
#
# One file per person on InstaGab, named after their character id. The game
# finds it by itself. What each line means is in ig_template.rpy (this folder).
# Names: never type a name. Use the tokens (<sam_nm>, <tammy_nk>...).
##############################################################################

init 1 python:

    # Emma followed him at 2:14 on New Year's morning, after three likes, and he
    # followed her back. His DMs to her are in her old chats (phone_emma.rpy).
    ig_page("clyde",
        bio       = "Gym. Grind. Good times.",
        followers = 2340,
        following = 512,
        follows   = ["emma"],
        posts = [
            {"name": "clyde_gym", "image": "clyde_ig_1", "caption": "No days off.",
             "likes": 214, "time": "New Year's Day", "liked_by": ["emma"]},
            2,
            3,
        ],
    )
