##############################################################################
# writer_pictures_and_videos.rpy - EVERY PICTURE AND VIDEO THE STORY USES
#
# This is the list you add to as you write. Each picture and video gets a short
# name here, and the story only ever uses that short name, never a file path.
# To swap a picture or video for another, change the file here: nothing in the
# story needs to change.
#
# Wallpapers made from these pictures are listed in core_phone.rpy (section
# WALLPAPERS).
##############################################################################


##############################################################################
# PICTURES
# One line each:  image short_name = "the file"
# Keep the pictures in a folder for each day, with a folder for each person
# inside it. Name the person folders however you like: the game only uses the
# paths written here.
#   game/writer/media/day_1/wife/
#   game/writer/media/day_1/megan/
#   game/writer/media/day_2/wife/   ... and so on
#
# In a chat:          them_pic("wife_1", "Come and get me."),
# In an InstaGab post: {"image": "wife_1", "caption": "breakfast in bed"}
##############################################################################

# ----- Day 1 -----
image wife_1  = "writer/media/day_1/wife/wife_1.png"
image megan_1 = "writer/media/day_1/megan/megan_1.png"

# Emma's three outfits, 2pm (emma_chat_day1_outfit)
image emma_outfit_1 = "writer/media/day_1/wife/wife_c_1.jpg"
image emma_outfit_2 = "writer/media/day_1/wife/wife_c_2.jpg"
image emma_outfit_3 = "writer/media/day_1/wife/wife_c_3.jpg"

# Emma's Christmas lingerie, sent to Sam on 30 December (her old chats, phone_emma.rpy)
image emma_lingerie_1 = "writer/media/day_1/wife/wife_dm_1.jpg"

# Emma's red dress picture, her InstaGab post from New Year's Eve (writer/instagab/ig_emma.rpy)
image emma_red_1 = "writer/media/day_1/wife/wife_red_1.jpg"

# Clyde: his InstaGab post (ig_clyde.rpy), and the two pictures he sent Emma in
# his Friday night DM (her old chats, phone_emma.rpy).
# clyde_dm_2 has a website's watermark: swap it for a picture you own before selling the game.
image clyde_ig_1 = "writer/media/day_1/clyde/clyde_ig_1.jpg"
image clyde_dm_1 = "writer/media/day_1/clyde/clyde_dm_1.jpg"
image clyde_dm_2 = "writer/media/day_1/clyde/clyde_dm_2.jpg"

# Alex's side piece, shown in his evening chat (alex_chat_day1)
image bethany_1 = "writer/media/day_1/bethany/bethany_1.jpg"

# Bethany's InstaGab post, on her page (writer/instagab/ig_bethany.rpy)
image bethany_2 = "writer/media/day_1/bethany/bethany_2_ig.png"

# The teasing picture Bethany sends in her night DM (bethany_dm_night1)
image bethany_3 = "writer/media/day_1/bethany/bethany_3_ig.png"

# The abs picture Sam sends Bethany on WhatsApp (bethany_wa_night1)
image sam_1 = "writer/media/day_1/sam/sam_1_ig.png"

# Tammy's InstaGab post, on her page (added in day_one.rpy, d1_emma_post)
image tammy_1 = "writer/media/day_1/tammy/tammy_1_ig.png"

# The last picture Tammy sends in her night DM (tammy_dm_night1)
image tammy_2 = "writer/media/day_1/tammy/tammy_2_ig.png"

# The topless picture Tammy sends at 03:48 (tammy_dm_late1)
image tammy_3 = "writer/media/day_1/tammy/tammy_3_ig.png"

# BIG PICTURES. When a picture is tapped (in a chat, the Gallery or InstaGab) it
# opens big. A picture listed here opens as the file written beside it, instead
# of itself: the wallpaper-size picture of an InstaGab post, for example.
#     "short name": "the big file",
# (Its home wallpaper is a separate link, in core_phone.rpy: picture_wallpapers.)
define big_pictures = {
    "bethany_2": "writer/media/wallpapers/bethany_w/bethany_2_w.png",
    "tammy_1": "writer/media/wallpapers/tammy_w/tammy_1_w.png",
}


##############################################################################
# VIDEOS
# Videos are kept in two folders, and the folder decides how a video plays:
#   portrait folder    plays in the upright phone's screen
#   landscape folder   the phone turns sideways and plays it with controls
##############################################################################

define video_portrait_folder  = "writer/media/videos/portrait"
define video_landscape_folder = "writer/media/videos/landscape"

# One line per video, each ending with a comma:
#     "short_name": ("the video file", "its thumbnail picture", length in seconds),
# The thumbnail is the still picture shown in the chat before it is played.
#
# In a chat:   them_video("emma_goodnight"),
# or with a caption:   them_video("emma_goodnight", caption="Miss you xx"),
define video_clips = {
    # ----- Day 1 -----
    "emma_goodnight": ("writer/media/videos/landscape/goodnight_babe.webm", "writer/media/videos/landscape/goodnight_babe_thumb.jpg", 12.5),
    }
