##############################################################################
# ig_emma.rpy - EMMA'S INSTAGAB PAGE: how it looks when the game starts
#
# The guide to these lines is writer/cast/ig_template.rpy.
# A post is named by its picture. days= is how many days before the story
# starts it was posted. Buttons, thoughts and DMs belong in the story files.
# Names: never type a name. Use the tokens (<sam_nm>, <tammy_nk>...).
##############################################################################

init 1:
    # Her account is still new. She doesn't follow Alex.
    $ insta_profile("emma", "Wife. Chocolate addict. Business owner. Handbag collector.", followers=5, following=5)
    $ insta_follow("emma", "sam")
    $ insta_follow("emma", "tammy")
    $ insta_follow("emma", "barbara")
    $ insta_follow("emma", "tom")
    $ insta_follow("emma", "clyde")

    # A night out with Sam (chips and curry sauce), a week before the game starts.
    $ insta_post("emma", "emma_ig_2", "Night out with my man. Chips and curry sauce. Legend!", likes=32, days=8)
    $ insta_like("tammy", "emma_ig_2")

    # Her red dress from New Year's Eve, posted the day before the game starts.
    $ insta_post("emma", "emma_ig_red", "Forgot to post the dress I wore at New Year! :wink:", likes=96, days=1)
    $ insta_like("tammy", "emma_ig_red")
    $ insta_comment("tammy", "emma_ig_red", "Va va VOOM :fire:")
