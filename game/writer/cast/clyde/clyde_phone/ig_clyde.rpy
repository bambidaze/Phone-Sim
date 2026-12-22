##############################################################################
# ig_clyde.rpy - CLYDE'S INSTAGAB PAGE: how it looks when the game starts
#
# The guide to these lines is writer/cast/ig_template.rpy.
# Clyde is only on InstaGab. The old private messages with Emma are in
# writer/cast/emma/emma_phone/phone_emma.rpy.
##############################################################################

init 1:
    $ insta_profile("clyde", "Gym. Grind. Good times.", followers=2340, following=512)
    $ insta_follow("clyde", "emma")

    $ insta_post("clyde", "clyde_ig_1", "No days off.", likes=214, days=3)
    $ insta_like("emma", "clyde_ig_1")
