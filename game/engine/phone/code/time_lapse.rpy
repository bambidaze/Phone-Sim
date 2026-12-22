##############################################################################
# time_lapse.rpy - MOVING THE CLOCK ON BETWEEN SCENES (engine)
#
# ENGINE FILE: don't edit. An engine update replaces the whole engine folder.
# Settings: writer/settings/ (yours) and engine/phone/settings/ (standard values).
#
# A writer never needs to open this file.
#
# What it does in the game: the phone's clock races forward to a new time,
# like a stopwatch, while the speed-up sound plays. Clicks are ignored until
# it lands. Every chat remembers how much time has passed, so the next time it
# opens it starts with a grey line like "5 minutes later".
#
# What the writer uses from here, in a day file:
#   $ time_lapse(hour=19, minute=50, day=game_day, month=game_month)   to a time today
#   $ time_lapse_by(5)                                                  forward 5 minutes
#   $ time_lapse_next_day(hour=2, minute=0)                             to a time tomorrow
#   $ time_lapse_day(6, hour=7, minute=30)                              to a time on story Day 6
#   $ time_lapse_by(5, duration=0.6)    any of them faster (or slower) than usual
#
# Never type a calendar date in a day file. Start every day after Day 1 with
# time_lapse_day (its day number and start time): it works the date out from the
# start date, so the phone always shows the right day, even when a player loads an
# old save whose date had drifted, and the story still works if the start date is
# changed. Use time_lapse_next_day for a scene that runs past midnight.
#
# Where its settings are:
#   how long the race takes, and its ease   core_phone.rpy (CLOCK JUMPS)
#   the speed-up sound                      core_fonts_and_sounds.rpy
#   the start date                          writer_game_setup.rpy
#   how fast the battery goes down          writer/settings/phone.rpy (battery_per_hour)
##############################################################################

# Minutes the clock has jumped since each chat was last opened, kept per
# phone: {"sam|tammy": minutes}. A shared chat has one count for both phones
# ("shared|emma+sam"), so its "later" line is only added once. Saved with the game.
default lapse_by_chat = {}

# THE BATTERY goes down while the clock races, on every phone.
# battery_exact: each phone's level with its decimals, so short jumps add up.
# battery_charging: the phones that are plugged in. Both are saved with the game.
default battery_exact = {}
default battery_charging = {}

init python:
    import datetime

    # The name a chat's "later" count is kept under (see lapse_by_chat).
    def chat_lapse_key(owner, chat_name):
        key = shared_chat_key(owner, chat_name)
        if key:
            return "shared|" + key
        return str(owner) + "|" + str(chat_name)

    # Every chat on every phone, once each, as its lapse_by_chat name.
    def chat_lapse_keys():
        lists = [(store.phone_owner_now, store.chat_history)]
        for owner, data in store.phone_stash.items():
            if owner != store.phone_owner_now:
                lists.append((owner, data.get("chat_history", {})))
        keys = set()
        for owner, chats in lists:
            for cid in chats:
                keys.add(chat_lapse_key(owner, cid))
        return keys

    # ----- the battery -----

    # A level after this many minutes: (the new level, still charging or not).
    # On charge it fills up first, then goes down again from 100.
    def battery_after(level, minutes, charging):
        if charging:
            rate = battery_charge_per_minute
            needed = (100.0 - level) / rate if rate > 0 else 0
            if minutes < needed:
                return level + minutes * rate, True
            level = 100.0
            minutes -= needed
        # It never drops below battery_lowest (or below where the story set it).
        return max(min(level, battery_lowest), level - minutes * battery_per_hour / 60.0), False

    # A phone's level with its decimals. If the story has set a new level since
    # the last jump, that one counts.
    def battery_exact_of(owner, shown):
        exact = store.battery_exact.get(owner)
        if exact is None or int(round(exact)) != shown:
            return float(shown)
        return exact

    # The story has set the level itself (set_battery): start again from there.
    def battery_forget(owner):
        store.battery_exact.pop(owner, None)
        store.battery_charging.pop(owner, None)

    # The new level of one phone after a jump. Gives back the number to show.
    def battery_land(owner, shown, minutes, overnight):
        level, charging = battery_after(battery_exact_of(owner, shown), minutes, store.battery_charging.get(owner, False))
        if overnight:
            level, charging = 100.0, False
        store.battery_exact[owner] = level
        store.battery_charging[owner] = charging
        return int(round(level))

    # Every phone after a jump: the one in hand and the ones put away.
    def battery_land_all(minutes, overnight):
        store.phone_battery = battery_land(store.phone_owner_now, store.phone_battery, minutes, overnight)
        for owner in list(store.phone_stash):
            if owner == store.phone_owner_now:
                continue
            shown = battery_land(owner, phone_private_of(owner)["phone_battery"], minutes, overnight)
            store.phone_stash[owner]["phone_battery"] = shown
            # Its owner plugs it in, out of sight.
            if shown <= battery_lowest:
                store.battery_charging[owner] = True

    # Down to the lowest level: the thought shows once, and the phone goes on
    # charge. Only for a person holding their own phone.
    def battery_low_check():
        owner = store.phone_owner_now
        if store.phone_battery > battery_lowest or store.battery_charging.get(owner) or store.phone_pov != owner:
            return
        store.battery_charging[owner] = True
        if battery_low_thought:
            phone_think(battery_low_thought)

    def time_lapse(hour, minute, day, month, year=None, duration=None, overnight=False):
        # duration = total seconds the count takes. Leave it out to use
        # time_lapse_seconds. Clicks are ignored while it runs.
        # overnight = the phones were charged on the way (time_lapse_day sets it).
        insta_before_story()                # anything left to do on InstaGab comes first
        if duration is None:
            duration = store.time_lapse_seconds
        if year is None:
            year = store.game_year

        start = datetime.datetime(store.game_year, store.game_month, store.game_day, store.game_hour, store.game_minute)
        end = datetime.datetime(year, month, day, hour, minute)
        total_minutes = int((end - start).total_seconds() // 60)

        # Target is now or in the past: just set it, no animation and no sound.
        if total_minutes <= 0:
            set_phone_time(hour, minute, day, month, year)
            return

        # Remember the jump for every chat that already has messages, for the
        # "N minutes later" line the next time each one is opened.
        for key in chat_lapse_keys():
            store.lapse_by_chat[key] = store.lapse_by_chat.get(key, 0) + total_minutes

        # The battery in hand, for the count below.
        battery_moves = battery_per_hour > 0
        battery_from = battery_exact_of(store.phone_owner_now, store.phone_battery)
        battery_plugged = store.battery_charging.get(store.phone_owner_now, False)

        frame_time = 0.04
        frames = max(1, int(duration / frame_time))

        # The sound loops during the count. The "finally" makes sure it is
        # stopped even if something goes wrong part way through.
        renpy.music.play(sound_speedup, channel="sound", loop=True)
        store.slider_busy = True
        if store.time_lapse_dim:
            renpy.show_screen("time_lapse_dim")
        try:
            for i in range(1, frames + 1):
                t = i / float(frames)
                # Slow start, fast middle, slow end, or a steady count.
                eased = t * t * (3 - 2 * t) if store.time_lapse_ease else t
                elapsed = int(round(total_minutes * eased))
                now = start + datetime.timedelta(minutes=elapsed)
                set_phone_time(now.hour, now.minute, now.day, now.month, now.year)
                if battery_moves and overnight:
                    store.phone_battery = int(round(battery_from + (100 - battery_from) * eased))
                elif battery_moves:
                    store.phone_battery = int(round(battery_after(battery_from, elapsed, battery_plugged)[0]))
                renpy.pause(frame_time, hard=True)

            # Make sure it lands exactly on the target.
            set_phone_time(hour, minute, day, month, year)
            if battery_moves:
                store.phone_battery = int(round(battery_from))
                battery_land_all(total_minutes, overnight)
        finally:
            renpy.hide_screen("time_lapse_dim")
            renpy.music.stop(channel="sound")
            store.slider_busy = False

        if battery_moves:
            battery_low_check()

    # Jumps the clock forward by a number of minutes from wherever it is now.
    def time_lapse_by(minutes, duration=None):
        now = datetime.datetime(store.game_year, store.game_month, store.game_day,
                                store.game_hour, store.game_minute)
        target = now + datetime.timedelta(minutes=minutes)
        time_lapse(target.hour, target.minute, target.day, target.month, target.year, duration)

    # Jumps the clock to a time on the day after the one it is on now. It works
    # out the date itself, so it is right for any start date and across the end
    # of a month or a year.
    def time_lapse_next_day(hour, minute, duration=None):
        tomorrow = datetime.date(store.game_year, store.game_month, store.game_day) + datetime.timedelta(days=1)
        time_lapse(hour, minute, tomorrow.day, tomorrow.month, tomorrow.year, duration)

    # Jumps the clock to a time on a story day. Day 1 is the start date (start_day,
    # start_month and start_year in writer_game_setup.rpy), Day 2 the day after, and so on.
    # The first line of every day file after Day 1:
    #     $ time_lapse_day(6, 7, 30)        Day 6, 07:30
    # It works from the start date, not from the phone's date, so a save whose date
    # had drifted is put right. (If that save had run ahead, the clock is just set.)
    def time_lapse_day(day_number, hour, minute, duration=None):
        d = datetime.date(store.start_year, store.start_month, store.start_day) + datetime.timedelta(days=day_number - 1)
        # If the jump goes past 5 in the morning, a night has gone by and the
        # phones were charged.
        five = datetime.timedelta(hours=5)
        now = datetime.datetime(store.game_year, store.game_month, store.game_day, store.game_hour, store.game_minute)
        then = datetime.datetime(d.year, d.month, d.day, hour, minute)
        overnight = (now - five).date() < (then - five).date()
        time_lapse(hour, minute, d.day, d.month, d.year, duration, overnight)
