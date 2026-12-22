##############################################################################
# writer_game_setup.rpy - WHO IS IN THE GAME, AND WHEN IT STARTS
#
# This is the first file to open when you start a new game. It holds:
#   ROLLBACK              whether the player can go back in time
#   START DATE AND TIME   the date and time on the phone when the game begins
#   CHARACTERS            everyone in the story, their default names, and who
#                         the player is
#   CONTACTS              who can message the phone, and in what order
#   WELCOME AND NAMES     the screens at the very start, where the player
#                         chooses everyone's names
#
# The other settings files:
#   writer_pictures_and_videos.rpy   every picture and video the story uses
#   phone.rpy                        the phone's words, sounds, wallpapers and timings
#   tablet.rpy                       the tablet's words, wallpaper and timings
#   advanced.rpy                     your changes to the engine's standard look
#                                    (sizes, colours, positions, fonts)
# The standard values of every phone and tablet setting are in the engine
# (engine/phone/settings/ and engine/tablet/settings/). Don't edit those:
# copy a line into advanced.rpy instead (it explains how).
#
# Change a value, save, and run the game. Every setting here can be changed
# safely: none of them is engine code.
##############################################################################


##############################################################################
# ROLLBACK
# Rollback lets the player go back in time with the mouse wheel or Page Up.
# On the phone it can put the clock, battery and chat history out of step with
# the story, so it is OFF. If your game has long face-to-face scenes and you
# want players to be able to go back, set it to True and test the phone parts
# carefully.
##############################################################################

define config.rollback_enabled = False    # True: players can roll back


##############################################################################
# START DATE AND TIME
# The date and time on the phone when a new game begins. Saved games keep their
# own date and time.
# In the story, never type a calendar date: move the clock with time_lapse,
# time_lapse_by and time_lapse_next_day, so the story still works if you change
# the start date here.
##############################################################################

define start_hour   = 7
define start_minute = 30
define start_day    = 4
define start_month  = 1
define start_year   = 2026


##############################################################################
# CHARACTERS
# One line per character. To add someone, copy a line and change it.
#
#   "emma"            The hidden id. The player never sees it, and it never
#                     changes. It is how you name this person everywhere in the
#                     story, and their avatar picture is named after it:
#                     game/writer/cast/emma/emma_avatar.png
#   name=             The default first name.
#   nickname=         The default nickname. Leave it out for no nickname.
#   surname=          The default surname.
#   surname_of="sam"  Use Sam's surname, whatever the player types for him.
#                     (Use this instead of surname=.)
#   role=             Who this person is. (The relationships the player can change
#                     are in names_table.rpy.)
#
# At the start of the game the player can change every name, nickname and
# surname. A first name or surname box left blank keeps the default. A
# nickname box left blank means no nickname (the nickname is then the same as
# the first name).
#
# THE NAMES, FOR THE ID "emma":
#   first name   nickname (or first name)   surname   first name + surname
#   emma_nm      emma_nk                    emma_sn   emma_full
#
# In story text (the lines you write in quotes) use square brackets:
#   "[emma_nm] smiles."
# In chat lines (them, me, person, think, notice) use angle brackets:
#   them("Hey <sam_nk>, are you coming?")
##############################################################################

init python:
    character("sam",     name="Sam",     nickname="Sammy",   surname="Sharpe",    role="You")
    character("emma",    name="Emma",    nickname="Babe",    surname_of="sam",    role="Your wife")
    character("tom",     name="Tom",     nickname="Tommy",   surname="Hayward",   role="Family friend, 21, uses the guest house")
    character("cindy",   name="Cindy",   nickname="Cinders", surname="McMath",    role="Tom's girlfriend, 21")
    character("tammy",   name="Tammy",   nickname="Timtam",  surname="Simbolon",  role="Emma's business partner")
    character("alex",    name="Alex",    nickname="AL",      surname="Campbell",  role="Your friend and colleague")
    character("barbara", name="Barbara", nickname="Babs",    surname_of="alex",   role="Alex's wife")
    character("megan",   name="Megan",   nickname="Red",     surname="O'Reilly",  role="The new hire at your work")
    character("clyde",   name="Clyde",                       surname="Mercer",    role="A man Emma follows on InstaGab")

define name_max_length = 15    # the most letters allowed in one name, nickname or surname

# Which character is the player. Their messages sit on the right of a chat, in
# green, and the chat waits for a click before each one.
define player_id = "sam"


##############################################################################
# CONTACTS
# Everyone who can message the phone, in the order they appear in the
# Messages list. One line each:  ("id", None)  or  ("id", "Fixed name")
#
#   "emma"         The hidden id. For a person, it must be the id of a
#                  character in CHARACTERS above.
#   None           The phone shows the name the player chose for that
#                  character (first name or nickname: the player picks the
#                  first time that person messages).
#   "Office Talk"  A fixed name, for things that are not a person, like a
#                  group chat.
#
# A contact only appears in the Messages list once they have sent something.
# The id is also what you write in the story:  new_message("emma", ...)
# and at the top of a chat:  $ current_contact = "emma"
##############################################################################

define message_contacts = [
    ("office", "Office Talk"),
    ("alex", None),
    ("emma", None),
    ("tammy", None),
    ("megan", None),
    ("tom", None),
]

# The folder that holds everyone's own folder (writer/cast/<id>/), with their avatar picture inside. Each picture is named after
# the person's id: emma_avatar.png, alex_avatar.png and so on. The phone and
# InstaGab both find them here.
define avatar_folder = "writer/cast"


##############################################################################
# WELCOME AND NAMES
# What the player sees at the very start, in this order:
#   1. the welcome, and "Would you like to change the default names?"
#   2. Yes: the names screen, then "Are you sure the names are all correct?"
# Later, the first time each person with a nickname messages the phone, the
# player is asked once whether to show their first name or their nickname.
##############################################################################

# ----- the welcome -----
define welcome_game_name = "Phone Sim"             # the name of your game (%s in welcome_text)
define welcome_text      = "Welcome to %s"
define welcome_question  = "Would you like to change the default names?"
define welcome_yes_text  = "Yes"
define welcome_no_text   = "No"

# ----- the names screen -----
define names_title       = "Choose the names"
define names_hint        = "Click a box to type in it. Clear a nickname box for no nickname. Press Save when you are happy."
define names_save_text   = "Save"
define names_first_heading    = "First name"    # the column headings
define names_nickname_heading = "Nickname"
define names_surname_heading  = "Surname"
define names_who_heading      = "Who"

# ----- "are you sure?" after Save -----
define names_confirm_text = "Are you sure the names are all correct?"
define names_confirm_yes  = "Yes"
define names_confirm_no   = "No, let me edit"

# ----- first name or nickname (asked once per person, on the phone) -----
define contact_choice_title = "How should this contact show on the phone?"
define contact_choice_hint  = "First name or nickname. You can't change this later."

# ----- the look of all these screens -----
define setup_backdrop_color    = "#00000033"    # the whole game screen behind the card
define contact_choice_backdrop_color = "#000000cc"   # behind the first name or nickname question (see-through, so the phone shows)
define setup_card_color        = "#1b222a"      # the card in the middle
define setup_text_color        = "#ffffff"      # titles, buttons and typed names
define setup_hint_color        = "#c5ccd3"      # the question, the hints, the column headings and the "Who" words
define setup_hover_color       = "#25D366"      # a button when the mouse is over it
define setup_box_color         = "#2a343f"      # a name box
define setup_box_hover_color   = "#33414f"      # a name box when the mouse is over it
define setup_box_editing_color = "#3d4c5c"      # the box being typed in
define setup_box_locked_color  = "#222a32"      # a surname box that copies someone else's surname
define setup_locked_text_color = "#8696a0"      # the words in that locked box
define setup_empty_text_color  = "#6b7783"      # the grey hint in an empty box ("none")

define setup_title_size        = 40    # "Welcome to ..." and "Choose the names"
define welcome_question_size   = 26    # "Would you like to change the default names?"
define setup_button_size       = 34    # Yes and No on the welcome and "are you sure?" screens
define names_confirm_size      = 34    # "Are you sure the names are all correct?"
define setup_small_size        = 22    # hints, column headings, the "Who" words
define names_box_text_size     = 24    # the names in the boxes
define names_save_size         = 30    # the Save button
define contact_choice_title_size  = 32    # "How should this contact show on the phone?"
define contact_choice_button_size = 36    # the two name buttons
