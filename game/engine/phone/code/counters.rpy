##############################################################################
# counters.rpy - THE COUNTERS (engine)
#
# ENGINE FILE: don't edit. An engine update replaces the whole engine folder.
# Settings: writer/settings/ (yours) and engine/phone/settings/ (standard values).
#
# A writer never needs to open this file. The list of counters, their start
# values and the counters table's settings are in writer_counters.rpy.
#
# A counter is a number from 0 to 100 (or whatever range you give it) that
# the story moves up and down: how much Emma loves Sam, how corrupt Sam has
# become, and so on. The game remembers every change, with the day it
# happened, so you can always see what moved what.
#
# WHAT A WRITER USES IN THE STORY
#   change={"emma_to_sam": 1}            on a reply button (see chat_choices.rpy)
#   change={"emma_horny": "reset"}         drops a counter straight down to its floor
#   $ change_counter("emma_to_sam", 2)   move a counter up (use -2 to go down)
#   $ change_counter("emma_horny", "reset")   the same "reset", in a day file
#   $ set_counter("sam_horny", 10)         put a counter on an exact value
#   $ get_counter("emma_to_sam")         read it, for example in  if ...:
#   $ orgasm("sam")                        he comes (or "emma": she comes). The game works
#   change={"orgasm": "sam"}               out the drop, so the story never types a number.
#                                          Both: change={"orgasm": ["sam", "emma"]}
#                                          (the rules are in writer_counters.rpy, ORGASMS)
#   $ counter_level("sam_corruption")      its named level, like "curious" (see
#                                          levels= in writer_counters.rpy)
#   $ counters_close_day()                 at the end of a day file: records where
#                                          every counter stood at the end of that
#                                          day, then applies the overnight drift
#                                          (daily= in writer_counters.rpy)
#   $ remember_choice("day1_outfit", "first")      keep a choice for good
#   $ remembered_choice("day1_outfit")             read it back (None if never made)
#   $ remembered_choice_is("day1_outfit", "first") True or False
#
# LOOKING BACK (for later days, or for checking your work)
#   counter_on_day("emma_to_sam", 1)         where it stood at the end of day 1
#   counter_change_on_day("emma_to_sam", 1)  how much it moved during day 1
#
# WATCHING THEM WHILE YOU TEST: a table to the left of the phone lists every
# counter and its value, then the remembered choices, and updates the moment
# anything changes. A counter that has just changed flashes green (up) or red
# (down) with how much it moved, then goes back to white after a few seconds
# (counters_debug_flash_seconds in writer_counters.rpy). (Turn the table off in
# writer_counters.rpy before you release the game.)
#
# Every change is also written to log.txt, one line each, starting COUNTER.
##############################################################################

# ----- saved with the game -----

# Where each counter stands: {"emma_to_sam": 61, ...}. A counter you add
# later starts at its start value the first time it is used, so older saves
# keep working.
default counters = {}

# Every change, newest last. Each entry says the day, the time, which counter,
# before and after, and why.
default counter_log = []

# Where every counter stood at the end of each day: {1: {...}, 2: {...}}.
default counter_day_ends = {}

# The choices the player made that the story wants to remember: {name: {...}}.
default remembered = {}


init -2 python:

    # The counters the writer defined (writer_counters.rpy), and their order.
    counter_defs = {}
    counter_order = []

    # The counters that have just changed, for the table's flash:
    # {"emma_to_sam": {"delta": 2, "when": <time>}}. Only the table uses it,
    # and it is not saved.
    import time
    counter_flashes = {}

    # One line in writer_counters.rpy. Plain-English errors for the usual mistakes.
    #   floor=  the id of another counter this one can never drop below
    #   daily=  how much it moves by itself at the end of every day
    #   levels= named levels: [(25, "straight-laced"), (50, "curious"), ...],
    #           each name covering the values up to its number
    def new_counter(ident, label, start=0, low=0, high=100, group="", floor=None, daily=0, levels=None):
        if not ident or not isinstance(ident, str) or not ident.replace("_", "").isalnum():
            raise Exception("new_counter(): every counter needs an id in quotes, using only letters, numbers and _, like new_counter(\"emma_to_sam\", \"Emma's love for Sam\").")
        if ident in counter_defs:
            raise Exception("new_counter(): two counters have the id '" + ident + "'. Each id must be different.")
        if low >= high:
            raise Exception("new_counter('" + ident + "'): low (" + str(low) + ") must be smaller than high (" + str(high) + ").")
        if not (low <= start <= high):
            raise Exception("new_counter('" + ident + "'): start=" + str(start) + " is outside " + str(low) + " to " + str(high) + ".")
        if floor is not None and (not isinstance(floor, str) or floor == ident):
            raise Exception("new_counter('" + ident + "'): floor= must be the id of another counter, in quotes, like floor=\"emma_horny_base\".")
        if isinstance(daily, bool) or not isinstance(daily, (int, float)):
            raise Exception("new_counter('" + ident + "'): daily= needs a number, like daily=2.")
        if levels is not None:
            ok = isinstance(levels, (list, tuple)) and len(levels) > 0
            last = None
            for lv in (levels if ok else []):
                if not (isinstance(lv, (list, tuple)) and len(lv) == 2 and isinstance(lv[0], (int, float)) and isinstance(lv[1], str)):
                    ok = False
                    break
                if last is not None and lv[0] <= last:
                    ok = False
                    break
                last = lv[0]
            if not ok:
                raise Exception("new_counter('" + ident + "'): levels= must be a list like [(25, \"straight-laced\"), (50, \"curious\")], with the numbers going up.")
        counter_defs[ident] = {"label": label, "start": start, "low": low, "high": high, "group": group,
                               "floor": floor, "daily": daily, "levels": levels}
        counter_order.append(ident)


init python:

    # The error for a counter id that was never defined.
    def counter_unknown(ident, where=""):
        known = ", ".join(counter_order) or "(none yet)"
        raise Exception((where + ": " if where else "") + "there is no counter called '" + str(ident) + "'. Add it to writer_counters.rpy with new_counter(...). The counters that exist are: " + known)

    # The lowest a counter can go: its floor counter's value (if it has one),
    # or its own low.
    def counter_floor(ident):
        d = counter_defs[ident]
        if d["floor"]:
            return max(d["low"], min(d["high"], get_counter(d["floor"])))
        return d["low"]

    # The ONE place where a value is kept inside its range.
    def counter_clamp(ident, value):
        d = counter_defs[ident]
        return max(counter_floor(ident), min(d["high"], value))

    def counter_day():
        return getattr(store, "current_day", 1)

    # Reads a counter. The first time, it takes its start value. A counter is
    # never read below its floor (if the floor rose, it rises with it).
    def get_counter(ident):
        if ident not in counter_defs:
            counter_unknown(ident, "get_counter")
        if ident not in store.counters:
            store.counters[ident] = counter_defs[ident]["start"]
        if counter_defs[ident]["floor"]:
            lowest = counter_floor(ident)
            if store.counters[ident] < lowest:
                store.counters[ident] = lowest
        return store.counters[ident]

    # Its named level, like "curious" (levels= in writer_counters.rpy).
    def counter_level(ident):
        if ident not in counter_defs:
            counter_unknown(ident, "counter_level")
        levels = counter_defs[ident]["levels"]
        if not levels:
            raise Exception("counter_level: the counter '" + ident + "' has no levels= in writer_counters.rpy.")
        value = get_counter(ident)
        for top, name in levels:
            if value <= top:
                return name
        return levels[-1][1]

    # Writes the change to the saved log and to log.txt.
    def counter_record(ident, before, after, why):
        entry = {"day": counter_day(), "time": store.phone_time, "id": ident,
                 "before": before, "after": after, "why": why or ""}
        store.counter_log.append(entry)
        limit = counter_log_limit
        if limit and len(store.counter_log) > limit:
            del store.counter_log[:len(store.counter_log) - limit]
        renpy.write_log("COUNTER day %s %s  %s  %s -> %s (%+g)  %s", entry["day"], entry["time"], ident, before, after, after - before, entry["why"])
        counter_flash_add(ident, after - before)

    # Moves a counter by an amount (negative to go down), or "reset" to drop it
    # straight down to its floor.
    #     $ change_counter("emma_to_sam", 1)
    #     $ change_counter("emma_horny", "reset")
    def change_counter(ident, amount, why=""):
        before = get_counter(ident)
        if amount == "reset":
            after = counter_floor(ident)
        else:
            after = counter_clamp(ident, before + amount)
        store.counters[ident] = after
        counter_record(ident, before, after, why)
        return after

    # Puts a counter on an exact value.
    def set_counter(ident, value, why=""):
        before = get_counter(ident)
        after = counter_clamp(ident, value)
        store.counters[ident] = after
        counter_record(ident, before, after, why or "set")
        return after

    # Applies a {"id": amount, ...} (from change= on a reply button).
    def apply_counter_changes(changes, why=""):
        for ident, amount in changes.items():
            if ident == "orgasm":
                for who in orgasm_names(amount):
                    orgasm(who, why)
                continue
            change_counter(ident, amount, why)

    # The check for change={...}, with plain-English errors.
    def counters_check_changes(changes, where):
        for ident, amount in changes.items():
            if ident == "orgasm":
                for who in orgasm_names(amount):
                    orgasm_person(who, where + ", change=")
                continue
            if ident not in counter_defs:
                counter_unknown(ident, where + ", change=")
            if amount == "reset":
                continue
            if isinstance(amount, bool) or not isinstance(amount, (int, float)):
                raise Exception(where + ": change={\"" + str(ident) + "\": ...} needs a number, like 1 or -2, or \"reset\", not " + repr(amount) + ".")

    # At the end of a day file: records where everything stands, then every
    # counter with daily= drifts by that much overnight.
    def counters_close_day():
        store.counter_day_ends[counter_day()] = dict([(i, get_counter(i)) for i in counter_order])
        renpy.write_log("COUNTER end of day %s: %s", counter_day(), store.counter_day_ends[counter_day()])
        for ident in counter_order:
            if counter_defs[ident]["daily"]:
                change_counter(ident, counter_defs[ident]["daily"], "overnight")

    # Where a counter stood at the end of a day (None if that day isn't finished).
    def counter_on_day(ident, day):
        snap = store.counter_day_ends.get(day)
        if snap is None:
            return None
        if ident in snap:
            return snap[ident]
        return counter_defs[ident]["start"]

    # How much a counter moved during a day.
    def counter_change_on_day(ident, day):
        return sum([e["after"] - e["before"] for e in store.counter_log if e["id"] == ident and e["day"] == day])

    # ----- orgasms -----
    # $ orgasm("sam")   or   change={"orgasm": "sam"}   on a reply button.
    # The person's horniness drops part of the way down to their resting level,
    # and then the resting level itself creeps up. How far it drops depends on the
    # person's corruption level (orgasm_drop_percent in writer_counters.rpy), and
    # the rise and its ceiling are orgasm_rest_rise and orgasm_rest_cap there too.
    #     $ orgasm("sam", percent=60)   this one time, drop 60% of the way instead
    #                                   of what the settings say

    # "sam" or ["sam", "emma"] always gives back a list of names.
    def orgasm_names(who):
        if isinstance(who, (list, tuple)):
            return list(who)
        return [who]

    # The (horniness, resting level, corruption) counters for a person, or the error.
    def orgasm_person(who, where="orgasm"):
        if who not in orgasm_people:
            raise Exception(where + ": there is no one called '" + str(who) + "' in orgasm_people (writer_counters.rpy). The people are: " + ", ".join(sorted(orgasm_people.keys())))
        return orgasm_people[who]

    # How much of the gap down to the resting level an orgasm removes, for this person now.
    def orgasm_percent(who):
        horny, base, corr = orgasm_person(who)
        if corr is None:
            return orgasm_drop_default
        level = counter_level(corr)
        if level not in orgasm_drop_percent:
            raise Exception("orgasm: orgasm_drop_percent (writer_counters.rpy) has no number for the level '" + level + "' of " + corr + ". It needs one for each level.")
        return orgasm_drop_percent[level]

    def orgasm(who, why="", percent=None):
        horny, base, corr = orgasm_person(who)
        if percent is None:
            percent = orgasm_percent(who)
        if isinstance(percent, bool) or not isinstance(percent, (int, float)) or not (0 <= percent <= 100):
            raise Exception("orgasm(): percent= must be a number from 0 to 100, not " + repr(percent) + ".")
        why = why or (who + " comes")
        before = get_counter(horny)
        rest = counter_floor(horny)
        target = int(round(before - (before - rest) * percent / 100.0))
        if target != before:
            change_counter(horny, target - before, why)
        room = orgasm_rest_cap - get_counter(base)
        rise = max(0, min(orgasm_rest_rise, room))
        if rise:
            change_counter(base, rise, why + " (resting level)")
        return get_counter(horny)

    # ----- remembered choices -----

    def remember_choice(key, value):
        store.remembered[key] = {"value": value, "day": counter_day()}
        renpy.write_log("COUNTER remembered %s = %s (day %s)", key, value, counter_day())

    def remembered_choice(key, default=None):
        entry = store.remembered.get(key)
        if entry is None:
            return default
        return entry["value"]

    def remembered_choice_is(key, value):
        return remembered_choice(key) == value

    # ----- the counters table (left of the phone) -----

    # Notes a change for the table's flash. A second change while the first is
    # still showing is added to it, and the timer starts again.
    def counter_flash_add(ident, delta):
        if not delta:
            return
        now = time.time()
        old = counter_flashes.get(ident)
        if old and now - old["when"] < counters_debug_flash_seconds:
            delta = delta + old["delta"]
        if delta:
            counter_flashes[ident] = {"delta": delta, "when": now}
        else:
            counter_flashes.pop(ident, None)

    # How much a counter has just changed (0 once its flash is over).
    def counter_flash_delta(ident):
        f = counter_flashes.get(ident)
        if not f:
            return 0
        if time.time() - f["when"] >= counters_debug_flash_seconds:
            counter_flashes.pop(ident, None)
            return 0
        return f["delta"]

    # True while any counter is still flashing (the table keeps redrawing).
    def counters_flash_active():
        for ident in list(counter_flashes.keys()):
            if counter_flash_delta(ident):
                return True
        return False

    # Does nothing; the table's timer calls it so the screen redraws.
    def counters_flash_tick():
        return

    # Every counter, in the order they are listed in writer_counters.rpy, with
    # how much it has just changed (0 when it is not flashing).
    def counter_rows():
        return [{"id": i, "label": counter_defs[i]["label"], "value": get_counter(i),
                 "flash": counter_flash_delta(i)} for i in counter_order]

    # The colour of a row: green while it has just gone up, red while it has
    # just gone down, white otherwise.
    def counter_row_color(flash):
        if counters_debug_show_changes and flash > 0:
            return counters_debug_up_color
        if counters_debug_show_changes and flash < 0:
            return counters_debug_down_color
        return counters_debug_color

    # The change beside a row, like "+1" (empty when it is not flashing).
    def counter_change_text(flash):
        if counters_debug_show_changes and flash:
            return "%+g" % flash
        return ""

    # A number for the table: 21 stays 21, 2.5 stays 2.5.
    def counter_value_text(v):
        return "%g" % v if isinstance(v, (int, float)) else str(v)

    # How wide the name column is: the longest name, plus the gap.
    def counters_table_name_width(names):
        widest = 0
        for n in names:
            size = measure_text(n, counters_debug_font, counters_debug_size)
            w = size[0] if size else int(len(n) * counters_debug_size * 0.6)
            widest = max(widest, w)
        return widest + counters_debug_column_gap

    # The remembered choices, split into columns of at most counters_debug_remembered_rows
    # lines each (the first column also holds the title, so it has one fewer).
    def counters_remembered_columns(picks):
        if not picks:
            return []
        size = max(2, int(counters_debug_remembered_rows))
        cols = [picks[:size - 1]]
        rest = picks[size - 1:]
        while rest:
            cols.append(rest[:size])
            rest = rest[size:]
        return cols

    # The table is hidden while these full-screen screens are up (the names
    # screens at the start), so it never covers them.
    counters_table_hide_on = ["name_welcome", "name_setup", "name_confirm", "contact_name_choice"]

    def counters_table_visible():
        if not counters_debug_enabled:
            return False
        for name in counters_table_hide_on:
            if renpy.get_screen(name):
                return False
        return True

init 1 python:
    config.overlay_screens.append("counters_table")

    # Checks orgasm_people (writer_counters.rpy) names counters that exist.
    for _who, _ids in orgasm_people.items():
        for _cid in _ids:
            if _cid is not None and _cid not in counter_defs:
                raise Exception("orgasm_people (writer_counters.rpy): '" + _who + "' uses the counter '" + _cid + "', but there is no counter with that id.")

    # Checks every floor= points at a counter that exists.
    for _cid in counter_order:
        _fl = counter_defs[_cid]["floor"]
        if _fl and _fl not in counter_defs:
            raise Exception("new_counter('" + _cid + "'): floor=\"" + _fl + "\", but there is no counter with that id in writer_counters.rpy.")

# THE COUNTERS TABLE. The first column is the counters: names on the left,
# numbers lined up on the right, and the change beside them. A counter that has
# just changed flashes green (up) or red (down) with its change, then goes back
# to white. The remembered choices sit in their own column to the right, and run
# on into more columns when there are too many to fit down the screen. Its look
# is in writer_counters.rpy (section SETTINGS).
screen counters_table():
    zorder 500
    if counters_table_visible():
        $ rows = counter_rows()
        $ picks = sorted(remembered.items()) if counters_debug_show_remembered else []
        $ pick_cols = counters_remembered_columns(picks)
        $ name_w = counters_table_name_width([r["label"] for r in rows])
        $ pick_w = counters_table_name_width([k for k, v in picks] + [counters_debug_remembered_title])
        # While something is flashing, redraw a few times a second so the
        # flash ends by itself.
        if counters_flash_active():
            timer 0.2 repeat True action Function(counters_flash_tick)
        hbox:
            pos counters_debug_pos
            spacing counters_debug_columns_gap
            vbox:
                spacing counters_debug_line_gap
                for r in rows:
                    $ row_color = counter_row_color(r["flash"])
                    hbox:
                        text chat_clean(r["label"]) min_width name_w size counters_debug_size color row_color font counters_debug_font
                        text counter_value_text(r["value"]) min_width counters_debug_value_width text_align 1.0 size counters_debug_size color row_color font counters_debug_font
                        text counter_change_text(r["flash"]) min_width counters_debug_change_width text_align 1.0 size counters_debug_size color row_color font counters_debug_font
            for ci, col in enumerate(pick_cols):
                vbox:
                    spacing counters_debug_line_gap
                    if ci == 0:
                        text chat_clean(counters_debug_remembered_title) size counters_debug_size color counters_debug_color font counters_debug_font
                    for k, v in col:
                        hbox:
                            text chat_clean(k) min_width pick_w size counters_debug_size color counters_debug_color font counters_debug_font
                            text chat_clean(counter_value_text(v["value"])) min_width counters_debug_value_width text_align 1.0 size counters_debug_size color counters_debug_color font counters_debug_font
