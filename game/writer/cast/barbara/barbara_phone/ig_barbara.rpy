##############################################################################
# ig_barbara.rpy - BABS'S INSTAGAB PAGE: how it looks when the game starts
#
# The guide to these lines is writer/cast/ig_template.rpy.
# A post is named by its picture. days= is how many days before the story
# starts it was posted. Buttons, thoughts and DMs belong in the story files.
# Names: never type a name. Use the tokens (<sam_nm>, <alex_nk>...).
##############################################################################

init 1:
    $ insta_profile("barbara", "Wife, wine, white roses. In that order, most days.", followers=276, following=241)
    $ insta_follow("barbara", "alex")
    $ insta_follow("barbara", "emma")
    $ insta_follow("barbara", "tammy")

    $ insta_post("barbara", "barbara_ig_1", "New lip gloss :kiss:", likes=88, days=10, ratio=1.25)
    $ insta_like("alex", "barbara_ig_1")
    $ insta_like("emma", "barbara_ig_1")
    $ insta_comment("alex", "barbara_ig_1", "Available for kiss testing, cheap rates! :fire:")
    $ insta_comment("emma", "barbara_ig_1", "<barbara_nk> da babe!")

    $ insta_post("barbara", "barbara_ig_2", "Christmas is over and my jeans still fit. It's a miracle! :laughing:", likes=124, days=2, ratio=1.25)
    $ insta_like("alex", "barbara_ig_2")
    $ insta_like("emma", "barbara_ig_2")
    $ insta_like("tammy", "barbara_ig_2")
    $ insta_comment("alex", "barbara_ig_2", "That's my hot wife!")
    $ insta_comment("emma", "barbara_ig_2", "Gorgeous! And I'm stealing that top. :heart_eyes:")
