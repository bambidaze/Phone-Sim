##############################################################################
# alarm.rpy - SAM'S ALARM CLOCK
#
# ENGINE FILE: don't edit. An engine update replaces the whole engine folder.
# Settings: writer/settings/ (yours) and engine/phone/settings/ (standard values).
#
# One line in the story rings the phone's alarm:
#   $ alarm()                                   rings for a few seconds, no thought
#   $ alarm("Shut up, alarm, I'm up, I'm up!")  rings while the thought shows, and
#                                               stops when the player clicks past it
#   $ alarm("Beep. Beep. Beep.", "Off. Damn.")  several thoughts: it rings until the last
#   $ alarm("The alarm again.", snooze=True)    a short ring first, then the thought
#
# The sound and the ring times are in writer/settings/phone.rpy (standard values: engine/phone/settings/core_fonts_and_sounds.rpy)
# (sound_alarm, alarm_ring_seconds, alarm_snooze_seconds, alarm_fadeout).
##############################################################################

init python:
    # A channel of its own, so the alarm can loop and be stopped on its own.
    renpy.music.register_channel("alarm", mixer="sfx", loop=True)

    def alarm(*thoughts, **kw):
        snooze = kw.pop("snooze", False)
        if kw:
            raise Exception("alarm(): it only knows snooze=True, not " + ", ".join(kw) + ". Thoughts go in quotes, like alarm(\"I'm up!\").")
        if not renpy.loadable(sound_alarm):
            raise Exception("alarm(): the sound '" + str(sound_alarm) + "' isn't there. Set sound_alarm in writer/settings/phone.rpy.")
        renpy.music.play(sound_alarm, channel="alarm", loop=True)
        try:
            if snooze or not thoughts:
                renpy.pause(alarm_snooze_seconds if snooze else alarm_ring_seconds, hard=True)
                if snooze:
                    renpy.music.stop(channel="alarm", fadeout=alarm_fadeout)
            for t in thoughts:
                phone_think(t)
        finally:
            renpy.music.stop(channel="alarm", fadeout=alarm_fadeout)
