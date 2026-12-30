
from pathlib import Path


# Project root directory
BASE_DIR = Path(__file__).resolve().parents[2]


# Main application directories
DATA_DIR = BASE_DIR / "data"
DOCS_DIR = BASE_DIR / "docs"
LOGS_DIR = BASE_DIR / "logs"
LOG_FILE = LOGS_DIR / "app.log"

# CSV file paths
MATCHES_FILE = DATA_DIR / "matches.csv"
PLAYERS_FILE = DATA_DIR / "players.csv"
INNINGS_FILE = DATA_DIR / "innings.csv"
DELIVERIES_FILE = DATA_DIR / "deliveries.csv"


# Create required directories if they do not exist
DATA_DIR.mkdir(parents=True, exist_ok=True)
DOCS_DIR.mkdir(parents=True, exist_ok=True)
LOGS_DIR.mkdir(parents=True, exist_ok=True)
