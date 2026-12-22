##############################################################################
# example_someone_elses_phone.rpy - EXAMPLE 5: SOMEONE ELSE'S PHONE
# The guide: Someone_Elses_Phone_Writers_Guide.pdf
#
# Sam picks up Emma's phone and finds Clyde. What is on her phone is written in
# writer/cast/emma/emma_phone/phone_emma.rpy. Clyde's page is in
# writer/cast/clyde/clyde_phone/ig_clyde.rpy.
##############################################################################

label example_her_phone:
    call example_begin
    scene test_home
    show screen phone_homescreen
    $ wait(1)
    $ phone_think("<emma_nm>'s in the shower, and her phone's on the sofa. It keeps lighting up.")

    $ borrow_phone("emma")
    $ phone_think("Two minutes. I only want to see who it is.")
    $ unlock_phone("emma")

    # The player looks around. The hint box gives one step at a time.
    $ browse_phone("Put the phone down", hint=[
        hint_step("Open InstaGab.", screen="instagab_feed"),
        hint_step("Tap <clyde_nm>'s name to see who that is.", screen="instagab_profile", who="clyde"),
        hint_step("Tap the back arrow.", screen="instagab_feed"),
        hint_step("Tap the paper plane to see her private messages.", screen="instagab_messages"),
        hint_step("Open the messages from <clyde_nm>.", screen="instagab_dm_history", who="clyde"),
        hint_step("Read them, and look around for as long as you like."),
    ])

    # Always give the player their own phone back.
    $ put_phone_down()

    $ phone_think("Back where I found it. Face down, the way she left it.")
    $ pick = phone_choice([
        ("Ask her about it tonight", "ask"),
        ("Say nothing, for now", "quiet"),
    ], remember="example_clyde")
    if pick == "ask":
        $ phone_think("I'll ask. Calmly. Like a man who wasn't looking.")
    else:
        $ phone_think("If I tell her what I saw, I have to tell her how I saw it.")
    jump example_end
