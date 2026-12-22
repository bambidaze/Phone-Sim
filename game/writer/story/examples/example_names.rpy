##############################################################################
# example_names.rpy - EXAMPLE 9: NAMES
#
# The player chooses everyone's first name, nickname, surname and relationship, and the
# story uses them. The default names are in writer/settings/writer_game_setup.rpy
# (CHARACTERS). The relationships are in writer/settings/names_table.rpy.
#
# In a real game you don't need these lines. These two settings do it for you:
#   define ask_names_at_start = True      asks about the names when a new game starts
#   define ask_name_or_nickname = True    asks once per person, when they first message
# Both are off (False) in example_instagab.rpy, so the other examples start quickly.
#
# IN A CHAT, never type a name. Type a tag, and the player's own choice shows:
#   <emma_nm>   first name          <emma_nk>     nickname
#   <emma_sn>   surname             <emma_full>   first name and surname
##############################################################################

label example_names:
    call example_begin
    scene test_office

    # The names screen, then "Are you sure?".
    hide screen example_back_button
    call name_edit
    show screen example_back_button

    # Emma's first message: the game asks how to show her on the phone.
    $ ask_name_or_nickname = True
    show screen phone_homescreen
    $ wait(1)
    $ new_message("emma", "example_names_emma")

label example_names_emma:
    $ current_contact = "emma"
    $ current_status = "online"

    # The last line depends on the relationship the player chose.
    if emma_rel == "wife":
        $ last_line = "Mrs <emma_full>. I still like how that sounds. :heart_eyes:"
    else:
        $ last_line = "Quite right too. Have a good day, and don't forget your lunch. :laughing:"

    $ play_chat([
        them("Good morning, Mr <sam_sn>. Or should I say <sam_nk>?"),
        me("<sam_nk>'s fine, <emma_nk>. Only my bank calls me Mr <sam_sn>."),
        them(last_line),
    ])
    $ phone_think("That's <emma_nm>, my " + emma_rel + ". Always cheerful in the morning.")
    jump example_end
