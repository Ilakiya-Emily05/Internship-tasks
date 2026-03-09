import os
import logging
from datetime import datetime

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

def setup_logger(name: str):
    return logging.getLogger(name)

def timestamp() -> str:
    return datetime.utcnow().isoformat() + "Z"

def ensure_dir(path: str):
    if not os.path.exists(path):
        os.makedirs(path)