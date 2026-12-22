##############################################################################
# names.rpy - EVERYONE'S NAMES, AND THE SCREENS WHERE THE PLAYER CHOOSES THEM
#
# ENGINE FILE: don't edit. An engine update replaces the whole engine folder.
# Settings: writer/settings/ (yours) and engine/phone/settings/ (standard values).
# (engine)
#
# A writer never needs to open this file. To add a character, add one line to
# writer_game_setup.rpy (section CHARACTERS).
#
# What the player sees at the start of the game:
#   1. A welcome, and "Would you like to change the default names?"
#   2. No: the game starts with the default names.
#   3. Yes: the names screen. Save asks "Are you sure?". No goes back to the
#      names screen, with what was typed still there. Yes starts the game.
# Names are tidied as they are saved: only letters, spaces, hyphens and
# apostrophes are kept, each part starts with a capital, and an empty box
# keeps the default.
#
# For every character (for example the id "emma") the game keeps:
#   emma_nm      first name           emma_nk    nickname (or first name if none)
#   emma_sn      surname              emma_full  first name and surname
#   emma_has_nk  True if the player gave a nickname
# Story text uses them as [emma_nm]; chat text as <emma_nm>.
#
# Where its settings are: writer_game_setup.rpy (CHARACTERS, and WELCOME AND
# NAMES for the words, colours and sizes of these screens).
##############################################################################

init -2 python:

    # The list of characters. It is filled in by the character(...) lines in
    # writer_game_setup.rpy.
    cast = []

    class CastMember(object):
        def __init__(self, ident, name, nickname, surname, surname_of, role):
            self.ident = ident
            self.name = name
            self.nickname = nickname
            self.surname = surname
            self.surname_of = surname_of
            self.role = role

    # One line in the CHARACTERS section of writer_game_setup.rpy, with
    # plain-English errors for the usual mistakes.
    def character(ident, name="", nickname="", surname=None, surname_of=None, role=""):
        if not ident or not isinstance(ident, str):
            raise Exception("character(): every character needs an id in quotes, like character(\"emma\", name=\"Emma\").")
        for c in cast:
            if c.ident == ident:
                raise Exception("character(): two characters have the id '" + ident + "'. Each id must be different.")
        if not name:
            raise Exception("character('" + ident + "'): it needs name=\"...\", the default first name.")
        if surname and surname_of:
            raise Exception("character('" + ident + "'): use surname=... OR surname_of=..., not both.")
        cast.append(CastMember(ident, name, nickname, surname, surname_of, role or ident))

init 1 python:
    import re

    def find_cast(ident):
        for c in cast:
            if c.ident == ident:
                return c
        return None

    # Checks the surname_of links, with plain-English errors.
    def check_cast():
        for c in cast:
            if c.surname_of:
                src = find_cast(c.surname_of)
                if src is None:
                    raise Exception("character('" + c.ident + "') says surname_of='" + c.surname_of + "', but there is no character with the id '" + c.surname_of + "'.")
                if src.surname_of:
                    raise Exception("character('" + c.ident + "') copies the surname of '" + src.ident + "', but '" + src.ident + "' copies one too. Point it at the person who has surname=...")
                if src.surname is None:
                    raise Exception("character('" + c.ident + "') copies the surname of '" + src.ident + "', but '" + src.ident + "' has no surname=...")

    # Cleans one typed name:
    #   - keeps only letters, spaces, hyphens and apostrophes
    #     (this removes [ ] { } and text tags, numbers and symbols)
    #   - trims and tidies spaces
    #   - makes the first letter of each part a capital, and leaves the rest
    #     as typed ("mary-jane o'reilly" becomes "Mary-Jane O'Reilly")
    #   - cuts the name to name_max_length
    #   - if nothing is left, uses the default
    def clean_name(text, default):
        kept = "".join([ch for ch in str(text) if ch.isalpha() or ch in " -'\u2019"])
        kept = " ".join(kept.split())
        out = ""
        new_part = True
        for ch in kept:
            if new_part:
                out += ch.upper()
            else:
                out += ch
            new_part = ch in " -'\u2019"
        out = out[:name_max_length].strip(" -'\u2019")
        if not out:
            return default
        return out

    # Builds the full name (first name and surname) for everyone.
    def refresh_full_names():
        for c in cast:
            nm = getattr(store, c.ident + "_nm")
            sn = getattr(store, c.ident + "_sn")
            if sn:
                setattr(store, c.ident + "_full", nm + " " + sn)
            else:
                setattr(store, c.ident + "_full", nm)

    # Changes a character's first name and/or nickname DURING the story (the same tidying
    # as the names screen). The tokens in chat text (<sam_nm>, <sam_nk>, <sam_full>) and
    # the names the phone shows change from that moment on.
    #     $ rename_character("sam", nickname="Samantha")
    #     $ rename_character("sam", name="Samantha", nickname="Sammi")
    # nickname="" takes the nickname away (the first name is shown instead).
    def rename_character(who, name=None, nickname=None):
        c = find_cast(who)
        if c is None:
            raise Exception("rename_character: there is no character with the id '" + str(who) + "'.")
        if name is not None:
            setattr(store, c.ident + "_nm", clean_name(name, getattr(store, c.ident + "_nm")))
        if nickname is not None:
            nk = clean_name(nickname, "")
            setattr(store, c.ident + "_has_nk", bool(nk))
            setattr(store, c.ident + "_nk", nk or getattr(store, c.ident + "_nm"))
        elif not getattr(store, c.ident + "_has_nk"):
            setattr(store, c.ident + "_nk", getattr(store, c.ident + "_nm"))
        for other in cast:
            if other.surname_of == c.ident:
                setattr(store, other.ident + "_sn", getattr(store, c.ident + "_sn"))
        refresh_full_names()

    # Cleans everything the player typed. Runs when Save is pressed.
    def apply_names():
        for c in cast:
            nm = clean_name(getattr(store, c.ident + "_nm"), c.name)
            nk = clean_name(getattr(store, c.ident + "_nk"), "")
            setattr(store, c.ident + "_nm", nm)
            setattr(store, c.ident + "_has_nk", bool(nk))
            setattr(store, c.ident + "_nk", nk or nm)
            if c.surname is not None:
                setattr(store, c.ident + "_sn", clean_name(getattr(store, c.ident + "_sn"), c.surname))
        for c in cast:
            if c.surname_of:
                setattr(store, c.ident + "_sn", getattr(store, c.surname_of + "_sn"))
        refresh_full_names()

    # Fills in the name tokens in a chat line:
    #   <emma_nm> first name   <emma_nk> nickname   <emma_sn> surname
    #   <emma_full> first name and surname
    # A token with an id that doesn't exist gives a plain-English error.
    def fill_names(text):
        text = str(text)
        if "<" not in text:
            return text
        for c in cast:
            text = text.replace("<" + c.ident + "_nm>", getattr(store, c.ident + "_nm"))
            text = text.replace("<" + c.ident + "_nk>", getattr(store, c.ident + "_nk"))
            text = text.replace("<" + c.ident + "_sn>", getattr(store, c.ident + "_sn"))
            text = text.replace("<" + c.ident + "_full>", getattr(store, c.ident + "_full"))
        left = re.findall(r"<[A-Za-z0-9]+_(?:nm|nk|sn|full)>", text)
        if left:
            ids = ", ".join([c.ident for c in cast])
            raise Exception("The chat text has '" + left[0] + "', but there is no character with that id. The ids are: " + ids + ".")
        return text

    # The name shown above a bubble in a group chat. If the writer gives a
    # character id like "alex", it is the player's chosen first name.
    # Anything else (like "Boss") is shown as written.
    def speaker_name(who):
        c = find_cast(who)
        if c is None:
            return who
        return getattr(store, c.ident + "_nm")

    # The three boxes on one row of the setup screen:
    # (variable, grey hint shown when the box is empty).
    # A variable of None means "not typeable": the surname copied from someone
    # else (shown in a locked box), or no surname at all (hint is "").
    def name_cells(c):
        if c.surname_of:
            last = (None, getattr(store, c.surname_of + "_sn"))
        elif c.surname is not None:
            last = (c.ident + "_sn", c.surname)
        else:
            last = (None, "")
        return [(c.ident + "_nm", c.name), (c.ident + "_nk", "none"), last]

    check_cast()

    # Starting values: the defaults. (The player's choices replace them.)
    for c in cast:
        setattr(store, c.ident + "_nm", c.name)
        setattr(store, c.ident + "_nk", c.nickname)
        setattr(store, c.ident + "_has_nk", bool(c.nickname))
        setattr(store, c.ident + "_sn", c.surname or "")
    for c in cast:
        if c.surname_of:
            setattr(store, c.ident + "_sn", getattr(store, c.surname_of + "_sn"))
    refresh_full_names()

    # Each character's avatar picture, found in avatar_folder (set in
    # writer_game_setup.rpy): <avatar_folder>/<id>/<id>_phone/<id>_avatar.png
    for c in cast:
        renpy.image(c.ident + "_avatar", contact_avatar(c.ident))

# The welcome screen: a welcome, and "Would you like to change the default
# names?". Yes returns True, No returns False.
screen name_welcome():
    modal True
    add Solid(setup_backdrop_color)
    frame:
        align (0.5, 0.5)
        padding (60, 40)
        background setup_card_color
        vbox:
            spacing 24
            xalign 0.5
            text chat_clean(welcome_text % welcome_game_name) size setup_title_size color setup_text_color xalign 0.5
            text chat_clean(welcome_question) size welcome_question_size color setup_hint_color xalign 0.5
            hbox:
                xalign 0.5
                spacing 60
                textbutton chat_clean(welcome_yes_text):
                    text_size setup_button_size
                    text_color setup_text_color
                    text_hover_color setup_hover_color
                    action Return(True)
                textbutton chat_clean(welcome_no_text):
                    text_size setup_button_size
                    text_color setup_text_color
                    text_hover_color setup_hover_color
                    action Return(False)

# The "are you sure?" check after Save. Yes returns True, No returns False.
screen name_confirm():
    modal True
    add Solid(setup_backdrop_color)
    frame:
        align (0.5, 0.5)
        padding (60, 40)
        background setup_card_color
        vbox:
            spacing 24
            xalign 0.5
            text chat_clean(names_confirm_text) size names_confirm_size color setup_text_color xalign 0.5
            hbox:
                xalign 0.5
                spacing 60
                textbutton chat_clean(names_confirm_yes):
                    text_size setup_button_size
                    text_color setup_text_color
                    text_hover_color setup_hover_color
                    action Return(True)
                textbutton chat_clean(names_confirm_no):
                    text_size setup_button_size
                    text_color setup_text_color
                    text_hover_color setup_hover_color
                    action Return(False)

# The setup screen. Click a box to type in it. Only one box is active at a
# time (the lighter one); the others show their text.
# Every column has a fixed width, so headers, boxes and descriptions line up.
screen name_setup():
    modal True
    default editing = cast[0].ident + "_nm"
    $ col_w = [220, 220, 260]
    $ who_w = 420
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
            null height 8
            hbox:
                spacing 20
                fixed:
                    xsize col_w[0]
                    ysize 30
                    text chat_clean(names_first_heading) size setup_small_size color setup_hint_color
                fixed:
                    xsize col_w[1]
                    ysize 30
                    text chat_clean(names_nickname_heading) size setup_small_size color setup_hint_color
                fixed:
                    xsize col_w[2]
                    ysize 30
                    text chat_clean(names_surname_heading) size setup_small_size color setup_hint_color
                fixed:
                    xsize who_w
                    ysize 30
                    text chat_clean(names_who_heading) size setup_small_size color setup_hint_color
            # The list of people scrolls when it is taller than the screen (a long cast).
            # It is as tall as the rows need, up to list_max_h pixels, then it scrolls.
            $ list_max_h = 600
            $ list_h = min(len(cast) * (row_h + 14), list_max_h)
            $ list_w = sum(col_w) + who_w + 60
            viewport:
                xsize list_w + 30
                ysize list_h
                scrollbars "vertical"
                mousewheel True
                draggable True
                vbox:
                    spacing 14
                    for c in cast:
                        hbox:
                            spacing 20
                            for i, cell in enumerate(name_cells(c)):
                                $ var = cell[0]
                                $ hint = cell[1]
                                if var is None:
                                    if hint:
                                        # Locked box: the surname is copied from someone else.
                                        frame:
                                            xsize col_w[i]
                                            ysize row_h
                                            background setup_box_locked_color
                                            padding (12, 0)
                                            text chat_clean(hint) yalign 0.5 size names_box_text_size color setup_locked_text_color
                                    else:
                                        null width col_w[i] height row_h
                                elif editing == var:
                                    frame:
                                        xsize col_w[i]
                                        ysize row_h
                                        background setup_box_editing_color
                                        padding (12, 0)
                                        input value VariableInputValue(var) length name_max_length yalign 0.5 size names_box_text_size color setup_text_color
                                else:
                                    $ shown = getattr(store, var)
                                    button:
                                        xsize col_w[i]
                                        ysize row_h
                                        background setup_box_color
                                        hover_background setup_box_hover_color
                                        padding (12, 0)
                                        action SetScreenVariable("editing", var)
                                        if shown:
                                            text chat_clean(shown) yalign 0.5 size names_box_text_size color setup_text_color
                                        else:
                                            text chat_clean(hint) yalign 0.5 size names_box_text_size color setup_empty_text_color
                            fixed:
                                xsize who_w
                                ysize row_h
                                text chat_clean(c.role) yalign 0.5 size setup_small_size color setup_hint_color
            null height 16
            textbutton chat_clean(names_save_text):
                xalign 0.5
                text_size names_save_size
                text_color setup_text_color
                text_hover_color setup_hover_color
                action [Function(apply_names), Return(True)]

# The start of the game, in order:
#   1. Welcome: "Would you like to change the default names?"
#   2. No: done. The default names stay.
#   3. Yes: name_edit (below).
# With  define ask_names_at_start = False  nothing is asked: the default names stay.
label name_setup:
    if not ask_names_at_start:
        return
    call screen name_welcome
    if _return:
        jump name_edit
    return

# The names screen, then "are you sure?". No goes back to the names screen,
# with whatever was typed still in the boxes. Yes finishes.
label name_edit:
    call screen name_setup
    call screen name_confirm
    if not _return:
        jump name_edit
    return