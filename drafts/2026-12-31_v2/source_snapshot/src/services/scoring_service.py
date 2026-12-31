
"""
Scoring Service
Handles delivery processing, extras, strike rotation,
wickets and innings completion.
"""


class ScoringService:

    def process_delivery(self, innings, delivery):

        # Validate wicket information
        if delivery.wicket:

            if not delivery.dismissed_batsman:
                raise ValueError("Dismissed batsman is required.")

            if delivery.wicket_type not in [
                "Bowled", "Caught", "LBW",
                "Run Out", "Stumped", "Hit Wicket"
            ]:
                raise ValueError("Invalid wicket type.")

        # Validate extra type
        valid_extras = ["Wide", "No-ball", "Bye", "Leg-bye", None]

        if delivery.extra_type not in valid_extras:
            raise ValueError("Invalid extra type.")

        # Update score
        innings.total_runs += delivery.runs + delivery.extras

        # Update legal balls
        if delivery.is_legal:
            innings.legal_balls += 1

        # Save delivery
        innings.add_delivery(delivery)

        # Handle wicket
        if delivery.wicket:

            innings.wickets += 1

            innings.replace_batsman(
                delivery.dismissed_batsman
            )

            if innings.check_all_out():
                innings.is_completed = True

        # Determine completed runs
        if delivery.extra_type == "Wide":
            completed_runs = delivery.extras

        elif delivery.extra_type == "No-ball":
            completed_runs = delivery.runs

        elif delivery.extra_type in ["Bye", "Leg-bye"]:
            completed_runs = delivery.extras

        else:
            completed_runs = delivery.runs

        # Rotate strike
        if completed_runs % 2 != 0:
            self.rotate_strike(innings)

        # End of over
        if self.is_over_complete(innings):
            self.rotate_strike(innings)

        return innings.get_score()

    def rotate_strike(self, innings):

        innings.striker, innings.non_striker = (
            innings.non_striker,
            innings.striker
        )

    def is_over_complete(self, innings):

        return (
            innings.legal_balls > 0
            and innings.legal_balls % 6 == 0
        )
