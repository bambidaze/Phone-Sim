##############################################################################
# writer_time_periods.rpy - THE DAY CARD: PERIODS, WORDS AND LOOK
#
# The day card is a black card over the phone's screen that shows the day and the
# time of day:
#
#                 DAY 1
#                Morning
#
# Above the words there can be a small picture, for example a sun or a moon.
#
# In a day file you call it with one line:
#   $ day_card()              works out the day and the period for you
#   $ day_card("mo")          a card by its short code (the codes are in the lists below)
#   $ day_card("Morning")     the same card by its full name. Capital letters do not matter
#   $ day_card("bf")          an activity card: DAY 1 and Breakfast, with its picture
#   $ day_card(words="Two weeks later")   your own words, no picture, nothing checked
#   $ day_card(fade=False)    the card appears at once instead of fading in. Use it for
#                             the first card of the day, so it arrives with the phone
#
# A code or name that is not in the lists stops the game with a message that lists
# the right ones, so a typo is caught the first time you test.
#
# This file holds everything you can change about it.
##############################################################################


##############################################################################
# THE PERIODS
# One line each: ("Name", "from", "to", "code", "picture"). Times are written like "07:30".
# The code is a short name you can type instead of the full name, for example "mo".
# The picture is a file name in the picture folder (see PICTURES below). The code
# and the picture are optional: leave them out and that period has none.
#   1. A period starts AT its first time and ends just BEFORE its second time. So
#      07:30 is "Morning", not "Early Morning".
#   2. If the second time is earlier than the first, the period runs past midnight.
#   3. Periods may overlap. When two cover the same time, the one HIGHER in this
#      list wins. So 00:30 is "Late Night" here, not "Night".
#   4. Every time of day should be covered by at least one period. If one is not,
#      the game stops and tells you which time is missing.
##############################################################################

define day_card_periods = [
    ("Late Night",    "00:00", "04:30", "ln", "late_night.png"),
    ("Early Morning", "04:00", "07:30", "em", "early_morning.png"),
    ("Morning",       "07:00", "12:00", "mo", "morning.png"),
    ("Afternoon",     "12:00", "18:00", "af", "afternoon.png"),
    ("Evening",       "18:00", "22:00", "ev", "evening.png"),
    ("Night",         "21:30", "01:00", "ni", "night.png"),
]


##############################################################################
# THE ACTIVITIES
# Cards you call by name when something happens in the story, for example
#   $ day_card("bf")
# One line each: ("Name", "code", "picture"). They have no times. To add one, copy a
# line, change the name and the code, and put its picture file in the picture folder.
# Every code must be different from all the others (periods too), or the game tells you.
# Capital letters do not matter: "bf" and "BF" are the same.
##############################################################################

define day_card_events = [
    ("Breakfast", "bf", "breakfast.png"),
    ("Lunch",     "lu", "lunch.png"),
    ("Dinner",    "dn", "dinner.png"),
    ("Clubbing",  "cl", "clubbing.png"),
]


##############################################################################
# PICTURES
# The picture files live in one folder. They have see-through backgrounds, so the
# card colour shows through. To use your own art, put a file with the same name in
# that folder (or change the file name in the lists above).
##############################################################################

define day_card_picture_folder = "writer/media/day_cards/"   # the folder, inside the game folder
define day_card_picture_size   = (300, 243)                  # the picture box: (width, height)
define day_card_picture_gap    = 24                          # the space between the picture and the day


##############################################################################
# THE WORDS
##############################################################################

define day_card_day_text = "DAY %d"     # %d is the day number. Try "Day %d" or "CHAPTER %d"


##############################################################################
# TIMING AND LOOK
##############################################################################

define day_card_seconds = 5             # how long the card stays by itself (a click clears it sooner, 0 = it waits for a click)
define day_card_color   = "#000000"     # the colour of the card (black). "#000000ff" is solid; the last two letters are how solid
define day_card_gap     = 14            # the space between the day and the period

define day_card_day_size      = 64
define day_card_day_color     = "#ffffff"
define day_card_day_font      = font_title

define day_card_period_size   = 34
define day_card_period_color  = "#c8c8d0"
define day_card_period_font   = font_system
