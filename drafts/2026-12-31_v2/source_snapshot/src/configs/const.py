
"""
!CSV Tables columns Name constants
"""

MATCH_COLUMNS = [
    "match_id", "host_team", "visitor_team", "match_format", "overs_limit",
    "toss_winner", "toss_decision", "first_batting_team", "innings_per_team",
    "status", "created_at"
]
PLAYER_COLUMNS = ["match_id", "team", "player_name", "player_no"]
DELIVERY_COLUMNS = [
    "delivery_id", "match_id", "innings_no", "batting_team", "over_no",
    "ball_in_over", "batter", "non_striker", "bowler", "runs", "extras",
    "extra_type", "wicket", "dismissal", "timestamp"
]


"""
! Ui Theme Tokens
"""
BG = "#0B1120"
SIDEBAR = "#0E1729"
PANEL = "#162238"
PANEL_ALT = "#1B2A43"
BORDER = "#263852"
GOLD = "#F5B700"
GOLD_HOVER = "#FFD34D"
WHITE = "#F5F7FA"
MUTED = "#9AAAC0"
GREEN = "#35C98A"
BLUE = "#62B5F5"
RED = "#F16D75"
FONT = "Segoe UI"
