
from pathlib import Path

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Data directories
DATA_DIR = BASE_DIR / "data"
LOG_DIR = BASE_DIR / "logs"

# Database path
SQLITE_DB_PATH = DATA_DIR / "news.db"

# News sources


NEWS_SOURCES = {
    "Dawn": "https://www.dawn.com/feeds/pakistan/",
    "Business Recorder": "https://www.brecorder.com/feeds/latest-news"
}
