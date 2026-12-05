##############################################################################
# writer_paths.rpy - THE PATHS: routes, consent and the tone helper
#
# This file is for writers. It holds the numbers that decide when a route opens
# or locks, the consent flags for sensitive content, and a few small helpers a
# scene can call. A writer never reads the raw scores: ask a helper instead.
#
# THE IDEA IN FOUR LINES
#   1. The story is one spine. Choices only NUDGE the scores (see below).
#   2. A route (a "cluster") only locks when the player commits, and the scene
#      says what it closes. Until then nothing is exclusive.
#   3. Sensitive content families need the player's consent first, at the
#      moment of the decision.
#   4. Every branch rejoins the spine.
#
# THE ROUTE SCORES (writer_counters.rpy)
#   sam_dominance            low = submissive, high = dominant
#   sam_loyalty              low = cheating, high = loyal to Emma
#   sam_feminization         the shared stem for the feminization and sissy content
#   sam_same_sex_interest    how open he is to men (a switch, never a route)
#   sam_corruption           how far along he is (distance only, not direction)
#   wife_loyalty, wife_sharing   Emma's own track
#
# THE FIVE LOCKS AND THE CORRIDOR
#   "faithful"        marriage-focused, resisting and recovering
#   "swingers"        Mutual Swingers: both know, both open
#   "alpha_cheater"   Alpha Cheater: dominant and secret
#   "classic_cuck"    Classic Cuck: submissive, Emma strays
#   "sissy"           Sissy: feminized, and later the fork (sissy or trans)
#   "cuck_male_use"   a CORRIDOR, not a lock: between Classic Cuck and Sissy,
#                     reversible until the Sissy fork
#
# WHAT A WRITER USES IN A SCENE
#   by_tone(default="...", dominant="...", submissive="...")
#                              a line that changes with Sam's dominance. Leave out
#                              any version you don't need.
#   current_route()            "none", or the locked route's name
#   route_open("sissy")        True when the numbers allow the route (not consent)
#   route_offered("sissy")     True when the numbers allow it AND the consent is "yes"
#   content_allowed("sissy")   True when the player said yes to that family
#   consent_set("sissy", "yes")      "yes", "no" or "later" (see CONSENT below)
#   consent_needed("sissy")          True when the player has not answered, or said "later"
#   fem_seed("lipstick kiss")        one small feminization seed (capped, see below)
#   recovery_step("pulled back")     one clear pull-back scene (the way back to Faithful)
#   lock_route("alpha_cheater", "first deliberate act")
#                              commits the route if the numbers allow it
#   path_day_check()           call it near the end of a day file, before counters_close_day()
#
# CONSENT FAMILIES (the player answers at the decision point, with notice())
#   "same_sex"      same-sex content
#   "wife_others"   Emma with other people (both the cuck and the sharing routes)
#   "sissy"         the shared feminization and sissy content
#   "transition"    the trans fork only. Its own prompt. "sissy" does not open it.
# The prompt pills are always: "Go there" / "Not for me" / "Ask me later".
# "Not for me" closes that family and the story ALWAYS gives a satisfying
# alternative, so a no is never a dead end. The player can reopen it later.
#
# A "Not my thing" on a small flavour beat (lipstick and so on) only stops that
# beat's callbacks. It does NOT close the whole family. Only the consent prompt
# or a lock does that.
#
# HOW THE FLAGS ARE KEPT
# The flags (the locked route, the fork, orientation, the marriage state and the
# consent answers) are kept as remembered choices, so they are saved with the game
# and listed in the counters table under REMEMBERED while you test. Their keys:
#   path_lock       "none", or a route name above
#   fem_branch      "none", "sissy" or "trans" (set only at the real fork)
#   orientation     "straight", "bi" or "men_only" (only after consent and a clear
#                   pattern, in a scene where Sam says it himself)
#   marriage_status "secret", "disclosed", "open", "joint" or "ended"
#                   (only when the fiction really changes)
#   consent_same_sex, consent_wife_others, consent_sissy, consent_transition
#                   "unasked", "yes", "no" or "later"
##############################################################################


# ----- THE ROUTE NUMBERS -----
# Starting values. Tune them after Days 3 to 7 are planned. A route is OPEN when
# all of its numbers are met. It LOCKS only through lock_route(), in a scene where
# the player commits, and the lock needs the extra numbers in the second list.
define path_faithful_loyalty_min = 70

define path_swingers_dominance_min = 60
define path_swingers_loyalty_min = 70
define path_swingers_wife_loyalty_min = 70
define path_swingers_wife_sharing_min = 55

define path_alpha_dominance_min = 55
define path_alpha_loyalty_max = 45
define path_alpha_lock_dominance_min = 50      # to LOCK: dominance still this high

define path_cuck_dominance_max = 40
define path_cuck_loyalty_min = 60
define path_cuck_wife_loyalty_max = 40
define path_cuck_lock_feminization_max = 29    # to LOCK: feminization under 30

define path_corridor_feminization_max = 49     # the corridor: feminization under 50

define path_sissy_dominance_max = 35           # open when dominance is this low or lower
define path_sissy_feminization_min = 40        # ... and feminization this high or higher
define path_sissy_lock_feminization_min = 55   # to LOCK: feminization this high

# Feminization seeds from small flavour beats. A hard cap, and a daily cap, so a
# few lipstick moments can never open the Sissy route by themselves. Seeds only
# count toward the Sissy numbers while dominance is also low (see fem_seed below).
define path_fem_seed_cap = 10
define path_fem_daily_cap = 2

# Recovery: each clear pull-back scene raises loyalty by this much.
define path_recovery_loyalty = 8


init python:

    PATH_ROUTES = ["faithful", "swingers", "alpha_cheater", "classic_cuck", "sissy"]

    # What each lock closes (the hard rules). One route is active at a time.
    PATH_CLOSES = {
        "faithful":      ["alpha_cheater", "classic_cuck", "sissy"],
        "swingers":      ["alpha_cheater", "classic_cuck"],
        "alpha_cheater": ["classic_cuck", "sissy"],
        "classic_cuck":  ["swingers", "alpha_cheater"],
        "sissy":         ["alpha_cheater"],
    }

    # The consent family each route needs before it is offered.
    PATH_NEEDS = {
        "swingers":      ["wife_others"],
        "classic_cuck":  ["wife_others"],
        "cuck_male_use": ["wife_others", "same_sex"],
        "sissy":         ["sissy"],
    }

    PATH_FAMILIES = ["same_sex", "wife_others", "sissy", "transition"]

    # ----- the flags (kept as remembered choices) -----

    def path_flag(key, default):
        return remembered_choice(key, default)

    def set_path_flag(key, value):
        remember_choice(key, value)

    # ----- the tone helper -----

    # A line that changes with Sam's dominance. Leave out any version you don't need.
    #     them(by_tone(default="You ok?", dominant="Say it again.", submissive="Whatever you say."))
    def by_tone(default, dominant=None, submissive=None):
        level = counter_level("sam_dominance")
        if level == "dominant" and dominant is not None:
            return dominant
        if level == "submissive" and submissive is not None:
            return submissive
        return default

    # ----- consent -----

    def consent_state(family):
        if family not in PATH_FAMILIES:
            raise Exception("consent: there is no content family called '" + str(family) + "'. The families are: " + ", ".join(PATH_FAMILIES) + ". Add a new one to PATH_FAMILIES in writer_paths.rpy.")
        return path_flag("consent_" + family, "unasked")

    def content_allowed(family):
        return consent_state(family) == "yes"

    def consent_needed(family):
        return consent_state(family) in ("unasked", "later")

    def consent_set(family, value):
        if value not in ("yes", "no", "later"):
            raise Exception("consent_set(): the answer must be \"yes\", \"no\" or \"later\", not " + repr(value) + ".")
        consent_state(family)
        set_path_flag("consent_" + family, value)

    # ----- the routes -----

    def current_route():
        return path_flag("path_lock", "none")

    def route_closed(name):
        lock = current_route()
        return lock != "none" and lock != name and name in PATH_CLOSES.get(lock, [])

    # The corridor's cuck numbers, shared by the cuck route and the corridor.
    def path_cuck_numbers():
        return (get_counter("sam_dominance") <= path_cuck_dominance_max
                and get_counter("sam_loyalty") >= path_cuck_loyalty_min
                and get_counter("wife_loyalty") <= path_cuck_wife_loyalty_max)

    # True when the NUMBERS allow the route. Consent is separate: see route_offered.
    def route_open(name):
        lock = current_route()
        if name == "cuck_male_use":
            # the corridor sits inside Classic Cuck and leads toward Sissy
            if lock not in ("none", "classic_cuck"):
                return False
        elif lock != "none" and lock != name:
            return False
        dom = get_counter("sam_dominance")
        loy = get_counter("sam_loyalty")
        fem = get_counter("sam_feminization")
        if name == "faithful":
            return loy >= path_faithful_loyalty_min
        if name == "swingers":
            return (dom >= path_swingers_dominance_min and loy >= path_swingers_loyalty_min
                    and get_counter("wife_loyalty") >= path_swingers_wife_loyalty_min
                    and get_counter("wife_sharing") >= path_swingers_wife_sharing_min)
        if name == "alpha_cheater":
            return dom >= path_alpha_dominance_min and loy <= path_alpha_loyalty_max
        if name == "classic_cuck":
            return path_cuck_numbers()
        if name == "cuck_male_use":
            return (path_cuck_numbers() and path_flag("male_exposure", False)
                    and fem <= path_corridor_feminization_max)
        if name == "sissy":
            return dom <= path_sissy_dominance_max and fem >= path_sissy_feminization_min
        raise Exception("route_open(): there is no route called '" + str(name) + "'. The routes are: " + ", ".join(PATH_ROUTES + ["cuck_male_use"]))

    # True when the numbers allow it AND the player said yes to every family it needs.
    def route_offered(name):
        if not route_open(name):
            return False
        for family in PATH_NEEDS.get(name, []):
            if not content_allowed(family):
                return False
        return True

    # The extra numbers a route needs to LOCK, on top of being open.
    def route_can_lock(name):
        if not route_open(name):
            return False
        if name == "alpha_cheater":
            return get_counter("sam_dominance") >= path_alpha_lock_dominance_min
        if name == "classic_cuck":
            return get_counter("sam_feminization") <= path_cuck_lock_feminization_max
        if name == "sissy":
            return get_counter("sam_feminization") >= path_sissy_lock_feminization_min
        return True

    # Commits a route. Call it ONLY in a scene where the player commits, and have
    # that scene say what it closes (PATH_CLOSES above). Returns True if it locked.
    def lock_route(name, why=""):
        if name not in PATH_ROUTES:
            raise Exception("lock_route(): there is no lock called '" + str(name) + "'. The locks are: " + ", ".join(PATH_ROUTES) + " (the corridor 'cuck_male_use' never locks).")
        if current_route() != "none":
            return False
        if not route_can_lock(name):
            return False
        for family in PATH_NEEDS.get(name, []):
            if not content_allowed(family):
                return False
        set_path_flag("path_lock", name)
        renpy.write_log("PATH day %s locked %s (%s)", counter_day(), name, why)
        return True

    # ----- flavour seeds and recovery -----

    # One small feminization seed from a flavour beat the player said yes to ("I liked
    # that. I'd do it again."). Capped overall and per day. It only counts while
    # dominance is also low, so an Alpha with a few lipstick moments stays an Alpha.
    def fem_seed(why=""):
        seeds = path_flag("fem_seeds", 0)
        if seeds >= path_fem_seed_cap:
            return False
        if counter_change_on_day("sam_feminization", counter_day()) >= path_fem_daily_cap:
            return False
        if get_counter("sam_dominance") > path_sissy_dominance_max:
            return False
        set_path_flag("fem_seeds", seeds + 1)
        change_counter("sam_feminization", 1, why or "feminization seed")
        return True

    # One clear pull-back scene (the way back toward Faithful after drift). It raises
    # loyalty and counts the scene. Not available once a route is locked.
    def recovery_step(why=""):
        if current_route() != "none":
            return False
        set_path_flag("recovery_steps", path_flag("recovery_steps", 0) + 1)
        change_counter("sam_loyalty", path_recovery_loyalty, why or "recovery step")
        return True

    # ----- the day check -----

    # A summary line in log.txt at the end of a day: where the routes stand. It never
    # locks anything: locks happen only in the scenes where the player commits.
    def path_day_check():
        open_now = [r for r in PATH_ROUTES if route_open(r)]
        renpy.write_log("PATH end of day %s: lock=%s open=%s fork=%s orientation=%s marriage=%s",
                        counter_day(), current_route(), open_now,
                        path_flag("fem_branch", "none"), path_flag("orientation", "straight"),
                        path_flag("marriage_status", "secret"))
