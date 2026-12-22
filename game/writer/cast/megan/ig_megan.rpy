##############################################################################
# ig_megan.rpy - MEGAN'S INSTAGAB PAGE: how it looks when the game starts
#
# The guide to these lines is writer/cast/ig_template.rpy.
##############################################################################

init 1:
    $ insta_profile("megan", "New job, new start.", followers=212, following=187)

    # The picture Alex sends in his chat.
    $ insta_post("megan", "megan_1", "starting job on Monday how do I look?", likes=24, days=6, time="Monday")
