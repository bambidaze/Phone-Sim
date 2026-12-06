##############################################################################
# ig_sam.rpy - SAM'S INSTAGAB PAGE
#
# One file per person on InstaGab, named after their character id. The game
# finds it by itself. What each line means is in ig_template.rpy (this folder).
# Names: never type a name. Use the tokens (<sam_nm>, <tammy_nk>...).
##############################################################################

init 1 python:

    ig_page("sam",
        bio       = "Husband. Dad. Coffee first, questions later.",
        followers = 64,
        following = 91,

        # Who he follows at the start: his Following list, and whose posts are
        # in his feed (the newest post comes first;
        # posts there from the start keep the order of this list). Megan's post
        # is on her own page, but not in his feed yet.
        follows   = ["emma", "tammy"],

        # His pictures, newest first. A plain number is an empty placeholder tile.
        posts = [
            # His abs picture: the one he later sends Bethany, and the one Megan likes on Day 2.
            {"name": "sam_abs", "image": "sam_1", "caption": "Six months of 6am alarms. Worth it.",
             "likes": 38, "time": "2 weeks ago", "liked_by": ["emma"]},
            2, 3, 4, 5, 6,
        ],

        # Extra rows on his InstaGab messages page (shown, not opened). A DM the
        # story sends, and every DM chat already played, add themselves. A row:
        #     {"id": "emma", "text": "Love you x", "time": "9:14", "unread": True},
        inbox = [
        ],
    )
