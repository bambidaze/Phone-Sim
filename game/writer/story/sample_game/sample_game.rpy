##############################################################################
# sample_game.rpy - THE SAMPLE GAME: WHERE IT STARTS
#
# A small game, built the way a full one is. Read the files in this order:
#   1. this file                      the names, then the first day
#   2. writer/story/day_master.rpy    which day plays next
#   3. day_01/day_one.rpy             the whole of Day 1, in order, from top to bottom
#   4. day_01/<name>_day1.rpy         what each person says that day
#      day_01/instagab_day1.rpy       what happens on InstaGab that day
#
# To make your own game, make a folder beside this one, writer/story/<your game>/, and
# build it the same way: one folder for each day, and one file for each person.
##############################################################################

label sample_game_start:
    scene black

    # The player chooses everyone's names, and what Tom calls them.
    call name_edit

    # Each phone gets what is already on it. (After the names, so the old chats use them.)
    $ phone_fill_start()

    # Day 1.
    $ store.current_day = 1
    jump day_master
