from src.models.match import Match
from src.models.player import Player

match = Match("Pakistan", "Australia", "T20", 20)

player1 = Player("Babar", "Batter", "Pakistan")
player2 = Player("Shaheen", "Bowler", "Pakistan")

match.add_player(player1)
match.add_player(player2)

match.set_toss("Pakistan", "Batting")

print(match.get_match_details())