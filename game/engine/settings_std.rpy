##############################################################################
# settings_std.rpy - HOW THE STANDARD SETTINGS WORK (engine)
#
# ENGINE FILE: don't edit. An engine update replaces the whole engine folder.
#
# The order the game reads its settings in:
#   1. init -20   writer/settings/phone.rpy, tablet.rpy and advanced.rpy:
#                 the writer's own values (plain  define name = value  lines)
#   2. init -10   engine/phone/settings/ and engine/tablet/settings/:
#                 every setting's STANDARD value, written  std("name", value)
#   std() only sets a value the writer has NOT set. So the writer's value always
#   wins, and a setting the writer leaves out (or deletes) gets the standard one.
#   A new setting added by an engine update just works: it has its standard value.
#
# log.txt lists every setting the writer changed ("SETTING yours: ...").
##############################################################################

init -15 python:

    def std(name, value):
        # Mark the setting as fixed, exactly as a "define" line does, so the
        # screens draw it the same way they always have.
        renpy.pure(name)
        if hasattr(store, name):
            renpy.write_log("SETTING yours: %s", name)
            return
        setattr(store, name, value)
