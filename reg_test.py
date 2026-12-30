
from src.models.match import Match
from src.services.player_registration_service import PlayerRegistrationService

match = Match("Pakistan", "India", "T20", 20)

service = PlayerRegistrationService()

player = service.register_player(
    match,
    "Babar Azam",
    "Batter",
    "Pakistan"
)

print(player.get_details())
print(match.get_match_details())
