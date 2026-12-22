##############################################################################
# relief.rpy - THE RELIEF SCENE'S MACHINERY (engine)
#
# ENGINE FILE: don't edit. An engine update replaces the whole engine folder.
# Settings: writer/settings/writer_relief.rpy.
#
# A writer never needs to open this file. The words, the options, the variants and
# the video lines are in writer/story/days/ (relief.rpy, relief_variants.rpy,
# relief_video_lines.rpy). The switches are in writer/settings/writer_relief.rpy.
#
# What it holds: the check (relief_check_sam), the menus, the video player on the
# sideways phone, the edging rounds, the cards and pills on screen, and the hookup
# of each option's video.
##############################################################################

# Standard values. The writer's relief story (writer/story/days/relief.rpy) replaces them.
init -1 python:
    relief_options = []
    relief_video_lines = {}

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
