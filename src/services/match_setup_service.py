"""Match setup validation and Match object creation."""

from src.models.match import Match


class MatchSetupService:
    FORMAT_MAP = {
        "T20": "T20",
        "T20 International": "T20",
        "ODI": "ODI",
        "ODI International": "ODI",
        "Test": "Test",
        "Custom": "Custom Overs",
        "Custom Overs": "Custom Overs",
    }

    def validate_teams(self, team_a, team_b):
        if not isinstance(team_a, str) or not team_a.strip():
            raise ValueError("Team names cannot be empty.")
        if not isinstance(team_b, str) or not team_b.strip():
            raise ValueError("Team names cannot be empty.")
        if team_a.strip().casefold() == team_b.strip().casefold():
            raise ValueError("Both teams cannot have the same name.")
        return True

    def validate_format(self, match_format, overs=None):
        if match_format not in self.FORMAT_MAP:
            raise ValueError("Invalid match format.")
        normalized = self.FORMAT_MAP[match_format]
        if normalized == "Test":
            if overs is not None and (not isinstance(overs, int) or isinstance(overs, bool) or overs <= 0):
                raise ValueError("Test overs must be blank or a positive whole number.")
            return True
        if not isinstance(overs, int) or isinstance(overs, bool) or overs <= 0:
            raise ValueError("Overs must be a positive whole number.")
        if normalized == "T20" and overs != 20:
            raise ValueError("T20 must have 20 overs.")
        if normalized == "ODI" and overs != 50:
            raise ValueError("ODI must have 50 overs.")
        return True

    def create_match(self, team_a, team_b, match_format, overs=None):
        self.validate_teams(team_a, team_b)
        self.validate_format(match_format, overs)
        return Match(team_a.strip(), team_b.strip(), self.FORMAT_MAP[match_format], overs)
