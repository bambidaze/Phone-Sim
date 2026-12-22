##############################################################################
# names_table.rpy - THE NAMES TABLE (first name, nickname, surname, relationship)
#
# The game opens this table everywhere the player chooses the names. The writer's
# part (the relationships and the family words) is in writer/settings/names_table.rpy.
##############################################################################

init -14 python:
    std("relationships", {})                        # {"emma": "wife", ...}
    std("family_words", [                           # these take the player's surname
        "wife", "husband", "mother", "mum", "mom", "father", "dad", "sister", "brother",
        "son", "daughter", "stepmother", "stepmum", "stepmom", "stepfather", "stepdad",
        "stepsister", "stepbrother", "stepson", "stepdaughter", "aunt", "uncle", "cousin",
        "niece", "nephew", "grandmother", "grandfather",
    ])
    std("relationships_heading", "Relationship")
    std("relationships_max_length", 20)             # the most letters in a relationship
    std("what_they_call", [])                       # [("tom", "sam", ""), ...]
    std("what_they_call_words", "%s calls %s")      # the words beside each box


init 2 python:
    # emma_rel, tom_rel and so on start as the writer's words.
    def set_usual_relationships():
        for who, word in relationships.items():
            setattr(store, who + "_rel", word)
    set_usual_relationships()

    # ("tom", "sam", "boss") makes tom_calls_sam, starting as "boss". "" means the first name.
    def set_usual_calls():
        for line in what_they_call:
            if len(line) != 3:
                raise Exception("what_they_call: each line must look like (\"tom\", \"sam\", \"\"). This one is " + repr(line) + ".")
            for who in line[:2]:
                if find_cast(who) is None:
                    raise Exception("what_they_call: there is no character with the id '" + str(who) + "'.")
            setattr(store, line[0] + "_calls_" + line[1], line[2])
    set_usual_calls()

    # Fills in <tom_calls_sam>, then the name tokens (fill_names in names.rpy).
    fill_name_tokens = fill_names
    def fill_names(text):
        text = str(text)
        if "_calls_" in text:
            for who, whom, usual in what_they_call:
                tag = who + "_calls_" + whom
                text = text.replace("<" + tag + ">", getattr(store, tag) or getattr(store, whom + "_nm"))
            left = re.findall(r"<[A-Za-z0-9]+_calls_[A-Za-z0-9]+>", text)
            if left:
                raise Exception("The text has '" + left[0] + "', but there is no line for it in what_they_call (writer/settings/names_table.rpy).")
        return fill_name_tokens(text)

    # What stands beside a box: "Tom calls Sam", with the names as they are now.
    def calls_label(who, whom):
        return what_they_call_words % tuple(getattr(store, i + "_nm") or find_cast(i).name for i in (who, whom))

    # Is this person family now? (The word in their box, or the grey one if it is empty.)
    def is_family(who):
        word = getattr(store, who + "_rel", "") or relationships.get(who, "")
        return " ".join(word.lower().split()) in family_words

    # The surname somebody has now: the player's if they are family, somebody else's if
    # theirs is linked (surname_of= in writer_game_setup.rpy), or their own.
    def surname_now(who):
        c = find_cast(who)
        if who != player_id and is_family(who):
            return getattr(store, player_id + "_sn")
        if c.surname_of:
            return surname_now(c.surname_of)
        return getattr(store, who + "_sn")

    # One row of the table: the name boxes, with a locked surname for family, and the
    # relationship box.
    def table_cells(c):
        cells = name_cells(c)
        if c.surname_of or (c.ident != player_id and is_family(c.ident)):
            cells[2] = (None, surname_now(c.ident))
        cells.append((c.ident + "_rel", relationships[c.ident]) if c.ident in relationships else (None, c.role.lower()))
        return cells

    # When the table opens: a word nobody has changed shows in grey, ready to type over.
    def blank_relationships():
        for who, surname in store.own_surnames.items():
            setattr(store, who + "_sn", surname)
        for who, word in relationships.items():
            if getattr(store, who + "_rel") == word:
                setattr(store, who + "_rel", "")

    # When Save is pressed: tidies what was typed. An empty box gets its usual word back.
    def tidy_relationships():
        for who, word in relationships.items():
            typed = "".join(ch for ch in getattr(store, who + "_rel") if ch not in "[]{}<>")
            setattr(store, who + "_rel", " ".join(typed.split()) or word)
        for who, whom, usual in what_they_call:
            tag = who + "_calls_" + whom
            typed = "".join(ch for ch in getattr(store, tag) if ch not in "[]{}<>")
            setattr(store, tag, " ".join(typed.split()))
        # Everyone's own surname is kept, in case the player goes back to the table.
        store.own_surnames = dict((c.ident, getattr(store, c.ident + "_sn")) for c in cast)
        new = dict((c.ident, surname_now(c.ident)) for c in cast)
        for who, surname in new.items():
            setattr(store, who + "_sn", surname)
        refresh_full_names()

    # The game opens this table wherever it would have opened the plain names table.
    config.label_overrides["name_edit"] = "names_table_edit"

    # No hint box over the table (as on the plain names table).
    counters_table_hide_on.append("names_table")

default own_surnames = {}

label names_table_edit:
    $ blank_relationships()
    call screen names_table
    call screen name_confirm
    if not _return:
        jump names_table_edit
    return

screen names_table():
    modal True
    default editing = cast[0].ident + "_nm"
    $ col_w = [220, 220, 260, 300]
    $ row_h = 44
    add Solid(setup_backdrop_color)
    frame:
        align (0.5, 0.5)
        padding (60, 40)
        background setup_card_color
        vbox:
            spacing 14
            text chat_clean(names_title) size setup_title_size color setup_text_color
            text chat_clean(names_hint) size setup_small_size color setup_hint_color
            null height 4
            hbox:
                spacing 20
                for words, w in [(names_first_heading, col_w[0]), (names_nickname_heading, col_w[1]), (names_surname_heading, col_w[2]), (relationships_heading, col_w[3])]:
                    fixed:
                        xysize (w, 30)
                        text chat_clean(words) size setup_small_size color setup_hint_color
            # The "Tom calls Sam" boxes go under the names, two to a row.
            $ call_rows = [what_they_call[i:i + 2] for i in range(0, len(what_they_call), 2)]
            $ list_most = max(290, 600 - 58 * max(0, len(call_rows) - 2))
            $ list_h = min(len(cast) * (row_h + 14), list_most)
            viewport:
                xsize sum(col_w) + 90
                ysize list_h
                scrollbars ("vertical" if len(cast) * (row_h + 14) > list_most else None)
                mousewheel True
                vbox:
                    spacing 14
                    for c in cast:
                        hbox:
                            spacing 20
                            for i, (var, hint) in enumerate(table_cells(c)):
                                if var is None and hint:
                                    # Locked: this surname follows someone else's (or this person is family).
                                    frame:
                                        xysize (col_w[i], row_h)
                                        background setup_box_locked_color
                                        padding (12, 0)
                                        text chat_clean(hint) yalign 0.5 size names_box_text_size color setup_locked_text_color
                                elif var is None:
                                    null width col_w[i] height row_h
                                elif editing == var:
                                    frame:
                                        xysize (col_w[i], row_h)
                                        background setup_box_editing_color
                                        padding (12, 0)
                                        input value VariableInputValue(var) length (relationships_max_length if i == 3 else name_max_length) yalign 0.5 size names_box_text_size color setup_text_color
                                else:
                                    $ shown = getattr(store, var)
                                    button:
                                        xysize (col_w[i], row_h)
                                        background setup_box_color
                                        hover_background setup_box_hover_color
                                        padding (12, 0)
                                        action SetScreenVariable("editing", var)
                                        text chat_clean(shown or hint) yalign 0.5 size names_box_text_size color (setup_text_color if shown else setup_empty_text_color)
            for row in call_rows:
                hbox:
                    spacing 20
                    for who, whom, usual in row:
                        $ var = who + "_calls_" + whom
                        $ shown = getattr(store, var)
                        fixed:
                            xysize (col_w[0], row_h)
                            text chat_clean(calls_label(who, whom)) yalign 0.5 size setup_small_size color setup_hint_color
                        if editing == var:
                            frame:
                                xysize (260, row_h)
                                background setup_box_editing_color
                                padding (12, 0)
                                input value VariableInputValue(var) length relationships_max_length yalign 0.5 size names_box_text_size color setup_text_color
                        else:
                            button:
                                xysize (260, row_h)
                                background setup_box_color
                                hover_background setup_box_hover_color
                                padding (12, 0)
                                action SetScreenVariable("editing", var)
                                text chat_clean(shown or getattr(store, whom + "_nm") or find_cast(whom).name) yalign 0.5 size names_box_text_size color (setup_text_color if shown else setup_empty_text_color)
            null height 10
            textbutton chat_clean(names_save_text):
                xalign 0.5
                text_size names_save_size
                text_color setup_text_color
                text_hover_color setup_hover_color
                action [Function(apply_names), Function(tidy_relationships), Return(True)]
