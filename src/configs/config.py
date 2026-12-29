from pathlib import Path


#Directories path
ROOT_DIR = Path(__file__).resolve().parents[2]

LOG_DIR = ROOT_DIR / "logs"

LOG_FILE = LOG_DIR / "app.log"

DATA_DIR = ROOT_DIR / "data"
