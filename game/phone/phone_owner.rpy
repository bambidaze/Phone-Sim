##############################################################################
# phone_owner.rpy - MORE THAN ONE PHONE
#
# The story can use several phones (the player's, his wife's...). Each phone keeps
# its own chats, its own waiting messages, its own name choices and its own home
# wallpaper. Which phones exist, and how they look, is in core_phone.rpy (PHONES).
#
# In the story:
#     $ phone_owner("wife")     # from now on the phone on screen is hers
#     $ phone_owner("mc")       # and back to the player's
##############################################################################

default phone_owner_now = phone_first
default phone_stash = {}
default phone_frame_file = phones[phone_first]["frame"]

init python:
    def phone_owner(who):
        if who not in phones:
            raise Exception("phone_owner: '" + str(who) + "' is not in phones (core_phone.rpy).")
        if who == store.phone_owner_now:
            return
        stash = dict(store.phone_stash)
        stash[store.phone_owner_now] = {
            "chat_history": store.chat_history,
            "waiting_chats": store.waiting_chats,
            "contact_choice": store.contact_choice,
            "phone_messages": store.phone_messages,
            "home": store.phone_home_wallpaper,
        }
        nxt = stash.get(who) or {
            "chat_history": {},
            "waiting_chats": {},
            "contact_choice": {},
            "phone_messages": [],
            "home": phones[who].get("home"),
        }
        store.chat_history = nxt["chat_history"]
        store.waiting_chats = nxt["waiting_chats"]
        store.contact_choice = nxt["contact_choice"]
        store.phone_messages = nxt["phone_messages"]
        store.phone_home_wallpaper = nxt["home"]
        store.phone_stash = stash
        store.phone_owner_now = who
        store.phone_frame_file = phones[who]["frame"]
        phone_theme_sync()    # colours change at once, before any screen is drawn

# THEMES. A phone can give any setting from core_phone.rpy or core_chats.rpy
# another value, with a "theme" in phones (core_phone.rpy). The settings a theme
# does not list keep the first phone's values. The right set is put in place
# before every screen, so it also holds after a load or a roll back.
init 10 python:
    def _phone_theme_setup():
        keys = set()
        for ph in phones.values():
            keys.update(ph.get("theme", {}).keys())
        base = {}
        for k in keys:
            if not hasattr(store, k):
                raise Exception("phones: the theme setting '" + k + "' does not exist (check the spelling in core_phone.rpy).")
            base[k] = getattr(store, k)
        return keys, base

    phone_theme_keys, phone_theme_base = _phone_theme_setup()
    phone_theme_now = [phone_first]

    def phone_theme_sync():
        who = store.phone_owner_now
        if phone_theme_now[0] == who:
            return
        theme = phones[who].get("theme", {})
        for k in phone_theme_keys:
            setattr(store, k, theme.get(k, phone_theme_base[k]))
        phone_theme_now[0] = who

    config.interact_callbacks.append(phone_theme_sync)
