import os

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

RAW_DATA_FOLDER = os.path.join(
    BASE_DIR,
    "data",
    "raw"
)

PROCESSED_DATA_FOLDER = os.path.join(
    BASE_DIR,
    "data",
    "processed"
)

OPENROUTER_API = "https://openrouter.ai/api/v1/models"

REQUEST_TIMEOUT = 30