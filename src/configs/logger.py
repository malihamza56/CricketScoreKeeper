import logging
from src.configs.config import LOG_FILE


#Logging basic configuration
logging.basicConfig(
    level=logging.INFO,
    filename=str(LOG_FILE),
    filemode="w",
    format="%(asctime)s | %(levelname)s | %(filename)s | %(message)s "
)

#Logger object
logger = logging.getLogger(__name__)
