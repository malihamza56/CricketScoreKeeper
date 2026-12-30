"""Player validation and registration service."""

from src.models.player import Player


class PlayerRegistrationService:
    VALID_ROLES = ("Batter", "Bowler", "All-rounder", "Wicketkeeper")

    def register_player(self, match, name, role, team_name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Player name cannot be empty.")
        if team_name not in match.players:
            raise ValueError("Team does not exist in this match.")
        if role not in self.VALID_ROLES:
            raise ValueError("Invalid player role.")
        clean_name = name.strip()
        for players in match.players.values():
            if any(player.name.casefold() == clean_name.casefold() for player in players):
                raise ValueError("Player is already registered in this match.")
        player = Player(clean_name, role, team_name)
        if not match.add_player(player):
            raise ValueError("Player could not be added to the selected team.")
        return player
