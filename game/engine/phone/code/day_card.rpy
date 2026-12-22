##############################################################################
# day_card.rpy - THE DAY CARD (engine)
#
# ENGINE FILE: don't edit. An engine update replaces the whole engine folder.
# Settings: writer/settings/ (yours) and engine/phone/settings/ (standard values).
#
# A writer never needs to open this file.
#
# What it does in the game: a black card covers the phone's screen and shows
# a small picture, the day number and the time of day, for example
#
#                  (sun)
#                 DAY 1
#                Morning
#
# It goes away by itself after a few seconds, or sooner when the player clicks,
# or presses the space bar or Enter.
#
# What the writer uses, in a day file:
#   $ day_card()              DAY and the period are worked out for you: the day
#                             number from current_day, the period from the phone's
#                             clock and the table in writer_time_periods.rpy
#   $ day_card("mo")          a card by its short code (see the lists of periods and
#                             activities). The full name works too: "Morning"
#   $ day_card(words="Two weeks later")   your own words, no picture, nothing checked
#   $ day_card(fade=False)    the card appears at once instead of fading in (for the
#                             first card of the day, so it arrives with the phone).
#                             It fades out as usual when it goes. Works with any of
#                             the forms above, for example $ day_card("mo", fade=False)
#
# The card shows the picture that belongs to the name or code. A name or code that
# is in none of the lists stops the game with a message that lists the right ones
# (and says what you probably meant), so a typo cannot slip through. A picture
# file that is missing shows the card without a picture and the game carries on.
#
# Where its settings are:
#   the periods and their times, the activities, the pictures, how long it stays,
#   its words, colours and sizes            writer_time_periods.rpy
##############################################################################

init python:

    import difflib

    # "07:30" becomes 450 (minutes since midnight).
    def day_card_minutes(text, where):
        try:
            hours, minutes = str(text).split(":")
            total = int(hours) * 60 + int(minutes)
        except Exception:
            raise Exception("day_card: the time '" + str(text) + "' in " + where + " is not written like \"07:30\". Check day_card_periods in writer_time_periods.rpy.")
        if total < 0 or total >= 24 * 60:
            raise Exception("day_card: the time '" + str(text) + "' in " + where + " is not a real time of day. Check day_card_periods in writer_time_periods.rpy.")
        return total

    # The name of the first period in day_card_periods that covers the phone's
    # clock. A period starts AT its first time and ends just BEFORE its second
    # time, so 07:30 is not in "Early Morning 04:00 to 07:30" but is in "Morning".
    # A period whose end is earlier than its start runs past midnight.
    def day_card_period_now():
        now = store.game_hour * 60 + store.game_minute
        for entry in day_card_periods:
            if len(entry) not in (3, 4, 5):
                raise Exception("day_card: each line of day_card_periods needs a name, a start time and an end time (and a code and a picture if you want them), like (\"Morning\", \"07:00\", \"12:00\", \"mo\", \"morning.png\"). Check writer_time_periods.rpy.")
            name, start, end = entry[0], entry[1], entry[2]
            s = day_card_minutes(start, "the period '" + str(name) + "'")
            e = day_card_minutes(end, "the period '" + str(name) + "'")
            if s <= e:
                inside = s <= now < e
            else:
                inside = now >= s or now < e
            if inside:
                return name
        raise Exception("day_card: no period in day_card_periods covers %02d:%02d. Add one in writer_time_periods.rpy, or give the card its own words: day_card(\"Night\")." % (store.game_hour, store.game_minute))

    # Every card the writer has listed, as (name, code, picture file), periods first and
    # then activities. Everything comes from writer_time_periods.rpy.
    def day_card_all_cards():
        cards = []
        for entry in day_card_periods:
            code = entry[3] if len(entry) > 3 else ""
            picture = entry[4] if len(entry) > 4 else ""
            cards.append((entry[0], code, picture))
        for entry in day_card_events:
            if len(entry) != 3:
                raise Exception("day_card: each line of day_card_events needs a name, a code and a picture, like (\"Breakfast\", \"bf\", \"breakfast.png\"). Check writer_time_periods.rpy.")
            cards.append((entry[0], entry[1], entry[2]))
        seen = {}
        for name, code, picture in cards:
            if code:
                key = str(code).strip().lower()
                if key in seen:
                    raise Exception("day_card: the code '" + str(code) + "' is used twice, for '" + seen[key] + "' and for '" + str(name) + "'. Every code must be different. Check writer_time_periods.rpy.")
                seen[key] = name
        return cards

    # Finds a card by its name or its code (capital letters do not matter). Gives back
    # the name to show and the picture file (None if there is no picture, or the file
    # is missing). A name or code nobody listed stops the game with a plain message.
    def day_card_find(wanted):
        key = str(wanted).strip().lower()
        cards = day_card_all_cards()
        for name, code, picture in cards:
            if key == str(name).strip().lower() or (code and key == str(code).strip().lower()):
                path = None
                if picture:
                    path = day_card_picture_folder + picture
                    if not renpy.loadable(path):
                        path = None
                return name, path

        names = {}
        for name, code, picture in cards:
            names[str(name).lower()] = name
            if code:
                names[str(code).lower()] = name
        message = "day_card: '" + str(wanted) + "' is not the name or code of any card."
        close = difflib.get_close_matches(key, list(names.keys()), n=1, cutoff=0.5)
        if close:
            message += " Did you mean '" + close[0] + "' (" + names[close[0]] + ")?"
        period_codes = ", ".join(str(c) + " = " + str(n) for n, c, p in cards[:len(day_card_periods)] if c)
        event_codes = ", ".join(str(c) + " = " + str(n) for n, c, p in cards[len(day_card_periods):] if c)
        message += " The activity codes are: " + event_codes + "."
        if period_codes:
            message += " The period codes are: " + period_codes + "."
        message += " For your own words use day_card(words=\"...\"). Lists are in writer_time_periods.rpy."
        raise Exception(message)

    def day_card(period=None, words=None, fade=True):
        insta_before_story()                # anything left to do on InstaGab comes first
        number = getattr(store, "current_day", 1)
        picture = None
        if words is not None and period is not None:
            raise Exception("day_card: give either a card name or code, or words=\"...\", not both.")
        if words is not None:
            shown = words
        else:
            if period is None:
                period = day_card_period_now()
            shown, picture = day_card_find(period)
        was_busy = store.slider_busy
        store.slider_busy = True
        try:
            renpy.call_screen("day_card", day_card_day_text % number, shown, picture, fade)
        finally:
            store.slider_busy = was_busy

# The card itself. The black layer is cut to the shape of the phone's screen (the
# same mask the thought card uses), so the game picture and the phone's frame
# stay as they are. Any click, the space bar or Enter clears it, and so does the timer.
# The card normally fades in and out. With fade=False it appears at once (so it can
# arrive at the same moment as the phone) and still fades out when it goes.
transform day_card_instant:
    on hide:
        linear 0.2 alpha 0.0

screen day_card(day_text, period_text, picture=None, fade=True):
    zorder 45

    if day_card_seconds:
        timer day_card_seconds action Return(True)

    key "K_SPACE" action Return(True)
    key "K_RETURN" action Return(True)
    key "K_KP_ENTER" action Return(True)

    add AlphaMask(Solid(day_card_color, xysize=(471, 945)), phone_screen_mask):
        at (thought_fade if fade else day_card_instant)
        xalign 1.0
        ypos 50

    button:
        xalign 1.0
        ypos 50
        xysize (471, 945)
        background None
        action Return(True)

    fixed:
        at (thought_fade if fade else day_card_instant)
        xalign 1.0
        ypos 50
        xysize (471, 945)
        vbox:
            xalign 0.5
            yalign 0.5
            spacing day_card_picture_gap
            if picture:
                add Transform(picture, fit="contain", xysize=day_card_picture_size) xalign 0.5
            vbox:
                xalign 0.5
                spacing day_card_gap
                text day_text size day_card_day_size color day_card_day_color font day_card_day_font xalign 0.5
                text period_text size day_card_period_size color day_card_period_color font day_card_period_font xalign 0.5
