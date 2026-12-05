##############################################################################
# relief.rpy - SAM ALONE: THE RELIEF CHECK AND THE "WATCHING SOMETHING" SCENE
#
# A day file calls the check at a quiet moment:
#       call relief_check_sam
# The check looks at Sam's horniness (levels on sam_horny in writer_counters.rpy):
#       calm      nothing happens
#       restless  he gets a thought on the phone
#       urgent    the scene plays: he picks what to watch, the video plays on the
#                 sideways phone, then his thoughts and the end. orgasm("sam") drops
#                 his horniness (the amount depends on his corruption level).
# While relief_force_test is True (writer_relief.rpy) the scene always plays.
#
# THE SCENE (all of it is shown on the phone's own screen, not in the main text box)
#   1. A short setting (home for now) as cards on the upright phone. Set
#      $ relief_where = "work"  first for the toilet at work.
#   2. The menu: pills on the phone. Each option shows only if it is OPEN (see OPEN BY).
#   3. The phone turns sideways and the video waits at the start. The lead-in lines show
#      on the sideways phone, one click each. Then he presses play.
#   4. The video pauses for each of his thoughts and action lines (spread over its
#      length); each shows on the sideways phone until he clicks.
#   5. The phone turns back. The last line (where he cums) shows, the option's counter
#      changes are applied. Watching the same kind again straight away plays the hotter
#      2nd and 3rd versions in relief_variants.rpy and boosts some stats for the streak.
#   6. A new option he has not watched before gets "did he like it?": hot keeps it for
#      good (a key), never again keeps it shut.
#
# OPEN BY (an option is on the menu if ANY of these is true)
#   level:      his corruption level is at least this ("curious", "adventurous", ...)
#   same_sex:   his interest in men (sam_same_sex_interest) is at least this number
#   a key:      the story earned it (remember_choice("relief_key_<id>", "yes"))
#   a state:    he is in a state that opens it for now: "drunk", "high" or "urgent"
#               (urgent = his horniness level). Set a state with  $ relief_state = "drunk"
#               and clear it with  $ relief_state = None  at the end of the night.
#   An option with no level or same_sex is open from the start (his established tastes).
#   "Never again" shuts a state or key unlock for good. It does not close one his
#   level already opens.
#
# EDGING (options with "rounds" in relief_video_lines.rpy, on the tablet)
#   After the video he can HOLD BACK (edge) or LET GO. The same video plays again after an
#   edge, with hotter words. A let-go before the end gives relief only (the option's own
#   permanent changes are NOT applied). After relief_edges_to_imprint edges (writer_relief.rpy)
#   the choice is taken away: the next round is a forced release he cannot stop. That
#   one applies the option's permanent changes and leaves an IMPRINT on his list
#   (relief_imprints), which dreams.rpy draws on at night. The temporary boosts of a
#   streak (relief_streak_boosts) still apply from the second round, as before.
#
# TO ADD AN OPTION: add one block to relief_options below. The ladder not yet written
# is listed at the bottom of that list, in comments.
##############################################################################

default relief_state = None
default relief_where = "home"
default relief_stats_lifted = False
default relief_who = "Sam"
default relief_streak = {"id": None, "count": 0, "boosts": []}
default relief_edges = 0          # edges so far in this sitting (0 after he cums)
default relief_edging = False     # True while he is part-way through an edge sequence
default relief_perm = True        # does this release apply the option's permanent changes?
default relief_pct = None         # how much of his horniness this release takes (None = the usual)
default relief_imprint = False    # is this release an imprint?
default relief_imprints = []      # his imprints, for ever: {"id": option id, "day": day number}

init python:

    relief_corruption_order = ["straight-laced", "curious", "adventurous", "anything goes"]

    relief_intro = {
        "home": [
            "The house is quiet. [emma_nm] is still out with [tammy_nm], and the whole afternoon is his.",
            "[sam_nm] sinks onto the couch with his phone, opens a private window and scrolls without hurrying.",
            "The first thought is that he should do something useful. The second thought, lower down, is much louder.",
        ],
        "work": [
            "Ten minutes before the next meeting, and his mind has been somewhere else all morning.",
            "[sam_nm] locks the stall door, sits down and opens a private window on his phone.",
            "Somebody is washing their hands outside. He waits until the door swings shut.",
        ],
        "home_night": [
            "Midnight is close. Upstairs, [emma_nm] is asleep with her back to his side of the bed.",
            "[sam_nm] sits in the dark living room, the game long over, too wired to follow her up.",
            "He tells himself he'll check the scores. His thumb has other ideas.",
        ],
        "home_morning": [
            "Ten to six. The house is dark and [emma_nm] is still asleep.",
            "[sam_nm] should be in the shower. Instead he's on the edge of the bed with his phone, wide awake in all the wrong ways.",
            "Twenty minutes before he has to leave. Plenty of time, if he's quick.",
        ],
    }

    relief_after = [
        "He lies there for a minute, breathing hard, the quiet ticking around him.",
        "{i}Better. Clearer.{/i}",
        "[sam_nm] cleans up, closes the window and clears the history, a small, practised routine.",
    ]

    relief_options = [
        {
            "id": "vanilla",
            "pill": "Vanilla",
            "category": "straight",
            "menu": "Something classic. Slow, kissing, nothing complicated.",
            "established": True,
            "change": {},
            "pre": [
                "Nothing fancy today. He wants to watch a woman who wants it as badly as he does.",
                "{i}Slow. Hot. Let her take her time.{/i}",
            ],
            "post": [
                "On screen she pulls him down by the shirt and kisses him like she is starving. [sam_nm]'s hand is already inside his jeans.",
                "{i}Look at her. Look at the way she grinds on him. God, I'd love to be underneath that.{/i}",
                "His cock is hard and heavy in his fist, and he strokes it slowly, thumb dragging across the swollen head each time he reaches the top.",
                "She moans as he slides into her, and [sam_nm] matches the rhythm, long strokes now, faster, his breath catching.",
                "{i}Fuck, yes. Fuck her. Give it to her. Harder.{/i}",
                "She cries out and clutches the sheets, and that is it, he is gone. His hips lift off the seat, his fist pumps, and he cums in thick hot ropes across his stomach, swallowing the groan.",
            ],
        },
        {
            "id": "blowjob",
            "pill": "Blowjob",
            "category": "straight",
            "menu": "A girl on her knees. Blowjobs.",
            "established": True,
            "change": {},
            "pre": [
                "A woman on her knees. That is what he wants today.",
                "{i}Let me see that mouth working.{/i}",
            ],
            "post": [
                "She looks up at the camera with her lips wrapped around him, and [sam_nm] swears under his breath.",
                "{i}Christ, look at her eyes. She's choking on it and she loves it.{/i}",
                "His fist moves in time with her head, tight and quick, his cock slick in his hand.",
                "{i}Take it. All the way down. Good girl.{/i}",
                "She gags, drools, keeps going, and he is so close his thighs are shaking.",
                "He grunts, tightens, and cums hard, spilling over his knuckles and onto his stomach while she swallows on the screen.",
            ],
        },
        {
            "id": "cumshot",
            "pill": "Cum",
            "category": "straight",
            "menu": "Cumshots. Watching it land.",
            "established": True,
            "change": {},
            "pre": [
                "He wants to see it land. That is the whole point today.",
                "{i}Skip to the good part.{/i}",
            ],
            "post": [
                "He scrubs ahead until the guy is groaning over her face, her mouth open, waiting.",
                "{i}Do it. Give it to her. Cover her.{/i}",
                "[sam_nm] is already stroking hard, his free hand gripping the cushion.",
                "The first thick spurt hits her cheek and lips, then another across her chin, and she grins up at the camera, dripping.",
                "{i}Fuck, look at that mess. Look at her face.{/i}",
                "That tips him over. His cock jerks in his fist and he cums in long pulses, pumping out every last drop and hissing through his teeth.",
            ],
        },
        {
            "id": "anal",
            "pill": "Anal",
            "category": "straight",
            "menu": "Anal.",
            "established": True,
            "change": {},
            "pre": [
                "Tight. Dirty. He knows exactly what he wants.",
                "{i}Don't be shy. Show me.{/i}",
            ],
            "post": [
                "On screen she is bent over the bed, looking back over her shoulder, begging him not to stop.",
                "{i}Slow down. Let her take it. Look at her stretch around him.{/i}",
                "[sam_nm] strokes himself to the same slow, deep thrusts, hips twitching, his breath coming out ragged.",
                "{i}So tight. Fuck, she must feel unbelievable.{/i}",
                "Her moans turn to cries and he speeds up, his fist working fast, his balls drawing up tight.",
                "He cums with a hoarse groan, spurting hot across his belly while she shudders on the screen.",
            ],
        },
        {
            "id": "smoking",
            "pill": "Smoking",
            "category": "straight",
            "menu": "A heavily made-up girl with a cigarette.",
            "established": True,
            "change": {},
            "pre": [
                "He knows what he likes, and he likes it when they look dangerous.",
                "{i}Heavy makeup, red lips, a cigarette. Show me trouble.{/i}",
            ],
            "post": [
                "She leans against the wall with a cigarette between lipstick-smeared lips, eyeliner thick, eyes half-lidded, smoke curling out of her mouth.",
                "{i}Look at that mouth. Dark red, leaving a ring on the filter. Blow it in my face.{/i}",
                "[sam_nm]'s hand moves faster as she drops to her knees, still smoking, the lipstick smearing as she takes him in.",
                "{i}Smoke and lipstick and cock. Fuck, that is the filthiest thing I have ever seen.{/i}",
                "The ash falls, the mascara runs, and the lipstick leaves red rings down his shaft on the screen.",
                "He thinks of the heavy red lips and the smoke and he cums with a shudder, his whole body tight, hot and messy over his own fist.",
            ],
        },
        {
            "id": "lesbian",
            "pill": "Lesbian",
            "category": "straight",
            "menu": "Two women. Just them.",
            "established": True,
            "change": {},
            "pre": [
                "No man in the picture today. Only two women who want each other.",
                "{i}Slow. Soft. Let them take their time.{/i}",
            ],
            "post": [
                "Two women on a bed, one kissing the other's neck, hands sliding under silk, neither of them in any hurry.",
                "{i}Look at the way they touch each other. They know exactly what the other wants.{/i}",
                "[sam_nm] strokes lazily, watching the dark-haired one slide down between the other's thighs.",
                "{i}Fuck, that mouth. Look at her arch. Listen to that sound.{/i}",
                "When the blonde comes, gripping the sheet and swearing, [sam_nm] follows her, a slow, deep release, warm over his fist.",
            ],
        },
        {
            "id": "trans",
            "pill": "Trans + Man",
            "category": "trans",
            "menu": "A trans woman.",
            "established": True,
            "change": {"sam_trans_interest": 1},
            "pre": [
                "An established taste. He does not make excuses for it.",
                "{i}Beautiful and hung. That is the combination.{/i}",
            ],
            "post": [
                "She is tall and gorgeous, in heels and lingerie, her cock hard and curving up against her stomach as she straddles the guy.",
                "{i}Look at her. Perfect tits, perfect ass, and that cock. God, I love that.{/i}",
                "[sam_nm] strokes in time with her, thumb circling the head, his eyes locked on hers.",
                "{i}A different kind of hot. Hotter. I don't care what that means.{/i}",
                "She moans, her cock twitching, and she cums in hot streaks across his chest, her hand still sliding over herself.",
                "That pushes him over the edge. He cums in pulses with a groan, thighs shaking, his whole body going slack.",
            ],
            # The fork: asked once, the first time he watches this. It sets a flag that stays
            # (relief_trans_role = top or bottom), nudges dominance, and "bottom" opens the
            # two men and a woman option for good.
            "fork": {
                "key": "relief_trans_role",
                "ask": [
                    "{i}Would I like to be on top?{/i}",
                    "{i}Or would I want to be the one getting fucked?{/i}",
                ],
                "prompt": "What does he picture?",
                "choices": [
                    {"menu": "On top. He is the one in control.", "value": "top",
                     "change": {"sam_dominance": 1}, "opens": None,
                     "reply": ["{i}On top. Obviously. Of course on top.{/i}"]},
                    {"menu": "Getting fucked. Letting her take charge.", "value": "bottom",
                     "change": {"sam_dominance": -1, "sam_same_sex_interest": 1}, "opens": "mmf",
                     "reply": ["{i}Getting fucked? Christ. Where did that come from?{/i}",
                               "{i}It's just a thought. It doesn't mean anything.{/i}"]},
                ],
            },
        },
        {
            "id": "bi_group",
            "pill": "Trans Group",
            "category": "trans",
            "menu": "Two men and a trans woman.",
            "same_sex": 15,
            "states": ["drunk", "high", "urgent"],
            "change": {"sam_same_sex_interest": 1, "sam_corruption": 1, "sam_trans_interest": 1},
            "pre": [
                "He has never clicked on this one before. Today he does, and he is not sure why.",
                "{i}Just looking. Just curiosity. That is all.{/i}",
            ],
            "post": [
                "Two men and a trans woman, all hands and mouths, no one in charge, everyone wanting everyone.",
                "{i}Christ. That's... fuck, look at them. The way he's kissing him. The way she's watching.{/i}",
                "[sam_nm]'s hand does not slow down. If anything it speeds up, and that makes his stomach lurch.",
                "{i}Why is that hot? Why is that hotter than the girls? Do I like this or not?{/i}",
                "On screen one of the men grips the other's hair and pushes him down, and [sam_nm]'s cock jumps in his fist.",
                "{i}Yes. No. Fuck. Yes.{/i}",
                "He cums with a gasp, harder than he meant to, spurting hot over his hand and chest, and stares at the screen as it ends, breathing hard.",
            ],
            "reflect": [
                "The window goes dark and he waits for the shame. It does not come, and that is the part that unsettles him.",
                "{i}Did I like that or not? Did I really like that?{/i}",
                "{i}It doesn't mean anything. It's only porn.{/i}",
            ],
        },
        {
            "id": "ffm",
            "pill": "FFM",
            "category": "straight",
            "menu": "Two girls and a guy.",
            "level": "curious",
            "states": ["drunk", "high"],
            "change": {"sam_corruption": 1},
            "pre": [
                "Two women and one lucky guy. A classic, and he has never made a secret of that one.",
                "{i}Girls kissing each other. Yes, please.{/i}",
            ],
            "post": [
                "Two women tangled together, kissing slowly, hands everywhere, glancing at the guy as if daring him.",
                "{i}Look at them. They don't even need him. But they want him.{/i}",
                "[sam_nm] strokes lazily at first, then faster as one slides down and takes the guy in her mouth while the other kisses his neck.",
                "{i}Two mouths on one cock. Fuck. Imagine that.{/i}",
                "They switch, and then both of them are on him, and [sam_nm] cums with a long groan, hot and messy, while on the screen the guy empties himself over their faces.",
            ],
            "reflect": [
                "{i}Nothing wrong with that. Nothing wrong with that at all.{/i}",
                "{i}Though I'd never have clicked on it a month ago.{/i}",
            ],
        },
        {
            "id": "public",
            "pill": "Public",
            "category": "straight",
            "menu": "Public sex. Somewhere she could get caught.",
            "level": "curious",
            "states": ["drunk", "high", "urgent"],
            "change": {"sam_corruption": 1},
            "pre": [
                "Risky. Somewhere she might get caught. The danger is half of it.",
                "{i}Footsteps. A door. Somebody could walk in.{/i}",
            ],
            "post": [
                "A car park, a stairwell, a rooftop, somewhere with a door that does not lock, and a woman who does not care.",
                "{i}Look at her. She keeps glancing over her shoulder. She wants someone to catch her.{/i}",
                "[sam_nm] listens to the quiet around him, and that makes it hotter, not less.",
                "{i}If someone walked in right now... fuck.{/i}",
                "His fist speeds up as she bites her lip to stay silent while he fucks her against the wall.",
                "He cums quietly and fast, biting back a groan, spurting over his hand in hot pulses.",
            ],
            "reflect": [
                "{i}The risk is what did it. The risk is what gets me every time.{/i}",
                "{i}What does that say about me?{/i}",
            ],
        },
        {
            "id": "cheating",
            "pill": "Cheating",
            "category": "straight",
            "menu": "Cheating. A married woman and another man.",
            "level": "curious",
            "states": ["drunk", "high", "urgent"],
            "change": {"sam_corruption": 1},
            "pre": [
                "He types the word and hesitates. Then he clicks.",
                "{i}It's only a video. It's only a story somebody made up.{/i}",
            ],
            "post": [
                "A wedding ring catches the light as she checks her phone, and then she is letting a stranger into the house while her husband is at work.",
                "{i}Look at the way she pretends to hesitate. She has already decided.{/i}",
                "[sam_nm]'s hand speeds up as the man pushes her against the kitchen counter and she tells him to be quick, her husband will be home soon.",
                "{i}And she wants it. She wants it more because it's wrong.{/i}",
                "On screen the ring clinks against the counter as she grips it, moaning into the stranger's shoulder, while her phone buzzes unanswered beside them.",
                "{i}Her husband is calling. She doesn't even look. Christ, that should not turn me on.{/i}",
                "He cums with a hard groan, spurting over his stomach, the thought of that buzzing phone still in his head.",
            ],
            "reflect": [
                "{i}That's not me. That's not what I want. Is it?{/i}",
                "{i}It's only a story. It doesn't mean anything.{/i}",
            ],
        },
        {
            "id": "mmf",
            "pill": "Bi Group",
            "category": "bisex",
            "menu": "Two men and a woman.",
            "same_sex": 20,
            "states": ["drunk", "high", "urgent"],
            "change": {"sam_same_sex_interest": 1, "sam_corruption": 1},
            "pre": [
                "There is one he has scrolled past a dozen times. Today he stops on it.",
                "{i}It's for her, obviously. Only for her.{/i}",
            ],
            "post": [
                "A woman between two men, her mouth on one and the other behind her, all of them breathing hard.",
                "{i}Look at her. She has both of them. Lucky bastards.{/i}",
                "[sam_nm]'s hand does not slow down, and his eyes keep drifting from her to the man in front of her, to his cock, hard and glistening in her mouth.",
                "{i}Why am I looking at him? I'm watching her. I'm watching her.{/i}",
                "The two men glance at each other across her back, and one of them grins and reaches over to stroke the other's chest.",
                "{i}Fuck. That shouldn't... I don't want to stop watching.{/i}",
                "He cums with a gasp, harder than he meant to, spurting over his hand and stomach, and realises he has been staring at the men the whole time.",
            ],
            "reflect": [
                "He looks at the dark screen and waits for the shame. It does not come.",
                "{i}Did I like that or not? I came harder than I have in months.{/i}",
                "{i}It was the woman. It was the woman. Wasn't it?{/i}",
            ],
        },
        {
            "id": "gay",
            "pill": "Two Men",
            "category": "gay",
            "menu": "Two men.",
            "level": "adventurous",
            "same_sex": 30,
            "states": ["drunk", "high", "urgent"],
            "change": {"sam_same_sex_interest": 2, "sam_corruption": 1},
            "pre": [
                "No woman this time, and no excuse. He just picks it.",
                "{i}I'm only curious. I just want to see.{/i}",
            ],
            "post": [
                "Two men, one pressing the other against a wall, kissing hard, hands dragging down each other's backs.",
                "{i}Look at his hands. Look at the way he grabs him. God, they really want each other.{/i}",
                "[sam_nm]'s hand is moving before he decides to move it, slow and heavy, his heart thudding.",
                "{i}That's a nice cock. Fuck. Why am I thinking that?{/i}",
                "On screen the one on his knees takes the other into his mouth, eyes up, and [sam_nm]'s breath stutters.",
                "{i}I wonder what that feels like. What it would feel like to be him.{/i}",
                "He cums hard with a ragged groan, spurting hot over his stomach, and stays staring at the screen long after it ends.",
            ],
            "reflect": [
                "He waits for the shame. It does not come, and neither does any answer.",
                "{i}Did I like that or not? ...I think I liked that.{/i}",
            ],
        },
        {
            "id": "sissy_hypno",
            "pill": "Sissy",
            "category": "hypno",
            "menu": "Sissy hypno. A soft voice telling him what he is.",
            "level": "anything goes",
            "states": ["drunk", "high", "urgent"],
            "change": {"sam_feminization": 1, "sam_dominance": -1, "sam_corruption": 1},
            "pre": [
                "He has the tab open before he admits he wants it. Headphones in, brightness turned down.",
                "{i}Just to relax. Just to let my head go quiet.{/i}",
            ],
            "post": [
                "A slow spiral turns on the screen, pink and white, and a woman's voice, warm and low, tells him to breathe and let his thoughts go soft.",
                "{i}Good. Just listen. Don't think. She's right, thinking is so tiring.{/i}",
                "The voice says his fingers feel good wrapped around himself, that good girls touch themselves slowly, and [sam_nm]'s hand obeys before he has noticed the word.",
                "{i}Girls. She said good girls. Why does that make my stomach drop, and my cock jump?{/i}",
                "On screen lace-covered hands slide over a smooth body while the voice counts him down, deeper, softer, every number a stroke.",
                "At zero she tells him to cum like a good girl, and [sam_nm] does, hard, hips shaking, a small helpless sound escaping him that he does not recognise as his own.",
            ],
            "reflect": [
                "The screen goes dark and his reflection looks back at him, flushed, hair a mess, mouth a little open.",
                "{i}Did I like that or not? ...I liked being told what to do. I liked it a lot.{/i}",
                "{i}It's only a video. It's only words. It doesn't mean anything.{/i}",
            ],
        },
        {
            "id": "trans_solo",
            "pill": "Trans Solo",
            "category": "trans",
            "menu": "Trans Solo",
            "established": True,
            "change": {"sam_trans_interest": 1},
            "pre": [
                "He wants her alone today. No one else in the frame, nobody to share her with.",
                "{i}Just her. Just let me look at her.{/i}",
            ],
            "post": [
                "She is on the bed in black lingerie, lit by a single lamp, one hand sliding slowly over her stomach, teasing the line of the lace.",
                "{i}Look at her. Every inch of her is a decision she made. God, that is sexy.{/i}",
                "She slips the lace aside and her cock is already hard and flushed, and she wraps her fingers around it and looks straight into the lens. [sam_nm] matches her pace.",
                "{i}Slow. Show me. Tell me you are doing this for me.{/i}",
                "She whispers that she is close, her hips roll, and her breath breaks on a moan that goes straight down his spine.",
                "She comes with a gasp, streaking across her stomach, and [sam_nm] follows a heartbeat later, groaning, spilling hot over his fist.",
            ],
        },
        {
            "id": "trans_man_woman",
            "pill": "Trans Man + Woman",
            "category": "trans",
            "menu": "Trans Man + Woman",
            "level": "curious",
            "states": ["drunk", "high", "urgent"],
            "change": {"sam_trans_interest": 1, "sam_corruption": 1},
            "pre": [
                "He scrolls past the usual and stops on one he has never clicked.",
                "{i}A trans guy and a woman. That is... different. Different is fine.{/i}",
            ],
            "post": [
                "He is broad-shouldered and tattooed, with a faint scar across his chest where the surgery was, and he is kissing her against a kitchen counter like he has been waiting all day.",
                "{i}Look at him. Confident as hell. He knows exactly what she wants.{/i}",
                "She pulls his shirt over his head and he lets her, then lifts her onto the counter and she wraps her legs around him, and [sam_nm] strokes slowly, thumb circling the head.",
                "{i}I thought I would feel weird about it. I do not. I just feel turned on.{/i}",
                "He takes control of the moment, steady and sure, and she tells him not to stop, and the sound she makes is hungry.",
                "She comes first, clinging to his shoulders, and he follows with a deep, rough groan, and [sam_nm] cums with them, hot over his fist.",
            ],
            "reflect": [
                "The window goes dark and he realises he did not look away once, and did not want to.",
                "{i}Did I like that or not? ...I think I liked how sure of himself he was.{/i}",
                "{i}It is just a different kind of hot. It does not mean anything.{/i}",
            ],
        },
        {
            "id": "trans_man_man",
            "pill": "Trans Man + Man",
            "category": "trans",
            "menu": "Trans Man + Man",
            "same_sex": 20,
            "states": ["drunk", "high", "urgent"],
            "change": {"sam_same_sex_interest": 1, "sam_trans_interest": 1, "sam_corruption": 1},
            "pre": [
                "There is one he has scrolled past a dozen times. Today he does not scroll past.",
                "{i}Two guys. One of them trans. It is the second part I am curious about. Isn't it?{/i}",
            ],
            "post": [
                "Two men on a couch, one lean and bearded with a trans man's easy, confident swagger, the other bigger and a little shy, and the shy one is the one being kissed.",
                "{i}Look at his hands. Look at how gentle he is. And how much he wants it.{/i}",
                "The bearded one pushes him back and kneels over him, and [sam_nm]'s hand speeds up without permission.",
                "{i}Why is this so hot? Why do I keep looking at the bigger guy's face?{/i}",
                "They find a rhythm, slow and deep, gasping into each other's mouths, and [sam_nm]'s breath catches with them.",
                "The bigger one comes first, shuddering, and the other follows with a groan, and [sam_nm] cums hard, helplessly, a hoarse sound breaking out of him.",
            ],
            "reflect": [
                "He sits in the quiet afterwards and waits for the shame. It does not come.",
                "{i}Did I like that or not? I think the answer is yes. I think the answer was always yes.{/i}",
            ],
        },
        {
            "id": "bbc",
            "pill": "BBC",
            "category": "hypno",
            "menu": "BBC",
            "level": "anything goes",
            "states": ["drunk", "high", "urgent"],
            "change": {"sam_corruption": 1, "sam_dominance": -1},
            "pre": [
                "He types three letters and the whole feed rearranges itself.",
                "{i}Big. Beautiful. Confident. That is all I am going to say.{/i}",
            ],
            "post": [
                "A tall, gorgeous Black man with a grin that knows exactly what he has stands in a doorway, and a woman in a short dress takes one look at his jeans and forgets what she was saying.",
                "{i}Look at her face. She is already giving up. She has not even seen it yet.{/i}",
                "When it finally comes out she laughs in disbelief, then wraps both hands around it and still has room to spare, and [sam_nm] strokes himself slowly, mouth dry.",
                "{i}Fuck. Look at the size of that. Look how thick. God, that is beautiful.{/i}",
                "She takes him as deep as she can, eyes streaming, moaning around him, and he rests a warm hand on the back of her head and tells her she is doing perfectly.",
                "He gives her everything, and she comes just from the sound of him, and [sam_nm] comes right along with her, groaning, hot over his fist.",
            ],
            "reflect": [
                "He waits for the embarrassment. What comes instead is something closer to awe.",
                "{i}Did I like that or not? ...God, I really liked that.{/i}",
            ],
        },
        {
            "id": "mindfuck",
            "pill": "Mindfuck",
            "category": "hypno",
            "menu": "Mindfuck",
            "level": "anything goes",
            "states": ["drunk", "high", "urgent"],
            "change": {"sam_corruption": 1, "sam_dominance": -1},
            "pre": [
                "Headphones in, door locked, and a file he has saved but never opened.",
                "{i}Just let it take me. Just for a few minutes.{/i}",
            ],
            "post": [
                "The screen goes white, then pulses, slow, and a calm voice tells him that every thought is a wave and every wave is washing out.",
                "{i}Washing out. Yes. That is it. I do not need those thoughts anyway.{/i}",
                "The voice says his hand knows what to do without him, and [sam_nm] watches his own fist begin to move, slow, steady, as if it belonged to somebody else.",
                "{i}I am not even deciding. It is just doing it. Fuck, that is hot.{/i}",
                "Words flash across the screen too fast to read, OBEY, SOFT, EMPTY, and each flash makes his stomach clench and his cock throb.",
                "'Now,' the voice says, and he cums on command, hard, mindless, helpless, a long, trembling release with nothing at all in his head.",
            ],
            "reflect": [
                "When he comes back to himself the room is very quiet and his heart is still racing.",
                "{i}Did I like that or not? ...I loved not having to think. I loved it so much.{/i}",
            ],
        },
        {
            "id": "subfun",
            "pill": "SubFun",
            "category": "hypno",
            "menu": "SubFun",
            "level": "anything goes",
            "states": ["drunk", "high", "urgent"],
            "change": {"sam_dominance": -1},
            "pre": [
                "He knows what he wants to hear today: instructions.",
                "{i}Tell me what to do. I am tired of deciding.{/i}",
            ],
            "post": [
                "A woman in black leather boots sits in a chair and tells a man on his knees that he may look at her, but he may not touch himself.",
                "{i}'May not.' Fuck. The way she says it. Like it is already settled.{/i}",
                "[sam_nm]'s hand is already moving, which makes it worse, because he cannot help imagining being the one denied.",
                "{i}Ask nicely. Say please. I would. Christ, I would.{/i}",
                "She lets the man beg, drawing it out, then allows him exactly three strokes before telling him to stop, and [sam_nm] groans with him, a long, shaky breath.",
                "She finally says the word, and the man spills across the floor with a cry, and [sam_nm] cums with him, trembling, hot over his stomach.",
            ],
            "reflect": [
                "The screen goes dark and the quiet feels different, almost like permission.",
                "{i}Did I like that or not? ...I liked being told when. I liked waiting for it.{/i}",
            ],
        },
        {
            "id": "feminize",
            "pill": "Feminize Me",
            "category": "hypno",
            "menu": "Feminize Me",
            "level": "anything goes",
            "states": ["drunk", "high", "urgent"],
            "change": {"sam_feminization": 1, "sam_dominance": -1},
            "pre": [
                "There is a category he has bookmarked and never opened: the ones where a man becomes a girl, one step at a time.",
                "{i}Just to see how they do it. Just curious.{/i}",
            ],
            "post": [
                "A man sits in front of a mirror in his underwear while a woman kneels behind him, brushing his hair and telling him how pretty he is going to look.",
                "{i}Look at his face. Half scared, half thrilled. God, I know that look.{/i}",
                "She paints his lips, slowly, a soft pink, dusts blush over his cheekbones and fastens a pair of silver earrings, and [sam_nm]'s hand is moving, slow, aching.",
                "{i}Lipstick. Eyeliner. Look at him change. Look at him become someone else.{/i}",
                "She slides stockings up his legs, buttons a pale satin slip, and turns him to face the mirror, and his breath catches at who looks back.",
                "'There she is,' the woman whispers, and the man comes untouched, shaking, and [sam_nm] cums with him, a deep, helpless groan, hot over his hand.",
            ],
            "reflect": [
                "The screen goes dark and he finds he is touching his own lips.",
                "{i}Did I like that or not? ...I wondered what I would look like. I wondered it a lot.{/i}",
            ],
        },
        {
            "id": "bi_blowjob",
            "pill": "Bi Blowjobs",
            "category": "bisex",
            "menu": "Bi Blowjobs",
            "same_sex": 25,
            "states": ["drunk", "high", "urgent"],
            "change": {"sam_same_sex_interest": 1, "sam_corruption": 1},
            "pre": [
                "A man, a woman, and one cock between them.",
                "{i}Both of them. Taking turns. Why does that make my mouth water?{/i}",
            ],
            "post": [
                "A woman and a man kneel side by side, sharing a stranger between them, tongues trading places, eyes up, working in perfect sync.",
                "{i}Look at them. They are so good at this. Her mouth, then his. Fuck.{/i}",
                "[sam_nm]'s eyes keep finding the man's mouth, the way it wraps, the way the stranger's hand rests on the back of his head, and his own hand is moving, slow and heavy.",
                "{i}It is the same thing she is doing. It is exactly the same thing. So why am I watching him?{/i}",
                "The two of them kiss over the head of the cock, shining and messy, and [sam_nm]'s stomach drops.",
                "The stranger finishes over both their tongues with a groan, and [sam_nm] cums with a gasp, thick over his hand, still looking at the man's mouth.",
            ],
            "reflect": [
                "The window goes dark and he sits very still, tasting nothing, remembering everything.",
                "{i}Did I like that or not? ...I think I liked watching him. I think I liked it a lot.{/i}",
            ],
        },
        {
            "id": "bi_fucking",
            "pill": "Bi Fucking",
            "category": "bisex",
            "menu": "Bi Fucking",
            "same_sex": 30,
            "states": ["drunk", "high", "urgent"],
            "change": {"sam_same_sex_interest": 1, "sam_corruption": 1},
            "pre": [
                "He wants the one where nobody is only one thing.",
                "{i}A man who wants everyone. Just once, let me see what that looks like.{/i}",
            ],
            "post": [
                "A man with a kind face and a lot of confidence is fucking a woman slowly on her back, and a second man kneels behind him, kissing his neck, one hand sliding down his spine.",
                "{i}He is getting touched by both of them. Fuck, look at his face.{/i}",
                "The woman pulls him down to kiss her while the second man guides his hips, and [sam_nm] strokes himself with a slow, aching grip, thumb circling the head.",
                "{i}He is in the middle. Everything is for him.{/i}",
                "The second man's hand wraps round the first man's cock as he thrusts, and [sam_nm]'s breath leaves him in a rush.",
                "They all come together in a long tangle of moans, and [sam_nm] cums with them, groaning, hot and hard over his fist.",
            ],
            "reflect": [
                "He waits for the questions, but what he feels is oddly calm.",
                "{i}Did I like that or not? ...I think I liked that nobody had to be only one thing.{/i}",
            ],
        },
        {
            "id": "bi_domsub",
            "pill": "Bi Dom/Sub",
            "category": "bisex",
            "menu": "Bi Dom/Sub",
            "same_sex": 35,
            "states": ["drunk", "high", "urgent"],
            "change": {"sam_same_sex_interest": 1, "sam_corruption": 1, "sam_dominance": -1},
            "pre": [
                "There is one with a rule: the man does what they say.",
                "{i}A couple in charge. And a man who wants to be told.{/i}",
            ],
            "post": [
                "A woman in a black dress sits on the arm of a chair while her husband stands behind a younger man kneeling at their feet, a strap loosely around his wrists.",
                "{i}Look at him. He has not been touched yet and he is already shaking.{/i}",
                "The woman tells him to look at her, the husband tells him to look at him, and he cannot decide, and [sam_nm]'s hand is moving, slowly, aching.",
                "{i}Both of them. Telling him what to do. Fuck, I know that feeling. I know that wanting to be told.{/i}",
                "They let him serve them in turns, the woman first, then her husband, and each of them praises him in a different voice.",
                "'Good boy,' they say together, and the kneeling man comes without being touched, and [sam_nm] cums with him, trembling, hot over his hand.",
            ],
            "reflect": [
                "The screen goes dark and he realises he has been holding his breath.",
                "{i}Did I like that or not? ...I liked how much he trusted them.{/i}",
            ],
        },
        {
            "id": "gay_blowjob",
            "pill": "Gay Blowjobs",
            "category": "gay",
            "menu": "Gay Blowjobs",
            "same_sex": 35,
            "states": ["drunk", "high", "urgent"],
            "change": {"sam_same_sex_interest": 1, "sam_corruption": 1},
            "pre": [
                "He types the words and does not flinch.",
                "{i}Just the mouths. I want to see what a man does with his mouth.{/i}",
            ],
            "post": [
                "A broad-shouldered man sits on the edge of a bed, and another kneels between his knees, hands resting on his thighs, looking up at him.",
                "{i}Look at the way he looks up. Like he has wanted this all week.{/i}",
                "The kneeling man takes him in slowly, all the way, eyes closed, and the man on the bed lets his head fall back, and [sam_nm]'s hand is moving.",
                "{i}He knows exactly what he is doing. He knows how it feels. That is why it is so good.{/i}",
                "The pace builds, wet and deep, a hand in his hair, a groan from low in the chest, and [sam_nm]'s breath is ragged.",
                "The man on the bed comes with a shudder and a curse, and [sam_nm] cums with him, hard, a rough sound breaking out of him.",
            ],
            "reflect": [
                "He sits there in the silence, thinking about a mouth that was not on the screen.",
                "{i}Did I like that or not? ...I think I wondered what it would be like. I wondered a lot.{/i}",
            ],
        },
        {
            "id": "gay_fucking",
            "pill": "Gay Fucking",
            "category": "gay",
            "menu": "Gay Fucking",
            "same_sex": 40,
            "states": ["drunk", "high", "urgent"],
            "change": {"sam_same_sex_interest": 1, "sam_corruption": 1},
            "pre": [
                "He does not make a speech about it. He just picks it.",
                "{i}No excuses today. I want to watch it happen.{/i}",
            ],
            "post": [
                "A man with a heavy, powerful body is bent over the back of a couch, looking over his shoulder, while the man behind him pushes slowly inside.",
                "{i}Look at his face. Look at the way he takes it. God, he wants it so much.{/i}",
                "The pace builds, a hand on his hip, a hand in his hair, and the man on the couch pushes back against him, and [sam_nm]'s fist moves faster.",
                "{i}I want to know what that feels like. From the inside.{/i}",
                "They change position, the man from the couch now on his back with his legs high, and the two of them kiss as they move.",
                "He comes untouched, gasping, and the other follows, and [sam_nm] cums with them, hard, over his fist, no excuses left.",
            ],
            "reflect": [
                "He lies there with the dark screen and one very clear feeling.",
                "{i}Did I like that or not? ...I wanted to be him. I wanted to be either of them.{/i}",
            ],
        },
        {
            "id": "gay_group",
            "pill": "Gay Group",
            "category": "gay",
            "menu": "Gay Group",
            "same_sex": 45,
            "states": ["drunk", "high", "urgent"],
            "change": {"sam_same_sex_interest": 1, "sam_corruption": 1},
            "pre": [
                "More than two. He has stopped counting how many he wants.",
                "{i}Let me see them all together.{/i}",
            ],
            "post": [
                "Four men in a big, warmly lit room, no script, no rush, a tangle of mouths and hands, someone laughing as someone else is pulled down onto the bed.",
                "{i}Look at them. They are all so into it. Nobody is pretending.{/i}",
                "One man is on his knees taking two in turn while a third kisses his neck and a fourth watches, stroking himself, waiting, and [sam_nm]'s hand is moving without his permission.",
                "{i}So many hands. So many mouths. There is always someone touching someone.{/i}",
                "They change places, two together, then one in the middle, and nobody is left out for long.",
                "They finish in a messy pile of groans, and [sam_nm] cums hard, lips parted, hot over his hand and stomach.",
            ],
            "reflect": [
                "The quiet afterwards is strange and warm.",
                "{i}Did I like that or not? ...I liked picturing myself in the middle of that.{/i}",
            ],
        },
        {
            "id": "gay_domsub",
            "pill": "Gay Dom/Sub",
            "category": "gay",
            "menu": "Gay Dom/Sub",
            "same_sex": 50,
            "states": ["drunk", "high", "urgent"],
            "change": {"sam_same_sex_interest": 1, "sam_corruption": 1, "sam_dominance": -1},
            "pre": [
                "He has a taste for being told what to do, and he is not sure it only applies to women.",
                "{i}A man in charge. A man who obeys. Show me.{/i}",
            ],
            "post": [
                "A man in a dark shirt sits in a leather chair, calm and unhurried, while a younger man kneels on the floor in front of him, wearing only a collar.",
                "{i}Look at the way he waits. Hands behind his back. Eyes down. So still.{/i}",
                "The man in the chair tells him to look up, and he does, then tells him to ask, and the kneeling man whispers the request, and [sam_nm]'s hand is moving slowly.",
                "{i}Ask. Please. I know that sound. I know exactly what that sounds like.{/i}",
                "'Good boy,' says the man in the chair, and a shiver runs through the younger one, and through [sam_nm].",
                "He is allowed to finish at his master's feet with a broken sound, and [sam_nm] cums with him, shuddering, hot over his stomach.",
            ],
            "reflect": [
                "The screen goes dark and he realises how tightly he has been gripping the arm of the couch.",
                "{i}Did I like that or not? ...I would have said please. I think I would have said it so easily.{/i}",
            ],
        },
        # NOT WRITTEN YET (the ladder agreed with Sam; add a block above when each is ready):
        #   Adventurous (corruption 50 or more): group scenes, hotwife and
        #       cuckold, heavier BDSM, pegging.
        #       Cuckold and pegging pull sam_dominance down.
        #   Anything goes (corruption 75 or more): sissy and feminization, chastity and
        #       denial, humiliation. Each adds sam_feminization 1 and pulls sam_dominance down.
        #   Curious (25 to 49), still to write: dirty talk, light bondage.
    ]

    relief_by_id = dict((o["id"], o) for o in relief_options)

    # The temporary boost for the same kind in a row (from the second one). It is taken
    # back when he watches something different. Options not listed give no boost.
    relief_streak_boosts = {
        "trans":    {"sam_same_sex_interest": 2, "sam_trans_interest": 2},
        "bi_group": {"sam_same_sex_interest": 2, "sam_trans_interest": 1},
        "mmf":      {"sam_same_sex_interest": 2},
        "gay":      {"sam_same_sex_interest": 2},
        "ffm":      {"sam_corruption": 1},
        "public":   {"sam_corruption": 1},
        "cheating": {"sam_corruption": 1, "sam_loyalty": -1},
        "sissy_hypno": {"sam_feminization": 1, "sam_dominance": -2},
        "trans_solo": {"sam_trans_interest": 2},
        "trans_man_woman": {"sam_trans_interest": 2},
        "trans_man_man": {"sam_same_sex_interest": 2, "sam_trans_interest": 2},
        "bbc": {"sam_corruption": 1, "sam_dominance": -1},
        "mindfuck": {"sam_dominance": -2},
        "subfun": {"sam_dominance": -2},
        "feminize": {"sam_feminization": 1, "sam_dominance": -2},
        "bi_blowjob": {"sam_same_sex_interest": 2},
        "bi_fucking": {"sam_same_sex_interest": 2},
        "bi_domsub": {"sam_same_sex_interest": 2, "sam_dominance": -2},
        "gay_blowjob": {"sam_same_sex_interest": 2},
        "gay_fucking": {"sam_same_sex_interest": 2},
        "gay_group": {"sam_same_sex_interest": 2},
        "gay_domsub": {"sam_same_sex_interest": 2, "sam_dominance": -2},
    }

    def relief_key(opt):
        return "relief_key_" + opt["id"]

    def relief_by_level(opt):
        if opt.get("level") is None and opt.get("same_sex") is None:
            return True
        if opt.get("level") is not None:
            have = relief_corruption_order.index(counter_level("sam_corruption"))
            if have >= relief_corruption_order.index(opt["level"]):
                return True
        if opt.get("same_sex") is not None:
            if get_counter("sam_same_sex_interest") >= opt["same_sex"]:
                return True
        return False

    def relief_by_state(opt):
        if remembered_choice_is(relief_key(opt), "no"):
            return False
        for s in opt.get("states", []):
            if s == "urgent":
                if counter_level("sam_horny") == "urgent":
                    return True
            elif store.relief_state == s:
                return True
        return False

    def relief_is_open(opt):
        if relief_by_level(opt):
            return True
        if remembered_choice_is(relief_key(opt), "yes"):
            return True
        return relief_by_state(opt)

    # The categories on the first menu. A category shows only when something in it is open.
    relief_categories = [("straight", "Straight"), ("trans", "Trans"), ("bisex", "Bi Sex"),
                         ("gay", "Gay"), ("hypno", "Hypno")]

    # The pills on a category's menu: (the pill's words, the option's id), open options only.
    def relief_menu_items(category):
        return [(opt["pill"], opt["id"]) for opt in relief_options
                if opt["category"] == category and relief_is_open(opt)]

    # The two menus: first the category, then what is in it (with a Back pill). Gives back
    # the id of the option he picks.
    # HYPNO asks for his consent when he opens it. "Yes" is kept for good and it is never
    # asked again. "No" closes it for now, but Hypno stays on the menu, and picking it again
    # asks again, so he can open it any time by consenting.
    def relief_pick_option():
        names = dict(relief_categories)
        while True:
            cats = []
            for cid, label in relief_categories:
                if relief_menu_items(cid):
                    cats.append((label, cid))
            cat = relief_menu("What does he feel like watching?", cats, 2)
            if cat == "hypno" and not remembered_choice_is("relief_hypno_consent", "yes"):
                said = relief_menu("Do you consent to watching videos that might influence your sexuality?",
                                   [("Yes. I consent.", "yes"), ("No.", "no")], 1)
                remember_choice("relief_hypno_consent", said)
                if said != "yes":
                    continue
            items = relief_menu_items(cat) + [("Back", "__back")]
            pick = relief_menu(names[cat], items, 2)
            if pick != "__back":
                return pick

    # Shows a menu as pills on the phone and gives back the value of the one he taps.
    def relief_menu(title, items, cols=1):
        if store.relief_dev == "tablet":
            return renpy.call_screen("relief_tab_pills", title, items, cols)
        return renpy.call_screen("relief_pills", title, items, cols)

    # Which lines play: the first version, or the hotter second and third when he watches the
    # same kind again in a row (relief_variants.rpy).
    def relief_post_for(opt, streak_count):
        versions = relief_variants.get(opt["id"], [])
        if streak_count >= 2 and versions:
            return versions[min(streak_count - 2, len(versions) - 1)]
        return opt["post"]

    def relief_is_new(opt):
        if opt.get("established"):
            return False
        return not remembered_choice_is("relief_seen_" + opt["id"], "yes")

    # THE VIDEO, START TO FINISH, ON THE SIDEWAYS PHONE
    # It is run by a timer on the invisible screen relief_driver (below), one small step
    # every 0.1 seconds. (A loop that waits with renpy.pause does not work here: while the
    # video player is on screen it keeps restarting the screen, and the waits never finish.)
    #   turn      the phone turns; the video is held at the start
    #   lead      the lead-in lines show on the sideways phone, one click each
    #   hold      "Press play to start"; he presses play
    #   play      the video pauses for each of his thoughts (spread evenly over its length);
    #             the thought shows until he clicks, then the video carries on
    #   end       the video is over (or he stopped it)
    #   restore   waiting for the upright phone to come back
    relief_vs = {}

    def relief_start_video(lead, caps, who):
        relief_vs.clear()
        relief_vs.update({"state": "turn", "lead": list(lead), "caps": list(caps), "who": who,
                          "i": 0, "shown": 0, "card": False, "resume": False, "ticks": 0})

    def relief_card_show(line):
        relief_vs["card"] = True
        renpy.show_screen("relief_card", relief_text(line), relief_vs["who"], relief_is_thought(line), True)

    # Called when he clicks the card on the sideways phone.
    def relief_card_done():
        relief_vs["card"] = False
        renpy.hide_screen("relief_card")
        renpy.restart_interaction()

    def relief_set_state(name):
        renpy.write_log("relief: state %s (video pos %.2f, paused %r)", name, video_state.pos, video_state.paused)
        relief_vs["state"] = name

    # What was not shown (he stopped the video early). Shown on the upright phone after.
    def relief_leftover():
        return relief_vs["caps"][relief_vs["shown"]:]

    def relief_tick():
        vs = relief_vs
        if not vs:
            return True
        st = video_state
        vs["ticks"] += 1
        state = vs["state"]
        turned = getattr(store, "video_turn_done", False)

        if vs["ticks"] > 6000:
            renpy.hide_screen("relief_card")
            renpy.hide_screen("relief_play_hint")
            return True

        if state == "turn":
            if st.active and turned:
                if not st.paused:
                    video_toggle_pause()
                relief_set_state("lead")
            elif vs["ticks"] > 100 and not renpy.get_screen("image_preview"):
                relief_set_state("restore")

        elif state == "lead":
            if not st.active:
                relief_set_state("end")
            elif not vs["card"]:
                if vs["i"] < len(vs["lead"]):
                    relief_card_show(vs["lead"][vs["i"]])
                    vs["i"] += 1
                else:
                    renpy.show_screen("relief_play_hint")
                    relief_set_state("hold")

        elif state == "hold":
            if not st.active:
                relief_set_state("end")
            elif not st.paused:
                renpy.hide_screen("relief_play_hint")
                relief_set_state("play")

        elif state == "play":
            if not st.active:
                relief_set_state("end")
            elif vs["card"]:
                pass
            elif vs["resume"]:
                vs["resume"] = False
                if st.paused:
                    video_toggle_pause()
            else:
                n = len(vs["caps"])
                length = st.length or 24.0
                if vs["shown"] < n and not st.paused and st.pos >= (vs["shown"] + 1) * length / (n + 1.0):
                    video_toggle_pause()
                    relief_card_show(vs["caps"][vs["shown"]])
                    vs["shown"] += 1
                    vs["resume"] = True

        elif state == "end":
            renpy.hide_screen("relief_card")
            renpy.hide_screen("relief_play_hint")
            relief_set_state("restore")

        elif state == "restore":
            if not (renpy.get_screen("image_preview") or renpy.get_screen("video_restore")):
                relief_set_state("done")
                return True

        return None

    def relief_is_thought(line):
        return line.startswith("{i}")

    def relief_text(line):
        return line.replace("{i}", "").replace("{/i}", "")

    # A streak of the same kind in a row gives a temporary boost: from the second one in a
    # row, the stats in relief_streak_boosts move up. When he watches something different
    # the streak ends and the boost is taken back. Gives back how long the streak is.
    def relief_apply_streak(opt):
        streak = store.relief_streak
        if streak["id"] != opt["id"]:
            for ident, amount in streak["boosts"]:
                change_counter(ident, -amount, "relief streak ended")
            streak = {"id": opt["id"], "count": 0, "boosts": []}
            store.relief_streak = streak
        streak["count"] += 1
        if streak["count"] >= 2:
            for ident, amount in relief_streak_boosts.get(opt["id"], {}).items():
                change_counter(ident, amount, "relief streak x" + str(streak["count"]))
                streak["boosts"].append((ident, amount))
        return streak["count"]


# The check. Call it at a quiet moment in a day file.
label relief_check_sam:
    $ relief_level = counter_level("sam_horny")
    if relief_force_test and relief_test_state:
        $ relief_state = relief_test_state
    if relief_force_test and relief_test_stats and not relief_stats_lifted:
        python:
            for relief_ident, relief_value in relief_test_stats.items():
                if get_counter(relief_ident) < relief_value:
                    set_counter(relief_ident, relief_value, "relief test: stats lifted")
            relief_stats_lifted = True
    if relief_force_test or relief_level in ("urgent", "restless"):
        call relief_scene_sam
    return


# THE CARD. One line of the scene, shown on the phone's own screen. A thought of his has the
# "thoughts" label; a line of story has none. Upright phone (land False): the same card
# the other thoughts use. Sideways phone (land True): a card across the bottom of the
# sideways phone's screen, above the video controls. A click, space or Enter goes on.
screen relief_card(txt, who, thought, land):
    zorder 300
    modal True
    on "show" action Function(renpy.write_log, "relief: card shown (sideways=%r): %s", land, txt)
    $ go = (Function(relief_card_done) if land else Return(True))
    key "K_SPACE" action go
    key "K_RETURN" action go
    key "K_KP_ENTER" action go

    $ card_bg = Fixed(
        Transform(Frame("new_banner_fill", 20, 20, 20, 20), matrixcolor=TintMatrix(thought_bar_color), alpha=thought_card_alpha),
        Transform(Frame("new_banner_edge", 20, 20, 20, 20), matrixcolor=TintMatrix(thought_edge_color), alpha=thought_edge_alpha))
    if thought_accent_show:
        $ card_bg = Fixed(card_bg, Transform(Frame("new_banner_accent", 20, 20, 20, 20), matrixcolor=TintMatrix(thought_accent_color)))

    if land:
        # Where the sideways phone's screen is (the same sums as landscape_player).
        $ ph_left = config.screen_width - video_landscape_size[0] - video_landscape_right
        $ ph_top = int(video_landscape_centre - video_landscape_size[1] / 2.0)
        $ sx = ph_left + video_landscape_screen[0]
        $ sy = ph_top + video_landscape_screen[1]
        $ sw = video_landscape_screen[2]
        $ sh = video_landscape_screen[3]

        button:
            xfill True
            yfill True
            background None
            action go

        frame:
            xpos sx + 24
            ypos sy + sh - video_controls_height - 12
            yanchor 1.0
            xsize sw - 48
            background card_bg
            padding (28, 18, 28, 18)
            vbox:
                xfill True
                spacing 8
                if thought:
                    text (chat_clean(thinking_named_text) % who) size chat_name_size color thought_label_color font font_system
                text txt:
                    size 25
                    color thought_text_color
                    font (font_thought if thought else font_system)
                text "click to go on" size 15 color "#7d8790" font font_system xalign 1.0
    else:
        add AlphaMask(Solid(dim_layer_color(), xysize=(471, 945)), phone_screen_mask):
            at thought_fade
            xalign 1.0
            ypos 50

        button:
            xalign 1.0
            ypos 50
            xysize (471, 945)
            background None
            action Return(True)

        frame:
            at thought_fade
            xalign 1.0
            xoffset banner_x
            ypos thought_bottom
            yanchor 1.0
            xsize new_banner_width
            background card_bg
            padding (26, 14, 22, 16)
            vbox:
                xfill True
                spacing 6
                if thought:
                    text (chat_clean(thinking_named_text) % who) size chat_name_size color thought_label_color font font_system
                text txt:
                    size thought_size + 2
                    color thought_text_color
                    font (font_thought if thought else font_system)
                text "tap to go on" size 14 color "#7d8790" font font_system xalign 1.0


# THE PILLS. A menu on the upright phone's screen, as pills like the chat's reply buttons,
# over a dark layer. cols is how many pills side by side. Gives back the value of the
# pill he taps (relief_menu in relief.rpy).
screen relief_pills(title, items, cols):
    zorder 300
    modal True
    $ look = reply_look()
    $ pill_w = int((410 - (cols - 1) * 10) / cols)

    add AlphaMask(Solid(dim_layer_color(), xysize=(471, 945)), phone_screen_mask):
        at thought_fade
        xalign 1.0
        ypos 50

    fixed:
        xalign 1.0
        ypos 50
        xysize (471, 945)
        at thought_fade
        vbox:
            xalign 0.5
            ypos 120
            spacing 22
            text title:
                xalign 0.5
                xsize 400
                text_align 0.5
                size 22
                color "#ffffff"
                font font_system
            vbox:
                xalign 0.5
                spacing 10
                for row in range(0, len(items), cols):
                    hbox:
                        xalign 0.5
                        spacing 10
                        for label, value in items[row:row + cols]:
                            button:
                                xsize pill_w
                                padding (reply_border_width, reply_border_width)
                                background reply_pill(look["border"], look["border_alpha"])
                                hover_background reply_pill(look["hborder"], look["hborder_alpha"])
                                action Return(value)
                                frame:
                                    xfill True
                                    padding (reply_button_pad_x - reply_border_width, reply_button_pad_y - reply_border_width)
                                    background reply_pill(look["body"], look["body_alpha"])
                                    hover_background reply_pill(look["hbody"], look["hbody_alpha"])
                                    text label:
                                        xalign 0.5
                                        text_align 0.5
                                        size reply_text_size
                                        color look["text"]
                                        hover_color look["hover_text"]
                                        font font_reply


# The invisible screen that runs the video sequence (relief_tick). Shown with call screen,
# it ends when the video is over and the upright phone is back. It sits above everything
# and draws nothing.
screen relief_driver():
    zorder 400
    timer 0.1 repeat True action Function(relief_tick)


# A small prompt in the middle of the sideways phone's screen while the video is held at the
# start, waiting for him to press play. It is not modal, so the video controls still work.
screen relief_play_hint():
    zorder 250
    on "show" action Function(renpy.write_log, "relief: play hint shown")
    $ ph_left = config.screen_width - video_landscape_size[0] - video_landscape_right
    $ ph_top = int(video_landscape_centre - video_landscape_size[1] / 2.0)
    frame:
        xpos ph_left + video_landscape_screen[0] + video_landscape_screen[2] // 2
        ypos ph_top + video_landscape_screen[1] + video_landscape_screen[3] // 2 - 40
        anchor (0.5, 0.5)
        background Solid("#000000b0")
        padding (30, 14)
        text "Press play to start" size 26 color "#ffffff" font font_inter_medium


# Plays a list of lines (relief_lines) one card at a time on the upright phone's screen.
# A line wrapped in {i}...{/i} is Sam's thought, any other line is the story.
label relief_play_lines:
    $ relief_phone_up()
    $ relief_i = 0
    while relief_i < len(relief_lines):
        $ relief_line = relief_lines[relief_i]
        if relief_dev == "tablet":
            call screen tablet_card(relief_text(relief_line), relief_who, relief_is_thought(relief_line), False)
        else:
            call screen relief_card(relief_text(relief_line), relief_who, relief_is_thought(relief_line), False)
        $ relief_i += 1
    return


label relief_scene_sam:
    $ relief_who = chat_clean(speaker_name(player_id))
    $ relief_dev = "phone"
    window hide
    $ relief_phone_up()
    $ relief_lines = relief_intro.get(relief_where, relief_intro["home"])
    call relief_play_lines
    # The thought on the phone, and the choice. On the tablet the rest of the scene runs there.
    $ relief_lines = ["{i}Hmm. Maybe I should watch something.{/i}"]
    call relief_play_lines
    $ relief_go = relief_menu("Watch something?", [("Yes.", "yes"), ("Not now.", "no")], 1)
    if relief_go != "yes":
        return
    if relief_device == "tablet":
        $ tablet_swap_in()
        $ relief_dev = "tablet"
    $ relief_rounds = 0
    $ relief_edges = 0
    $ relief_edging = False
    $ relief_again = True
    while relief_again:
        call relief_round
        $ relief_rounds += 1
        if relief_edging:
            # Part-way through an edge: straight into the next round, no question asked.
            $ relief_again = True
        elif relief_rounds < relief_max_rounds:
            $ relief_choice = relief_menu("Watch another one?", [("Another one.", "again"), ("That's enough for now.", "stop")], 1)
            $ relief_again = (relief_choice == "again")
        else:
            $ relief_again = False
    if relief_dev == "tablet":
        $ relief_dev = "phone"
        $ tablet_swap_out()
    $ relief_lines = relief_after
    call relief_play_lines
    window hide
    $ time_lapse_by(25)
    return


# One round: pick something, watch it, the end. The scene above loops it.
label relief_round:
    $ relief_phone_up()
    if relief_rounds > 0 and not relief_edging:
        $ relief_lines = ["He is not done yet. Not even close."]
        call relief_play_lines
    if relief_edging:
        $ relief_pick = relief_opt["id"]
    else:
        $ relief_pick = relief_pick_option()
    $ relief_opt = relief_by_id[relief_pick]
    $ relief_new = relief_is_new(relief_opt)
    $ relief_streak_count = relief_apply_streak(relief_opt)
    $ relief_lead = list(relief_opt["pre"])
    if relief_streak_count >= 2:
        $ relief_lead.append("{i}The same again. Clearly he has a type. It hits harder this time.{/i}")
    $ relief_post = relief_post_for(relief_opt, relief_streak_count)
    $ relief_perm = True
    $ relief_pct = None
    $ relief_imprint = False

    # The video on the sideways phone. It turns and waits, the lead-in shows on its
    # screen, he presses play, and the video pauses for each thought (relief_driver, relief_tick).
    # The last line (where he cums) plays after, on the upright phone.
    if relief_opt.get("rounds") and relief_show_video and relief_dev == "tablet":
        # An edging option: see relief_edge_round below. If he held back, this round is over.
        call relief_edge_round
        if relief_edging:
            return
    elif relief_show_video and relief_dev == "tablet":
        # On the tablet (tablet_video.rpy): the video plays with nothing over it. When it
        # ends, the lead-in and the lines are shown together on one panel (tablet_review),
        # then the last line (where he cums) plays as before.
        window hide
        $ relief_clip = video_info("relief_" + relief_opt["id"], None, None)
        call tablet_video_play(relief_clip[0], relief_clip[2], [], relief_who)
        $ renpy.pause(0.3, hard=True)
        $ relief_review = [(relief_text(l), relief_is_thought(l)) for l in relief_lead + relief_post[:-1]]
        call screen tablet_review(relief_review)
        $ relief_lines = relief_post[-1:]
    elif relief_show_video:
        window hide
        $ relief_clip = video_info("relief_" + relief_opt["id"], None, None)
        show screen image_preview(video=relief_clip[0], length=relief_clip[2])
        $ relief_start_video(relief_lead, relief_post[:-1], relief_who)
        call screen relief_driver
        $ relief_left = relief_leftover()
        # The upright phone has just been put back. Give the screen a moment and a redraw,
        # so its frame (the bevel) is drawn before the story goes on.
        $ renpy.restart_interaction()
        $ renpy.pause(0.5, hard=True)
        $ relief_lines = relief_left + relief_post[-1:]
    else:
        $ relief_lines = relief_lead + relief_post
    call relief_play_lines
    python:
        if relief_perm:
            for relief_ident, relief_amount in relief_opt["change"].items():
                change_counter(relief_ident, relief_amount, "relief: " + relief_opt["id"])
        if relief_imprint:
            relief_imprints.append({"id": relief_opt["id"], "day": counter_day()})
            renpy.write_log("IMPRINT %s (day %s, imprint number %d)", relief_opt["id"], counter_day(), len(relief_imprints))
        orgasm("sam", "relief: " + relief_opt["id"] + (" (imprint)" if relief_imprint else ""), percent=relief_pct)
        remember_choice("relief_seen_" + relief_opt["id"], "yes")
        relief_edges = 0
        relief_edging = False

    if relief_opt.get("fork") and remembered_choice(relief_opt["fork"]["key"]) is None:
        $ relief_lines = relief_opt["fork"]["ask"]
        call relief_play_lines
        $ relief_fork_items = [(c["menu"], c["value"]) for c in relief_opt["fork"]["choices"]]
        $ relief_fork_pick = relief_menu(relief_opt["fork"]["prompt"], relief_fork_items, 1)
        python:
            relief_fc = [c for c in relief_opt["fork"]["choices"] if c["value"] == relief_fork_pick][0]
            remember_choice(relief_opt["fork"]["key"], relief_fork_pick)
            for relief_ident, relief_amount in relief_fc["change"].items():
                change_counter(relief_ident, relief_amount, "relief fork: " + relief_fork_pick)
            if relief_fc.get("opens"):
                remember_choice("relief_key_" + relief_fc["opens"], "yes")
        $ relief_lines = relief_fc["reply"]
        call relief_play_lines

    if relief_new:
        $ relief_lines = relief_opt.get("reflect", [])
        call relief_play_lines
        $ relief_verdict = relief_menu("Did he like it?", [("That was hot. He wants more of it.", "yes"), ("Never again.", "no")], 1)
        $ remember_choice(relief_key(relief_opt), relief_verdict)
        if relief_verdict == "yes":
            $ relief_lines = ["{i}Fine. So that is something he likes. Noted.{/i}"]
        else:
            $ relief_lines = ["{i}Never again. He closes the window and means it. Probably.{/i}"]
        call relief_play_lines
    return


# ONE ROUND OF AN EDGING OPTION (the video plays, then the words, then the choice).
# relief_opt["rounds"] holds the words for each round (relief_video_lines.rpy): "lead" and
# "review" for the panel, "hold" for after an edge, "cum" for after he lets go, and, in the last
# round, "forced". It leaves relief_lines (the last lines to play), relief_perm,
# relief_imprint and relief_pct for relief_round to finish, or relief_edging True if he held back.
label relief_edge_round:
    $ relief_rd = relief_opt["rounds"][min(relief_edges, len(relief_opt["rounds"]) - 1)]
    window hide
    $ relief_clip = video_info("relief_" + relief_opt["id"], None, None)
    call tablet_video_play(relief_clip[0], relief_clip[2], [], relief_who)
    $ renpy.pause(0.3, hard=True)
    $ relief_review = [(relief_text(l), relief_is_thought(l)) for l in relief_rd["lead"] + relief_rd["review"]]
    call screen tablet_review(relief_review)
    if relief_edges >= relief_edges_to_imprint:
        # No choice any more: he cannot hold it. This is the imprint.
        $ relief_lines = relief_rd["forced"]
        $ relief_perm = True
        $ relief_imprint = True
        $ relief_pct = relief_forced_percent
        $ relief_edging = False
        return
    $ relief_choice = relief_menu("Hold back, or let go?", [("Hold back. Not yet.", "edge"), ("Let go.", "cum")], 1)
    if relief_choice == "edge":
        $ relief_lines = relief_rd["hold"]
        call relief_play_lines
        $ relief_edges += 1
        $ relief_edging = True
    else:
        $ relief_lines = relief_rd["cum"]
        $ relief_perm = False
        $ relief_edging = False
    return


# The placeholder videos. Each one is registered here by name (relief_<id>), so the
# scene can find it. To swap a placeholder for a real video, drop the new file in
# writer/media/videos/landscape/ and change the file name on its line below.
init 5 python:
    for relief_o in relief_options:
        video_clips["relief_" + relief_o["id"]] = (
            "writer/media/videos/landscape/relief_" + relief_o["id"] + ".webm",
            "writer/media/videos/landscape/relief_" + relief_o["id"] + "_thumb.jpg",
            24.0)
        # A real video named in writer_relief.rpy replaces the placeholder (the first one
        # in the list is used), if its file is in the game folder.
        for relief_real in relief_real_videos.get(relief_o["id"], [])[:1]:
            if renpy.loadable(relief_real[0]):
                video_clips["relief_" + relief_o["id"]] = (relief_real[0], relief_real[1], 24.0)
                # Lines written for that video (relief_video_lines.rpy) replace the option's own.
                relief_mine = relief_video_lines.get(relief_o["id"])
                if relief_mine:
                    for relief_part in ("pre", "post", "reflect"):
                        if relief_part in relief_mine:
                            relief_o[relief_part] = list(relief_mine[relief_part])
                    if relief_mine.get("rounds"):
                        relief_o["rounds"] = relief_mine["rounds"]
                    relief_variants.pop(relief_o["id"], None)
