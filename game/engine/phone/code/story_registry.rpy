##############################################################################
# story_registry.rpy - DROP-IN STORIES (engine)
#
# ENGINE FILE: don't edit. An engine update replaces the whole engine folder.
# Settings: writer/settings/ (yours) and engine/phone/settings/ (standard values).
#
# A writer never needs to open this file. It lets a whole story live in ITS OWN
# FOLDER (for example game/writer/story/holiday/) and be added to the game, or lifted
# out again, without editing any other file.
#
# WHAT A DROP-IN STORY DOES, from its own file, inside  init 1 python:
#     register_story("holiday", "holiday_week1", "The holiday week")
#         "holiday"       a short id for the story
#         "holiday_week1" the label where it starts
#         "The ..."       its name, for error messages (optional)
#         autostart=True the story plays by itself, after the last written day of the
#                        main game, in the order the stories were registered.
#                        Leave it out (False) and the story only plays when something
#                        sends the game to it:   $ start_story("holiday")
#                        or the console:         jump holiday_week1
#     add_contact("holiday_friend", "Chloe")   a new contact for the Messages list
#                                              (a name in quotes, or None for a character)
#     register_video("clip_1", "the file", "its thumbnail", 12.5)
#                                              a video's short name, as in video_clips
#     register_big_picture("pic_1", "the big file")
#                                              a big picture, as in big_pictures
#     (A picture short name is just  image name = "file"  in the story's own file.)
#
# THE LAST LABEL OF A STORY ends with   jump story_next_or_end
#     which marks the story as played and goes on to the next autostart story, or to
#     the end card if there is none.
#
# Use  init 1 python  for these lines, so the game's own lists exist first. To remove
# a story, delete its folder: nothing else needs to change.
##############################################################################

# Which stories have finished, and which one is playing now. Both are saved.
default stories_played = []
default story_current = None

init python:

    # The registered stories, in order. One dictionary each.
    story_registry = []

    def register_story(story_id, start_label, title="", autostart=False):
        if not story_id or not isinstance(story_id, str):
            raise Exception("register_story(): the first thing must be a short id in quotes, like register_story(\"sibs\", \"sibs_week1\").")
        if not start_label or not isinstance(start_label, str):
            raise Exception("register_story('" + str(story_id) + "'): the second thing must be the label where the story starts, in quotes.")
        for entry in story_registry:
            if entry["id"] == story_id:
                raise Exception("register_story(): two stories have the id '" + story_id + "'. Each id must be different.")
        story_registry.append({"id": story_id, "label": start_label, "title": title or story_id, "autostart": bool(autostart)})

    # Sends the game to a registered story:   $ start_story("holiday")
    def start_story(story_id):
        for entry in story_registry:
            if entry["id"] == story_id:
                store.story_current = story_id
                renpy.jump(entry["label"])
        names = ", ".join([e["id"] for e in story_registry]) or "none yet"
        raise Exception("start_story(): there is no story called '" + str(story_id) + "'. The registered stories are: " + names + ".")

    # Checks every start label once, when the game starts, with a plain-English error.
    def check_stories():
        for entry in story_registry:
            if not renpy.has_label(entry["label"]):
                raise Exception("register_story('" + entry["id"] + "'): there is no label called '" + entry["label"] + "'. Check the spelling, or add  label " + entry["label"] + ":  to the story.")

    # A new contact in the Messages list, added from a story's own file.
    # fixed_name is the name shown (like "Office Talk"), or None for a character.
    def add_contact(cid, fixed_name=None):
        if not cid or not isinstance(cid, str):
            raise Exception("add_contact(): the first thing must be the contact's id in quotes, like add_contact(\"chloe\", \"Chloe\").")
        for c in message_contacts:
            if c[0] == cid:
                return
        message_contacts.append((cid, fixed_name))

    # A video's short name, added from a story's own file (same as a line in video_clips).
    def register_video(name, file, thumb=None, length=None):
        video_clips[name] = (file, thumb, length)

    # A big picture, added from a story's own file (same as a line in big_pictures).
    def register_big_picture(name, file):
        big_pictures[name] = file

init 2 python:
    check_stories()


# The end of a story, and of the main game's last written day: marks the story that
# just finished, then starts the next autostart story or shows the end card.
label story_next_or_end:
    python:
        if story_current and story_current not in stories_played:
            stories_played.append(story_current)
        story_pick = None
        for entry in story_registry:
            if entry["autostart"] and entry["id"] not in stories_played:
                story_pick = entry
                break
    if story_pick:
        $ story_current = story_pick["id"]
        $ renpy.jump(story_pick["label"])
    jump end_of_content
