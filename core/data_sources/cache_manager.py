import json
import os
from datetime import datetime, timedelta

CACHE_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
    "data",
    "cache"
)

os.makedirs(CACHE_DIR, exist_ok=True)

def get_cache_path(name: str):
    return os.path.join(CACHE_DIR, f"{name}.json")

def is_cache_valid(path: str, ttl_hours: int = 24) -> bool:
    if not os.path.exists(path):
        return False

    modified = datetime.fromtimestamp(os.path.getmtime(path))
    return datetime.now() - modified < timedelta(hours=ttl_hours)

def load_cache(name: str):
    path = get_cache_path(name)
    if not os.path.exists(path):
        return None

    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def save_cache(name: str, data):
    path = get_cache_path(name)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
