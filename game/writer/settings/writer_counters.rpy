##############################################################################
# writer_counters.rpy - THE COUNTERS YOU USE IN THE STORY
#
# A counter is a number the story moves up and down (see the top of
# counters.rpy for everything you can do with them). Each one is listed once,
# here, with its start value. Nothing else needs to change when you add one.
#
# One line each:
#   new_counter("id", "Name shown in the counters table", start=20, group="Emma")
#
#   "id"       letters, numbers and _ only. The story uses it:
#                  change={"emma_to_sam": 1}
#              Suggested pattern, so they stay easy to find:
#                  <person>_to_sam      how a person feels about Sam   (emma_to_sam)
#                  sam_to_<person>      how Sam feels about them       (sam_to_emma)
#                  sam_<trait>          Sam himself                    (sam_corruption)
#                  <person>_<trait>     something about them           (emma_suspicion)
#   start=     where it begins (default 0)
#   low=, high=  the range (default 0 to 100). It can never go outside it.
#   floor=     the id of another counter this one can never drop below, like
#              a resting level: floor="emma_horny_base"
#              In a choice, change={"emma_horny": "reset"} drops it straight
#              down to that floor.
#   daily=     how much it moves by itself at the end of every day (overnight),
#              like daily=2. Negative to fall.
#   levels=    named levels, each name covering the values up to its number:
#                  levels=[(25, "straight-laced"), (50, "curious"), (75, "adventurous"), (100, "anything goes")]
#              The story asks:  if counter_level("sam_corruption") == "curious":
#   group=     a label to keep them sorted in this file (not shown in the game)
#
# The start values below are placeholders: set them to what the story needs.
#
# ORGASMS. In the story the writer only says that someone comes:
#     $ orgasm("sam")                        in a day file or a chat line
#     change={"orgasm": "sam"}               on a reply button (a list, ["sam", "emma"], for both)
# The game does the numbers (see ORGASMS in the settings at the bottom of this file).
##############################################################################

init python:

    # ----- Emma -----
    new_counter("emma_to_sam",      "Emma's love for Sam",      start=60, group="Emma")
    new_counter("sam_to_emma",      "Sam's love for Emma",      start=60, group="Emma")
    # Emma's own path (the wife track). Both are Emma only; Sam's own loyalty is sam_loyalty.
    #   wife_loyalty: how faithful she is to Sam (low = she is cheating, high = loyal)
    #   wife_sharing: how open she is to sharing the marriage (low = closed, high = open)
    new_counter("wife_loyalty",     "Emma's loyalty",           start=90, group="Emma")
    new_counter("wife_sharing",     "Emma's openness to sharing", start=10, group="Emma")
    # how horny she is right now, and her resting level (the lowest it drops to).
    # It creeps up every night; sex drops it to her resting level ("reset"), and
    # each time the resting level itself creeps up.
    new_counter("emma_horny_base",  "Emma's resting horniness", start=15, group="Emma")
    new_counter("emma_horny",       "Emma's horniness",         start=22, group="Emma", floor="emma_horny_base", daily=2)
    # how much she suspects Sam: rises when he is careless (late replies, a hidden
    # phone, a lie). The risk that goes with flirting and cheating.
    new_counter("emma_suspicion",   "Emma's suspicion",         start=0,  group="Emma")
    # how it FEELS to her when Sam is close to someone else (wife_sharing is what she allows)
    new_counter("emma_jealousy",    "Emma's jealousy",          start=10, group="Emma")
    # how drunk she is (and high). Set at the start of a night out, back to 0 when the
    # night ends. It loosens her gates on a night out (Day 6, night_day6.rpy).
    new_counter("emma_drunk",       "Emma's drunkenness",       start=0,  group="Emma",
                levels=[(29, "sober"), (59, "tipsy"), (100, "drunk")])

    # ----- Tammy -----
    new_counter("tammy_to_sam",     "Tammy's interest in Sam",  start=10, group="Tammy")
    new_counter("sam_to_tammy",     "Sam's interest in Tammy",  start=0,  group="Tammy")

    # ----- Cindy -----
    new_counter("cindy_to_sam",     "Cindy's interest in Sam",  start=0,  group="Cindy")

    # ----- Alex (two scores only) -----
    new_counter("alex_friendship",  "Alex's friendship with Sam", start=70, group="Alex")
    new_counter("alex_attraction",  "Alex's attraction to Sam", start=15, group="Alex")

    # ----- Megan -----
    new_counter("megan_to_sam",         "Megan's interest in Sam",   start=0, group="Megan")
    new_counter("sam_attraction_megan", "Sam's attraction to Megan", start=0, group="Megan")

    # ----- Tom -----
    new_counter("tom_feminization", "Tom's feminization",       start=0,  group="Tom")


    # ----- Sam: the route scores. These are the only scores the routes read. -----
    # dominance: low = submissive, high = dominant. Nudge it with a thought and pills
    # (see writer_paths.rpy). Do not move it on a whim: only clear receptive or
    # in-charge choices.
    new_counter("sam_dominance",    "Sam's dominance",          start=50, group="Sam",
                levels=[(35, "submissive"), (59, "balanced"), (100, "dominant")])
    # loyalty: low = cheating, high = loyal to Emma. One act moves it once. It is the
    # only score for cheating, flirting and betrayal.
    new_counter("sam_loyalty",      "Sam's loyalty to Emma",    start=85, group="Sam")
    # snooping: +1 when he reads an unopened message on someone else's phone,
    # once each time he picks a phone up (borrow_phone, phone_owner.rpy).
    new_counter("sam_snooping",     "Sam's snooping",           start=0,  group="Sam")
    # feminization: the shared stem for the feminization and sissy content (hypno, sub
    # and feminization porn, makeup, being dressed). It splits into the sissy and trans
    # branches only at the fork (fem_branch in writer_paths.rpy). A small daily cap
    # stops it being run up by repeating the same thing.
    new_counter("sam_feminization", "Sam's feminization",       start=1,  group="Sam")
    # same-sex interest: how open he is to men. A switch and a pressure score, never a
    # route of its own. Not the same as his attraction to Alex (that is alex_attraction).
    new_counter("sam_same_sex_interest", "Sam's interest in men", start=10, group="Sam")
    # trans interest: how much he is drawn to trans women. Goes up a little each time he
    # watches that kind (relief.rpy), and more while he watches it in a row. Not used by a
    # route yet.
    new_counter("sam_trans_interest", "Sam's interest in trans women", start=30, group="Sam")
    # corruption: how far he has drifted (distance only, not direction). Riskier
    # situations, the kind of porn he watches, his willingness to try new things, and
    # getting off on the secrecy. It decides how explicit a scene may get.
    new_counter("sam_corruption",   "Sam's corruption",         start=0,  group="Sam",
                levels=[(25, "straight-laced"), (50, "curious"), (75, "adventurous"), (100, "anything goes")])

    # ----- Sam: moods (not routes) -----
    # how horny he is right now, and his resting level (as Emma's, above).
    new_counter("sam_horny_base",   "Sam's resting horniness",  start=20, group="Sam")
    new_counter("sam_horny",        "Sam's horniness",          start=30, group="Sam", floor="sam_horny_base", daily=2,
                levels=[(39, "calm"), (69, "restless"), (100, "urgent")])
    # how it FEELS to him when Emma is close to someone else (frozen until a route needs it)
    new_counter("sam_jealousy",     "Sam's jealousy",           start=10, group="Sam")
    # how drunk he is. Set at the start of a night out, back to 0 when the night ends. It
    # loosens his gates on a night out and makes his texts sloppy (Day 6, night_day6.rpy).
    new_counter("sam_drunk",        "Sam's drunkenness",        start=0,  group="Sam",
                levels=[(29, "sober"), (59, "tipsy"), (100, "drunk")])

##############################################################################
# SETTINGS
##############################################################################

define counters_debug_enabled = False    # True: the counters table shows to the left of the phone. Set to False before you release the game.
define counter_log_limit      = 500     # the most changes kept in the saved log (older ones drop off); 0 = keep all

# THE COUNTERS TABLE: every counter and its value, then the remembered choices,
# in two neat columns in the black space left of the phone. It updates by
# itself whenever a value changes.
define counters_debug_pos         = (60, 110)          # its top-left corner on the game screen: (across, down)
define counters_debug_size        = 24                # text size
define counters_debug_color       = "#ffffff"         # text colour (white)
define counters_debug_font        = font_inter_medium # a short font name from core_fonts_and_sounds.rpy
define counters_debug_column_gap  = 30                # space between the longest name and the numbers
define counters_debug_value_width = 70                # room for the numbers; they line up on the right
define counters_debug_line_gap    = 4                 # space between lines
define counters_debug_show_changes = True             # True: a counter that has just changed flashes its change, in colour
define counters_debug_flash_seconds = 3               # how long the flash lasts before the row goes back to white
define counters_debug_up_color     = "#5dff7a"        # a counter that has just gone up (green)
define counters_debug_down_color   = "#ff6b6b"        # a counter that has just gone down (red)
define counters_debug_change_width = 60               # room for the change, like "+1"
define counters_debug_show_remembered  = True         # True: the remembered choices are listed in their own column(s) to the right
define counters_debug_remembered_title = "REMEMBERED"
define counters_debug_columns_gap      = 60           # space between the counters column and the remembered column(s)
define counters_debug_remembered_rows  = 26           # the most lines in one remembered column; a longer list carries on in another column to the right

##############################################################################
# ORGASMS
# When someone comes, their horniness drops part of the way down to their resting
# level, and then the resting level creeps up a little. So someone who has had a
# lot of sex never goes back to where they started. The story never types these
# numbers: it only says $ orgasm("sam"). (One scene can still override the drop:
# $ orgasm("sam", percent=60).)
##############################################################################

# Who can come, and which counters are theirs:
#     "id": ("their horniness", "their resting level", "the counter that changes the drop")
# The last one may be None: that person always drops orgasm_drop_default.
define orgasm_people = {
    "sam":  ("sam_horny",  "sam_horny_base",  "sam_corruption"),
    "emma": ("emma_horny", "emma_horny_base", None),
}

# How much of the way down to the resting level an orgasm takes horniness, by the
# person's corruption level (100 = all the way down, 50 = half way). The more corrupt
# someone is, the less one orgasm settles them. Every level needs a number.
define orgasm_drop_percent = {
    "straight-laced": 100,
    "curious":         85,
    "adventurous":     70,
    "anything goes":   55,
}
define orgasm_drop_default = 100   # for a person with no corruption counter (Emma)

define orgasm_rest_rise = 1        # how much the resting level goes up after each orgasm
define orgasm_rest_cap  = 60       # the resting level never goes above this
