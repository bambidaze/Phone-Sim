##############################################################################
# ig_tom.rpy - TOM'S INSTAGAB PAGE: how it looks when the game starts
#
# The guide to these lines is writer/cast/ig_template.rpy.
# A post is named by its picture. Posts show in the order written: the last
# one is the newest. Buttons, thoughts and DMs belong in the story files.
# Names: never type a name. Use the tokens (<sam_nm>, <tom_nk>...).
##############################################################################

init 1:
    $ insta_profile("tom", "Five-a-side, bad crisps, punching above my weight.", followers=203, following=188)
    $ insta_follow("tom", "sam")
    $ insta_follow("tom", "emma")
