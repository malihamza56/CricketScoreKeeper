"""
Match Setup Service
Handles match creation and input validation.
"""

from src.models.match import Match


class MatchSetupService:

#validatig teasm name
    def validate_teams(self, team_a, team_b):

        if not team_a.strip() or not team_b.strip():
            raise ValueError("Team names cannot be empty.")

        if team_a.strip().lower() == team_b.strip().lower():
            raise ValueError("Both teams cannot have the same name.")

        return True

    
    #validating our match format
    def validate_format(self, match_format, overs):

        valid_formats = ["T20", "ODI", "Test","Custom Overs"]

        if match_format not in valid_formats:
            raise ValueError("Invalid match format.")

        if match_format == "T20" and overs != 20:
            raise ValueError("T20 must have 20 overs.")

        if match_format == "ODI" and overs != 50:
            raise ValueError("ODI must have 50 overs.")

        if match_format == "Test" and overs < 0:
            raise ValueError("Overs cannot be negative.")
        
        if match_format == "Custom Overs" and overs <0:
            raise ValueError("Overs Must be greater than 0 non negative")

        return True

    
    #creating match
    def create_match(self, team_a, team_b, match_format, overs):

        self.validate_teams(team_a, team_b)

        self.validate_format(match_format, overs)

        match = Match(
            team_a.strip(),
            team_b.strip(),
            match_format,
            overs
        )

        return match