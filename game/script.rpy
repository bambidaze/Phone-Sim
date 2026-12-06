##############################################################################
# script.rpy - WHERE THE GAME STARTS
#
# The player chooses everyone's names (names.rpy), then day_master.rpy picks
# the day to play. There should be no need to change this file.
##############################################################################

label start:
    scene black

    # The player chooses everyone's names.
    call name_setup

    # Each phone gets what is already on it (game/writer/phones/).
    $ phone_fill_start()

    # Hand control to the day master
    jump day_master