##############################################################################
# dreams.rpy - SAM'S DREAMS (game code, no engine files)
#
# At the end of a day the day files call:    call dream_check_sam
# The check decides whether he dreams tonight. If he does, it picks a dream from the pool
# below, plays the same clip on the tablet and the dream's words, and wakes him.
#
# WHEN HE DREAMS (the real rule)
#   He needs at least one IMPRINT (relief_imprints in relief.rpy: a forced release after edging).
#   Then he dreams if he made an imprint today, or if he goes to bed horny (his horniness
#   level is "restless" or "urgent"). While dream_force_test is True (writer_relief.rpy) he
#   dreams every night he has any imprint.
#
# WHAT HE DREAMS OF
#   The dream is drawn from his whole list of imprints, not only today's. A kind with more
#   imprints is more likely, and its dream is hotter: the first imprint gives a level 1 dream,
#   the second a level 2, the third and later a level 3. Inside a level the game picks at
#   random, and it will not repeat a dream until it has shown all the others of that level.
#   A kind he has not agreed to (see "consent_key" in the pool) never appears.
#
# TO ADD A DREAM: add a block to the "dreams" list of a kind in dream_pool. To add a kind
# (for example a kind that imprints from another video), add an entry to dream_pool with
# the same id as the relief option.
##############################################################################

default dream_played = []        # ids of the dreams already shown (so they do not repeat)
default dream_last_day = 0       # the last day he dreamed (never twice on one day)

init python:

    dream_pool = {
        # The sissy hypno clip. The dreams use the same video as the relief scene.
        "sissy_hypno": {
            "consent_key": "relief_hypno_consent",
            "levels": [
                # ----- Level 1: the first imprint. A soft, half-ashamed dream. -----
                [
                    {
                        "id": "sissy_a1",
                        "lines": [
                            "He is on a white bed he doesn't remember, in pale blue silk that is not his, and the grey city is pressed against the window.",
                            "The blonde from the video is kneeling in front of him, grinning, and the letters are floating over her head in the air: \"you finally decided.\"",
                            "{i}This isn't real. I know this isn't real. ...Why am I not stopping it?{/i}",
                            "She puts her hand on his chest and pushes, gently, and he lies back. He is the one on the bed. He is the one being looked at.",
                            "Her mouth is close, her breath hot, and somewhere a woman's voice is counting him down, soft and slow, and every number is a heartbeat.",
                        ],
                        "wake": "He wakes with a jolt, hard, sweating, the sheet twisted round his legs. The room is dark. His heart is going like he has run a mile.",
                    },
                    {
                        "id": "sissy_a2",
                        "lines": [
                            "The video is playing on the ceiling. She is on all fours, looking down at him, and the caption scrolls slowly across the plaster.",
                            "{i}Finally. Finally. Finally.{/i}",
                            "He realises he is on his knees, and the floor is warm, and his lips are already parted. Nobody told him to. Nobody has to.",
                            "She smiles as if she can hear him, and the picture ripples like water, and his own mouth is the one she was talking about.",
                        ],
                        "wake": "He wakes hard and breathless, his lips dry, tasting nothing, and it takes a long moment to remember what he is ashamed of.",
                    },
                ],
                # ----- Level 2: the second imprint. Hungrier, less ashamed. -----
                [
                    {
                        "id": "sissy_b1",
                        "lines": [
                            "He doesn't have to be told this time. The bed is white, the city is grey, and he crawls onto it on his own hands and knees, pale blue silk sliding over his thighs.",
                            "She is behind the camera now, and he is the one looking up into the lens with a grin he doesn't recognise as his own.",
                            "{i}I know what this is. I know what I'm here for. I've been wanting this all week.{/i}",
                            "Someone's hand tangles in his hair, guiding, and he opens his mouth like he has done it a hundred times, and the weight on his tongue is exactly how he imagined it, salt and heat and thick.",
                            "He moans around it, shameless, and the caption burns across the dark: \"good girl.\" And he keeps going, and he hears himself beg for more.",
                        ],
                        "wake": "He wakes with his hand already wrapped round himself, hard and leaking, the echo of that moan still in his throat. He did not decide to touch himself. It was just already there.",
                    },
                    {
                        "id": "sissy_b2",
                        "lines": [
                            "The voice from the video is in his ear, warm and close, as if it has moved in. \"Breathe. Let your thoughts go soft. Good girls don't think.\"",
                            "He is lying on the white bed with his legs falling open, the blue silk wet and clinging, and he is so turned on it hurts.",
                            "{i}Girls. She keeps saying girls. And I keep thinking yes.{/i}",
                            "Lace-covered hands slide down his stomach and he arches into them. He wants to be touched like she was touched. He wants to be made to say please.",
                            "\"Say it,\" the voice says, and he says it, and it feels like confessing and like coming home.",
                        ],
                        "wake": "He wakes up gasping, hips grinding into the mattress, the word still on his lips. The sheets are damp. He lies very still and does not let himself think about what he said.",
                    },
                ],
                # ----- Level 3: the third imprint and after. No shame left. -----
                [
                    {
                        "id": "sissy_c1",
                        "lines": [
                            "There is no video. There is no bed. There is only the feeling, and he is on his knees in a room full of warm light, and he is wearing exactly what he wants to wear.",
                            "People are watching. He knows they are watching, and the knowing makes him shake with something that is not shame any more, not even a memory of shame.",
                            "{i}This is who I am. This is what I wanted. I don't know why I fought it so long.{/i}",
                            "He takes what is offered, over and over, greedy, mouth open and eyes shining, and he swallows, and every swallow is a small vow.",
                            "\"Good girl,\" they say, and he comes without being touched, crying out, and the whole dream shudders and goes white.",
                        ],
                        "wake": "He wakes with a cry caught in his throat, wet and shaking, lips swollen from biting them. For the first time there is no guilt. Just a deep, quiet, terrifying contentment.",
                    },
                    {
                        "id": "sissy_c2",
                        "lines": [
                            "The caption is gone. The blonde is gone. It is only him now, on the white bed, in the grey light, looking into a lens that is his own eyes.",
                            "{i}You finally decided. And now you can't undecide.{/i}",
                            "He smiles at himself in the glass, a smile he has seen before, and it is hers. It was always going to be his.",
                            "Hands he can't see lift him, turn him, pose him, and he lets them, and every touch says the same word. Yes. Yes. Yes.",
                            "He begs. He actually begs, in a voice he has never used, high and breathless, and the begging is the best part.",
                        ],
                        "wake": "He wakes in the grey of pre-dawn, hard and aching, and lies there smiling at the ceiling. He could pretend it was only a dream. He doesn't bother.",
                    },
                ],
            ],
        },
    }

    # Which kinds of imprint he has, and how many of each.
    def dream_counts():
        counts = {}
        for imp in store.relief_imprints:
            counts[imp["id"]] = counts.get(imp["id"], 0) + 1
        return counts

    # Does he dream tonight? (see the notes at the top)
    def dream_tonight():
        if not store.relief_imprints:
            return False
        if store.dream_last_day == counter_day():
            return False
        if dream_force_test:
            return True
        if counter_level("sam_horny") in ("restless", "urgent"):
            return True
        return any(imp["day"] == counter_day() for imp in store.relief_imprints)

    # Picks the dream: a kind (more imprints = more likely), the level for how many he has,
    # then one of that level's dreams he has not seen lately. Gives back (kind, dream) or None.
    def dream_pick():
        counts = dream_counts()
        kinds = []
        for kind, number in counts.items():
            entry = dream_pool.get(kind)
            if not entry:
                continue
            key = entry.get("consent_key")
            if key and not remembered_choice_is(key, "yes"):
                continue
            kinds.append((kind, number))
        if not kinds:
            return None
        total = sum(n for k, n in kinds)
        roll = renpy.random.random() * total
        chosen = kinds[-1]
        for item in kinds:
            roll -= item[1]
            if roll <= 0:
                chosen = item
                break
        kind, number = chosen
        levels = dream_pool[kind]["levels"]
        pool = levels[min(number - 1, len(levels) - 1)]
        fresh = [d for d in pool if d["id"] not in store.dream_played]
        if not fresh:
            for d in pool:
                if d["id"] in store.dream_played:
                    store.dream_played.remove(d["id"])
            fresh = list(pool)
        dream = renpy.random.choice(fresh)
        store.dream_played.append(dream["id"])
        return kind, dream


# Call it at the end of a day, before path_day_check.
label dream_check_sam:
    if not dream_tonight():
        return
    $ dream_choice = dream_pick()
    if not dream_choice:
        return
    $ dream_kind, dream_now = dream_choice
    $ dream_last_day = counter_day()
    $ renpy.write_log("DREAM %s (day %s)", dream_now["id"], counter_day())
    $ relief_who = chat_clean(speaker_name(player_id))
    $ relief_dev = "phone"
    window hide
    $ relief_phone_up()
    $ tablet_swap_in()
    $ relief_dev = "tablet"
    $ dream_clip = video_info("relief_" + dream_kind, None, None)
    call tablet_video_play(dream_clip[0], dream_clip[2], [], relief_who)
    $ renpy.pause(0.3, hard=True)
    $ dream_items = [(relief_text(l), relief_is_thought(l)) for l in dream_now["lines"]]
    call screen tablet_review(dream_items)
    $ relief_lines = [dream_now["wake"]]
    call relief_play_lines
    $ relief_dev = "phone"
    $ tablet_swap_out()
    window hide
    return
