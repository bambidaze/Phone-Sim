##############################################################################
# example_clock_and_battery.rpy - EXAMPLE 7: THE CLOCK, DAY CARDS AND THE BATTERY
# The guide: Building_a_Day_Writers_Guide.pdf
#
# The battery goes down 1% every 12 minutes by itself. Nothing here tells it to.
##############################################################################

label example_clock:
    call example_begin
    scene test_home
    show screen phone_lock
    $ day_card(fade=False)
    $ alarm("Shut up, I'm awake. I'm awake!")

    # Forward one hour, then to a time.
    hide screen phone_lock
    show screen phone_homescreen
    $ time_lapse_by(60)
    $ phone_think("An hour gone already, and the battery's down 5%.")

    scene test_office
    $ time_lapse(hour=12, minute=30, day=game_day, month=game_month)
    $ day_card("lu")
    $ phone_think("Half past twelve. Lunch, at last.")

    # A nearly empty battery. At 3% Sam thinks about the charger, and it charges
    # during the next jump.
    $ set_battery(8)
    $ phone_think("8%? I charged this last night!")
    $ time_lapse_by(60)
    $ time_lapse_by(30)

    scene test_home
    $ time_lapse(hour=21, minute=0, day=game_day, month=game_month)
    $ day_card()
    $ phone_think("Home, fed, and fully charged.")

    # The next day. The battery starts it full.
    hide screen phone_homescreen
    show screen phone_lock
    $ time_lapse_day(2, 7, 0)
    $ day_card(words="The next morning", fade=False)
    $ phone_think("A new day, and 100% on the battery.")
    jump example_end
