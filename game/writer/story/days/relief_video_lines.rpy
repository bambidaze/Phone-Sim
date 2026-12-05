##############################################################################
# relief_video_lines.rpy - LINES WRITTEN FOR A REAL VIDEO (game code, no engine files)
#
# The lines in relief.rpy are written for the placeholder video of each option. When a real
# video is in use (relief_real_videos in writer_relief.rpy, and its file is in the game
# folder), the lines for that video can be written to match what is on screen. They go here.
#
# Each entry is the option's id, with the same three parts the option has in relief.rpy:
#   "pre"      the lead-in, shown first on the panel after the video
#   "post"     the lines of the video; the LAST one is where he cums and is played after the panel
#   "reflect"  what he thinks afterwards
# A line wrapped in {i}...{/i} is Sam's thought. [sam_nm] is his name.
#
# An option can also have "rounds", for the EDGING scene (see relief.rpy and the notes beside
# the sissy_hypno entry below).
#
# When an option has an entry here and its real video is found, these lines replace the
# option's own, and the hotter second and third versions (relief_variants.rpy) are not used
# for it, so what is said always matches the video that plays.
##############################################################################

init 1 python:
    relief_video_lines = {

        # sissy_1.webm: POV. A blonde on all fours on a white bed, pale blue panties, a grey
        # city through the window, grinning up at the camera. The caption talks to the viewer.
        # She takes him slowly, he comes thick and heavy, and she swallows it all and looks
        # like it was delicious.
        "sissy_hypno": {
            "pre": [
                "He picks the one with the pink caption on the thumbnail before he has finished telling himself he won't. Headphones in, brightness turned down.",
                "{i}It's just a video. A blonde on a bed with a great smile. Nothing to analyse.{/i}",
            ],
            "post": [
                "The camera is the man's point of view. She is on her hands and knees on a white bed in pale blue panties, the grey city behind her through the window, looking up into the lens with a grin like she has been waiting all day for this.",
                "Bold white letters burst across the bottom of the screen, talking straight to whoever is watching: \"you finally decided to find out what a real dick tastes like.\"",
                "{i}Not me. It isn't talking to me. ...Then why did my stomach just go tight?{/i}",
                "She takes him in slowly, cheeks hollowing, eyes never leaving the camera, one hand wrapped around the base, and [sam_nm]'s own hand has found her rhythm without asking him.",
                "{i}Look at her. She isn't pretending. She looks like it's the best thing she has ever had in her mouth.{/i}",
                "His hips tense. She pulls back to the tip, tongue out, still looking up, and he comes, thick and heavy, more than seems possible, and she takes all of it, lips sealed, throat working as she swallows every drop.",
                "She opens her mouth to show him it is gone, smiles like it was the most delicious thing she has ever tasted and licks her lips, and [sam_nm] comes with a muffled groan, shaking, his free hand over his mouth, the caption still burning in his head.",
            ],
            "reflect": [
                "The screen holds on her smile, then goes dark. His reflection looks back, flushed, slack-jawed, a little shaken.",
                "{i}She made it look so good. The way she swallowed... I could not stop watching her throat.{/i}",
                "{i}It's only a video. It doesn't mean I want to know what it tastes like. Does it?{/i}",
            ],
            # THE EDGING ROUNDS. The same clip plays each round, so the words carry the
            # change: round 1 is curiosity, round 2 is hunger, round 3 is surrender.
            #   "lead"    what he does before the video, on the panel
            #   "review"  the panel he reads after the video
            #   "hold"    after he holds back (rounds 1 and 2)
            #   "cum"     after he lets go early (rounds 1 and 2): relief only
            #   "forced"  round 3: the release he cannot stop (the imprint)
            "rounds": [
                {
                    "lead": [
                        "He picks the one with the pink caption on the thumbnail before he has finished telling himself he won't. Headphones in, brightness turned down.",
                        "{i}It's just a video. A blonde on a bed with a great smile. Nothing to analyse.{/i}",
                    ],
                    "review": [
                        "The camera is the man's point of view. She is on her hands and knees on a white bed in pale blue panties, the grey city behind her through the window, looking up into the lens with a grin like she has been waiting all day for this.",
                        "Bold white letters burst across the bottom of the screen, talking straight to whoever is watching: \"you finally decided to find out what a real dick tastes like.\"",
                        "{i}Not me. It isn't talking to me. ...Then why did my stomach just go tight?{/i}",
                        "She takes him in slowly, cheeks hollowing, eyes never leaving the camera, one hand wrapped around the base, and [sam_nm]'s own hand has found her rhythm without asking him.",
                        "{i}Look at her. She isn't pretending. She looks like it's the best thing she has ever had in her mouth.{/i}",
                        "He is closer than he meant to be, much closer. Every slow pull of her lips has his hips tilting up off the couch, and she is nowhere near done.",
                    ],
                    "hold": [
                        "He squeezes the base of himself, hard, and his hand stops dead. On screen she keeps going without him, lips sliding, eyes shining, the caption still glowing over her.",
                        "{i}Not yet. Not yet. Don't you dare.{/i}",
                        "His breath shudders out through his teeth. He is throbbing in his fist, slick and aching, and the stopping is somehow worse than the end would have been. And better.",
                        "{i}Why does that feel so good? Why do I want to do it again?{/i}",
                    ],
                    "cum": [
                        "He lets go and gives her the rhythm back, and the end arrives fast. On screen she pulls back to the tip, tongue out, still looking up, and he comes thick and heavy, more than seems possible.",
                        "She takes all of it, lips sealed, throat working as she swallows every drop, and [sam_nm] groans into the quiet room, shaking, his free hand over his mouth.",
                    ],
                },
                {
                    "lead": [
                        "He drags the slider back to the start. Same clip, same grin, and this time he knows exactly what is coming. So does his whole body.",
                        "{i}Just once more. Just to see her swallow again. Then I'll let go.{/i}",
                    ],
                    "review": [
                        "The caption hits differently the second time. \"You finally decided to find out what a real dick tastes like.\" Finally. As if she knew. As if this was always going to happen.",
                        "{i}Finally. God, that word.{/i}",
                        "He is already leaking over his fist before she has even taken him in. She does it slowly, savouring it, and he stops watching the cock and starts watching her mouth: the stretch of her lips, the shine on her chin, the way her eyes flutter closed for a second as if it tastes of something.",
                        "{i}What does it feel like? The weight of it on your tongue? Being filled like that?{/i}",
                        "His free hand has drifted to his own lips. He did not decide that. His thumb is resting on his bottom lip, pressing, and he is breathing through his mouth.",
                        "{i}Take it. Take it all. Swallow it for me. ...For me? Who said for me?{/i}",
                        "He is trembling. Every nerve is lit, and the edge is a razor he is balancing on, wanting to fall.",
                    ],
                    "hold": [
                        "He rips his hand away and sets the phone face down on his chest, and the whole room swims. Her moans carry on in his headphones, muffled, wet, endless.",
                        "{i}Fuck. Fuck. I can't. I want to so badly.{/i}",
                        "His thighs are shaking. His lips are parted and wet, as if they are waiting for something, and the shame of noticing that does nothing but make him throb harder.",
                        "{i}One more. One more and I won't be able to stop. And I don't think I want to stop.{/i}",
                    ],
                    "cum": [
                        "He lets go. His hand is a blur, the caption burning behind his eyes, and he comes in long, hard pulses that have him arching off the couch, moaning into the quiet room.",
                        "He lies there wrecked and panting, and somewhere beneath the relief a small, honest voice says he should have waited. He should have waited for the last one.",
                    ],
                },
                {
                    "lead": [
                        "The third time he doesn't even pretend. He hits play with a shaking thumb, [sam_nm] flushed to the collarbones, thighs trembling, already past every rule he made for himself.",
                        "{i}I'm not stopping. I can't. Whatever this is, I'm doing it.{/i}",
                    ],
                    "review": [
                        "There she is again, on her hands and knees on the white bed, grinning at the lens. Now the caption does not feel like it is talking to a man. It feels like it is talking to him.",
                        "{i}\"You finally decided.\" Yes. Yes, I did. I want to know.{/i}",
                        "She takes him in again, deep and unhurried, and [sam_nm] is not watching the cock at all. He is watching her mouth, her throat, the tiny flutter of her eyelids, and he is aching to be the one kneeling there.",
                        "{i}I want to know what it tastes like. I want to feel it hit the back of my throat. I want to swallow it and have someone watch me do it.{/i}",
                        "His mouth is open. His lips are wet. His free hand is wrapped round his own throat, as if checking it is there, and the thought that he might be asked to take what she is taking turns his legs to water.",
                        "{i}I'm so close. Please. Please let me.{/i}",
                    ],
                    "forced": [
                        "He tries to hold. He actually tries, one hand clamped at the base, jaw locked, but his body has stopped taking orders. Two edges have wound him so tight that even the pause is not enough, and on screen she pulls back to the tip, tongue out, eyes up, and smiles.",
                        "{i}I can't hold it. I can't hold it any more, fuck, I can't, I can't, I can't...{/i}",
                        "He comes with a broken cry that does not sound like him, thick and heavy and endless, every pulse dragging a sound out of him. On the screen she takes everything, lips sealed, swallowing, and he swallows too, his own throat working in sympathy, his mouth moving around nothing as if he could taste it.",
                        "She opens her mouth to show him it is gone, smiles as if it was the most delicious thing she has ever tasted and licks her lips, and [sam_nm] collapses back, shaking all over, tears pricking his eyes, the caption still burning in his head.",
                        "{i}Oh god. Oh... What was that? I have never come like that. Never.{/i}",
                        "{i}Something just changed. I felt it go in. And I am not sure I want it back out.{/i}",
                    ],
                },
            ],
        },
    }
