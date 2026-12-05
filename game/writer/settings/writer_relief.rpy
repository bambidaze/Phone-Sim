##############################################################################
# writer_relief.rpy - SETTINGS FOR THE RELIEF SCENES (Sam alone, watching something)
#
# The scenes themselves are in writer/story/days/relief.rpy. This file holds only the
# switches. Nothing else needs to change to turn the scenes on or off.
#
# HOW IT WORKS
#   The day file calls  call relief_check_sam  at a quiet moment (Day 1 afternoon, after
#   Tammy's chat). The check plays the scene when Sam's horniness level is "urgent"
#   (set by levels= on sam_horny in writer_counters.rpy), or always while the test switch
#   below is True. At "restless" he only gets a thought. At "calm" nothing happens.
##############################################################################

# True: the scene plays every time the check is called, whatever his horniness is.
# Use it to see the scene without waiting for the numbers to climb. SET THIS TO False
# BEFORE YOU RELEASE THE GAME.
define relief_force_test = False

# True: the placeholder video plays on the sideways phone. False: the scene skips the
# video and goes straight to his thoughts (use it if the video gives any trouble).
define relief_show_video = True

# While testing: set this to "drunk" or "high" and the scene starts with Sam in that state,
# so the options that state opens (the new ones, with "did he like it?") show on the menu.
# None = no test state. Only used while relief_force_test is True.
define relief_test_state = None

# The most times he can go again in one scene (after each one the game asks "Watch another
# one?"). Every time he cums, his horniness drops and his resting level creeps up a little
# (orgasm_rest_rise in writer_counters.rpy), so repeating is not free.
define relief_max_rounds = 3

# While testing (relief_force_test = True): the first time the scene plays, Sam's stats are
# lifted to at least these values, so the whole option tree is open and the repeat boosts
# show. Counters not listed are left alone. None = no lift. Only used while
# relief_force_test is True, so it goes away with the switch. It changes Sam's numbers
# for the rest of the test run too (Bethany's gates and so on).
define relief_test_stats = {
    "sam_corruption": 80,
    "sam_same_sex_interest": 50,
    "sam_trans_interest": 50,
    "sam_feminization": 10,
}

# WHERE THE SCENE RUNS
#   "tablet"  the phone slides off to the right (only its left edge stays showing), the tablet
#             slides in from the left to about the middle, and the whole scene runs on the
#             tablet: the menus, the cards and the video. At the end they swap back.
#   "phone"   the earlier version: the sideways phone plays the video, on the phone.
define relief_device = "tablet"

# Real videos. Each option id lists its videos as (video file, picture file). The first
# one is played; options not listed here keep their placeholder. If a file is missing
# the placeholder plays instead.
define relief_real_videos = {
    "sissy_hypno": [
        ("writer/media/videos/landscape/sissy/sissy_1.webm",
         "writer/media/videos/landscape/sissy/sissy_1.png"),
    ],
}


# EDGING (see relief.rpy and the "rounds" in relief_video_lines.rpy)
# How many times he must hold back before the next release is forced (the imprint).
define relief_edges_to_imprint = 2

# How much of his horniness the forced release takes (0 to 100). A normal release takes
# the amount for his corruption level (orgasm_drop_percent in writer_counters.rpy); the forced
# one is a full, shaking release.
define relief_forced_percent = 100

# DREAMS (dreams.rpy)
# True: while testing, a dream plays at the end of every day on which he has any imprint.
# False: the real rule, a dream only if he went to bed horny or made an imprint that day.
# SET THIS TO False BEFORE YOU RELEASE THE GAME.
define dream_force_test = False
