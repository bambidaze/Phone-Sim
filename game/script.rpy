##############################################################################
# script.rpy - WHERE THE GAME STARTS
#
# The player chooses everyone's names (names.rpy), then day_master.rpy picks
# the day to play. For now the game opens the menu of examples.
##############################################################################

label start:
    scene black

    # The player chooses everyone's names.
    call name_setup

    # Each phone gets what is already on it (game/writer/cast/<id>/).
    $ phone_fill_start()

    # The menu of examples (writer/story/examples/examples_menu.rpy).
    # To play your own story, change this line to:  jump story_next_or_end
    jump examples_menu
