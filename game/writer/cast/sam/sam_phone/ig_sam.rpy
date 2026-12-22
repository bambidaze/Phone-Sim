##############################################################################
# ig_sam.rpy - SAM'S INSTAGAB PAGE: how it looks when the game starts
#
# The guide to these lines is writer/cast/ig_template.rpy.
# Names: never type a name. Use the tokens (<sam_nm>, <tammy_nk>...).
##############################################################################

init 1:
    # A page with no posts yet (the game shows blank tiles).
    $ insta_profile("sam", "Husband. Soccer fan. Go go Chelsea FC! Coffee is our friend.", followers=64, following=91)
    $ insta_follow("sam", "emma")
    $ insta_follow("sam", "tammy")
    $ insta_follow("sam", "alex")
    $ insta_follow("sam", "barbara")
    $ insta_follow("sam", "tom")
