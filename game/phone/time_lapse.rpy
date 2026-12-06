##############################################################################
# time_lapse.rpy - MOVING THE CLOCK ON BETWEEN SCENES (engine)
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
#   $ time_lapse_by(5, duration=0.6)    any of them faster (or slower) than usual
#
# Never type a calendar date in a day file: use time_lapse_next_day for
# "tomorrow", so the story still works if the start date is changed.
#
# Where its settings are:
#   how long the race takes, and its ease   core_phone.rpy (CLOCK JUMPS)
#   the speed-up sound                      core_fonts_and_sounds.rpy
#   the start date                          writer_game_setup.rpy
##############################################################################

# Minutes the clock has jumped since each chat was last opened, kept per
# phone: {"sam|tammy": minutes}. A shared chat has one count for both phones
# ("shared|emma+sam"), so its "later" line is only added once. Saved with the game.
default lapse_by_chat = {}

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

    def time_lapse(hour, minute, day, month, year=None, duration=None):
        # duration = total seconds the count takes. Leave it out to use
        # time_lapse_seconds. Clicks are ignored while it runs.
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
                renpy.pause(frame_time, hard=True)

            # Make sure it lands exactly on the target.
            set_phone_time(hour, minute, day, month, year)
        finally:
            renpy.hide_screen("time_lapse_dim")
            renpy.music.stop(channel="sound")
            store.slider_busy = False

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