from src.services.match_setup_service import MatchSetupService

service = MatchSetupService()

match = service.create_match(
    "Pakistan",
    "Australia",
    "T20",
    20
)

print(match.get_match_details())