##############################################################################
# ig_cindy.rpy - CINDY'S INSTAGAB PAGE: how it looks when the game starts
#
# The guide to these lines is writer/cast/ig_template.rpy.
# A post is named by its picture. days= is how many days before the story
# starts it was posted. Buttons, thoughts and DMs belong in the story files.
# Names: never type a name. Use the tokens (<cindy_nm>, <tom_nk>...).
##############################################################################

init 1:
    $ insta_profile("cindy", "Always cold, always late, always worth it.", followers=534, following=310)
    # Sam and Emma don't know her page yet. Sam can find it on Tom's: his Following list,
    # or her comment under his picture.
    $ insta_follow("cindy", "tom")

    $ insta_post("cindy", "cindy_ig_1", "He told me to wear something warm, so I did. He never said anything about trousers. :smirk:", likes=97, days=6, ratio=1.25)
    $ insta_like("tom", "cindy_ig_1")
    $ insta_comment("tom", "cindy_ig_1", "I take it back. Never wear trousers again. :heart_eyes:")

    $ insta_post("cindy", "cindy_ig_2", "New year, new gym kit. Haven't actually made it to the gym yet. :laughing:", likes=142, days=1, ratio=1.25)
    $ insta_like("tom", "cindy_ig_2")
