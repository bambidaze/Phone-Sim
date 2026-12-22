##############################################################################
# writer_pictures_and_videos.rpy - EVERY PICTURE AND VIDEO THE STORY USES
#
# This is the list you add to as you write. Each picture and video gets a short
# name here, and the story only ever uses that short name, never a file path.
# To swap a picture or video for another, change the file here: nothing in the
# story needs to change.
#
# Wallpapers made from these pictures are listed in writer/settings/phone.rpy (section
# WALLPAPERS).
##############################################################################


##############################################################################
# PICTURES
# One line each:  image short_name = "the file"
# Keep each person's pictures in their own folder in writer/cast, with a folder
# for each day inside it. The game only uses the paths written here.
#   game/writer/cast/emma/pictures/day_01/
#   game/writer/cast/megan/pictures/day_01/
#   game/writer/cast/emma/pictures/day_02/   ... and so on
#
# In a chat:          them_pic("emma_1", "Come and get me."),
# On InstaGab:         $ insta_post("emma", "emma_1", "breakfast in bed")
##############################################################################

# ----- Day 1 -----
image emma_1 = "writer/cast/emma/pictures/day_01/emma_1.png"
image megan_1 = "writer/cast/megan/pictures/day_01/megan_1.png"

# Emma's three outfits, 2pm (emma_chat_day1_outfit)
image emma_c_1 = "writer/cast/emma/pictures/day_01/emma_c_1.jpg"
image emma_c_2 = "writer/cast/emma/pictures/day_01/emma_c_2.jpg"
image emma_c_3 = "writer/cast/emma/pictures/day_01/emma_c_3.jpg"

# Emma on the beach, sent to Sam on 30 December (her old chats, phone_emma.rpy)
image emma_dm_1 = "writer/cast/emma/pictures/day_01/emma_dm_1.webp"
image emma_dm_2 = "writer/cast/emma/pictures/day_01/emma_dm_2.png"

# Emma's red dress picture, her InstaGab post from New Year's Eve (writer/cast/emma/ig_emma.rpy)
image emma_ig_red = "writer/cast/emma/pictures/day_01/emma_ig_red.png"
image emma_ig_2 = "writer/cast/emma/pictures/day_01/emma_ig_2.png"

# Sam's abs picture (his InstaGab post in example_instagab.rpy)
image sam_1 = "writer/cast/sam/pictures/day_01/sam_1_ig.png"

# Tammy's InstaGab post on the steps (her page, ig_tammy.rpy)
image tammy_1 = "writer/cast/tammy/pictures/day_01/tammy_1_ig.png"

# Tammy's InstaGab post on the sofa (her page, ig_tammy.rpy)
image tammy_2 = "writer/cast/tammy/pictures/day_01/tammy_2_ig.png"

# Tammy's mesh-top selfie (not used yet)
image tammy_3 = "writer/cast/tammy/pictures/day_01/tammy_3_ig.png"

# Clyde: his InstaGab post (ig_clyde.rpy), and two pictures sent to Emma (phone_emma.rpy).
# REPLACE THESE THREE, and clyde_avatar.png, with pictures you own before you sell the game.
image clyde_ig_1 = "writer/cast/clyde/pictures/day_01/clyde_ig_1.jpg"
image clyde_dm_1 = "writer/cast/clyde/pictures/day_01/clyde_dm_1.jpg"
image clyde_dm_2 = "writer/cast/clyde/pictures/day_01/clyde_dm_2.jpg"

# Posts on the InstaGab pages of Tom, Alex, Babs and Cindy. Dark stand-in pictures for now: save the
# real picture over the file, with the same name, and it shows everywhere.
image tom_ig_1 = "writer/cast/tom/pictures/day_01/tom_ig_1.png"
image tom_ig_2 = "writer/cast/tom/pictures/day_01/tom_ig_2.png"
image alex_ig_1 = "writer/cast/alex/pictures/day_01/alex_ig_1.png"
image barbara_ig_1 = "writer/cast/barbara/pictures/day_01/barbara_ig_1.png"
image barbara_ig_2 = "writer/cast/barbara/pictures/day_01/barbara_ig_2.png"
image cindy_ig_1 = "writer/cast/cindy/pictures/day_01/cindy_ig_1.png"
image cindy_ig_2 = "writer/cast/cindy/pictures/day_01/cindy_ig_2.png"

# BIG PICTURES. When a picture is tapped (in a chat, the Gallery or InstaGab) it
# opens big. A picture listed here opens as the file written beside it, instead
# of itself: the wallpaper-size picture of an InstaGab post, for example.
#     "short name": "the big file",
# (Its home wallpaper is a separate link, in writer/settings/phone.rpy: picture_wallpapers.)
define big_pictures = {
    "tammy_1": "writer/cast/tammy/pictures/wallpapers/tammy_1_w.png",
    "tammy_2": "writer/cast/tammy/pictures/wallpapers/tammy_2_w.png",
}


##############################################################################
# VIDEOS
# Videos are kept in two folders, and the folder decides how a video plays:
#   portrait folder    plays in the upright phone's screen
#   landscape folder   the phone turns sideways and plays it with controls
# A character's own videos go in writer/cast/<id>/videos/day_XX/landscape/: any
# folder called "landscape" plays sideways too.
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
    "emma_goodnight": ("writer/cast/emma/videos/day_01/landscape/goodnight_babe.webm", "writer/cast/emma/videos/day_01/landscape/goodnight_babe_thumb.jpg", 12.5),
    }
