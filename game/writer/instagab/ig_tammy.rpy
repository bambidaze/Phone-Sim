##############################################################################
# ig_tammy.rpy - TAMMY'S INSTAGAB PAGE
#
# One file per person on InstaGab, named after their character id. The game
# finds it by itself. What each line means is in ig_template.rpy (this folder).
# Names: never type a name. Use the tokens (<sam_nm>, <tammy_nk>...).
##############################################################################

init 1 python:

    # Her club picture is added at 23:00 (day_one.rpy, d1_emma_post), so her page
    # starts empty. Change her bio and numbers as you like.
    ig_page("tammy",
        bio       = "Emma's business partner. Shopping, sparkle and the odd night out.",
        followers = 1204,
        following = 389,
        posts = [],
    )
