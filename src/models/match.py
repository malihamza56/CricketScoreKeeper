"""
Match Model Class
Used to manage match information, players and toss details.
"""

class Match:

    def __init__(self, team_a, team_b, match_format, overs=None):

        # Match Information
        self.team_a = team_a
        self.team_b = team_b
        self.match_format = match_format
        self.overs = overs

        # Team Players
        self.players = {
            team_a: [],
            team_b: []
        }

        # Toss Information
        self.toss_winner = None
        self.toss_decision = None

    def add_player(self, player):

        if player.team_name not in self.players:
            return False

        self.players[player.team_name].append(player)

        return True

    def set_toss(self, winner, decision):

        self.toss_winner = winner
        self.toss_decision = decision

    def get_match_details(self):

        return {
            "team_a": self.team_a,
            "team_b": self.team_b,
            "match_format": self.match_format,
            "overs": self.overs,
            "toss_winner": self.toss_winner,
            "toss_decision": self.toss_decision,
            "players": {
                team: [player.get_details() for player in players]
                for team, players in self.players.items()
            }
        }
        
