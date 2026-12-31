
"""
Innings Model
Manages team innings, batting players and score.
"""


class Innings:

    def __init__(
        self,
        batting_team,
        bowling_team,
        striker,
        non_striker,
        batting_players
    ):

        self.batting_team = batting_team
        self.bowling_team = bowling_team

        self.total_runs = 0
        self.wickets = 0
        self.legal_balls = 0

        self.striker = striker
        self.non_striker = non_striker
        self.current_bowler = None

        self.deliveries = []

        self.batting_players = batting_players
        self.available_players = [
            player for player in batting_players
            if player not in [striker, non_striker]
        ]

        self.dismissed_players = []

        self.is_completed = False

    def add_delivery(self, delivery):
        self.deliveries.append(delivery)

    def get_overs(self):

        overs = self.legal_balls // 6
        balls = self.legal_balls % 6

        return f"{overs}.{balls}"

    def get_score(self):

        return {
            "runs": self.total_runs,
            "wickets": self.wickets
        }

    def replace_batsman(self, dismissed_batsman, new_batsman=None):

        if dismissed_batsman == self.striker:
            position = "striker"

        elif dismissed_batsman == self.non_striker:
            position = "non_striker"

        else:
            raise ValueError("Dismissed batsman is not currently batting.")

        if new_batsman is None:

            if not self.available_players:
                self.is_completed = True
                return False

            new_batsman = self.available_players.pop(0)

        else:

            if new_batsman not in self.available_players:
                raise ValueError("New batsman is not available.")

            self.available_players.remove(new_batsman)

        self.dismissed_players.append(dismissed_batsman)

        if position == "striker":
            self.striker = new_batsman
        else:
            self.non_striker = new_batsman

        return True

    def check_all_out(self):

        if self.wickets >= len(self.batting_players) - 1:
            self.is_completed = True
            return True

        return False

    def get_innings_details(self):

        return {
            "batting_team": self.batting_team,
            "bowling_team": self.bowling_team,
            "total_runs": self.total_runs,
            "wickets": self.wickets,
            "overs": self.get_overs(),
            "striker": self.striker,
            "non_striker": self.non_striker,
            "current_bowler": self.current_bowler,
            "is_completed": self.is_completed,
            "deliveries": [
                delivery.get_details()
                for delivery in self.deliveries
            ]
        }
