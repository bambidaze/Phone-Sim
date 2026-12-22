##############################################################################
# ig_alex.rpy - ALEX'S INSTAGAB PAGE: how it looks when the game starts
#
# The guide to these lines is writer/cast/ig_template.rpy.
# A post is named by its picture. days= is how many days before the story
# starts it was posted. Buttons, thoughts and DMs belong in the story files.
# Names: never type a name. Use the tokens (<sam_nm>, <alex_nk>...).
##############################################################################

init 1:
    $ insta_profile("alex", "Work hard, play harder. Season ticket holder. Terrible influence.", followers=418, following=602)
    $ insta_follow("alex", "sam")
    $ insta_follow("alex", "barbara")
    $ insta_follow("alex", "megan")

    $ insta_post("alex", "alex_ig_1", "Today is a good day.", likes=73, days=3, ratio=1.25)
    $ insta_like("barbara", "alex_ig_1")
    $ insta_like("sam", "alex_ig_1")
    $ insta_comment("barbara", "alex_ig_1", ":fire::fire::fire: Hey handsome husband")
    $ insta_comment("sam", "alex_ig_1", "It's amazing how far advanced plastic surgery has gotten. :laughing:")
