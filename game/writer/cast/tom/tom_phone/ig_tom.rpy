##############################################################################
# ig_tom.rpy - TOM'S INSTAGAB PAGE: how it looks when the game starts
#
# The guide to these lines is writer/cast/ig_template.rpy.
# A post is named by its picture. days= is how many days before the story
# starts it was posted. Buttons, thoughts and DMs belong in the story files.
# Names: never type a name. Use the tokens (<sam_nm>, <tom_nk>...).
##############################################################################

init 1:
    $ insta_profile("tom", "Five-a-side, bad crisps, punching above my weight.", followers=203, following=188)
    $ insta_follow("tom", "cindy")
    $ insta_follow("tom", "sam")
    $ insta_follow("tom", "emma")
    $ insta_follow("tom", "tammy")

    $ insta_post("tom", "tom_ig_1", "Lost 6-4. I blame the crisps.", likes=31, days=5, ratio=1.25)
    $ insta_like("emma", "tom_ig_1")

    $ insta_post("tom", "tom_ig_2", "Freshly showered, what should I wear? :smirk:", likes=49, days=1, ratio=1.25)
    $ insta_like("cindy", "tom_ig_2")
    $ insta_comment("cindy", "tom_ig_2", "Me :kiss:")
