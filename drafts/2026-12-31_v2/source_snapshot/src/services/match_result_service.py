
"""
Match Result Service
Handles innings completion, target calculation
and match result determination.
"""


class MatchResultService:

    def check_innings_completion(self, innings, max_overs=None):

        # Check all-out condition
        total_players = len(innings.batting_players)

        if innings.wickets >= total_players - 1:
            innings.is_completed = True

        # Check overs limit
        if max_overs is not None:

            max_balls = max_overs * 6

            if innings.legal_balls >= max_balls:
                innings.is_completed = True

        return innings.is_completed

    def get_target(self, first_innings):

        return first_innings.total_runs + 1

    def check_target(self, second_innings, target):

        if second_innings.total_runs >= target:

            second_innings.is_completed = True
            return True

        return False

    def calculate_result(self, first_innings, second_innings):

        # Both innings must be completed
        if not first_innings.is_completed:
            raise ValueError("First innings is not completed.")

        if not second_innings.is_completed:
            raise ValueError("Second innings is not completed.")

        first_score = first_innings.total_runs
        second_score = second_innings.total_runs

        # Second team wins
        if second_score > first_score:

            wickets_remaining = (
                len(second_innings.batting_players)
                - 1
                - second_innings.wickets
            )

            return {
                "winner": second_innings.batting_team,
                "result": (
                    f"{second_innings.batting_team} won by "
                    f"{wickets_remaining} wickets."
                ),
                "margin": wickets_remaining,
                "margin_type": "wickets"
            }

        # First team wins
        elif first_score > second_score:

            run_difference = first_score - second_score

            return {
                "winner": first_innings.batting_team,
                "result": (
                    f"{first_innings.batting_team} won by "
                    f"{run_difference} runs."
                ),
                "margin": run_difference,
                "margin_type": "runs"
            }

        # Match tied
        return {
            "winner": None,
            "result": "Match Tied.",
            "margin": 0,
            "margin_type": "tie"
        }
