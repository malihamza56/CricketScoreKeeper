
"""
Player Registration Service
Handles player validation and registration.
"""

from src.models.player import Player


class PlayerRegistrationService:

    def register_player(self, match, name, role, team_name):

        if not name.strip():
            raise ValueError("Player name cannot be empty.")
        
        if team_name not in match.players:
            raise ValueError("Team does not exist in this match.")

        valid_roles = ["Batter", "Bowler", "All-rounder", "Wicketkeeper"]

        if role not in valid_roles:
            raise ValueError("Invalid player role.")

        for player in match.players[team_name]:

            if player.name.lower() == name.strip().lower():
                raise ValueError("Player already registered.")

        # Create player object
        player = Player(
            name.strip(),
            role,
            team_name
        )

        # Add player to match
        match.add_player(player)

        return player
