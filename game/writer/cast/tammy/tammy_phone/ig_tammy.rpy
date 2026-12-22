##############################################################################
# ig_tammy.rpy - TAMMY'S INSTAGAB PAGE: how it looks when the game starts
#
# The guide to these lines is writer/cast/ig_template.rpy.
# A post is named by its picture. days= is how many days before the story
# starts it was posted. Buttons, thoughts and DMs belong in the story files.
# Names: never type a name. Use the tokens (<sam_nm>, <tammy_nk>...).
##############################################################################

init 1:
    $ insta_profile("tammy", "Ex-dancer, ex-model. Your next girlfriend?! I drink, I smoke, I have fun!", followers=1204, following=389)
    $ insta_follow("tammy", "sam")
    $ insta_follow("tammy", "emma")

    # Sam has not liked or commented on her pictures yet.
    $ insta_post("tammy", "tammy_1", "Oh Hai, I see you found my boobs! :fire:", likes=231, days=14, ratio=1.25)
    $ insta_post("tammy", "tammy_2", "Does this sofa look soft and inviting? :wink:", likes=342, days=7, ratio=1.25)
