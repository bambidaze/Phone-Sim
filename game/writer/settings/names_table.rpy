##############################################################################
# names_table.rpy - THE NAMES TABLE, WITH THE RELATIONSHIPS
#
# The one table where the player chooses first names, nicknames, surnames and
# relationships. The names themselves are in writer_game_setup.rpy (CHARACTERS).
#
# RELATIONSHIPS: one line per person, with the usual word for them. The player sees it in
# grey and can type their own over it. If they leave it alone, this word is used.
#
# FAMILY: when the player types one of the family words, that person takes the player's
# surname by itself, and their surname box locks.
#
# IN THE STORY the word is the id and _rel:
#   $ phone_think("That's my " + emma_rel + " all over.")
#   if emma_rel == "wife":
# The player can type anything, so always write an else: for the rest.
#
# WHAT THEY CALL EACH OTHER: one line per box, in this order: who is talking, who they are
# talking to, and the usual word. "" means the first name. The player can type their own.
# In a chat, a comment or a thought, write the tag and the game fills it in:
#   them("Morning, <tom_calls_sam>! Is <tom_calls_emma> up yet?")
##############################################################################

define relationships = {
    "emma":    "wife",
    "tom":     "family friend",
    "cindy":   "friend",
    "tammy":   "friend",
    "alex":    "best friend",
    "barbara": "friend",
    "megan":   "colleague",
    "clyde":   "stranger",
}

define what_they_call = [
    ("tom", "sam",  ""),
    ("tom", "emma", ""),
]

define family_words = [
    "wife", "husband", "mother", "mum", "mom", "father", "dad", "sister", "brother",
    "son", "daughter", "stepmother", "stepmum", "stepmom", "stepfather", "stepdad",
    "stepsister", "stepbrother", "stepson", "stepdaughter", "aunt", "uncle", "cousin",
    "niece", "nephew", "grandmother", "grandfather",
]

define relationships_heading    = "Relationship"
define relationships_max_length = 20      # the most letters in a relationship
