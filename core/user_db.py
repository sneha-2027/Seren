import json
import os
from datetime import datetime

DB_FILE = "user_data.json"


def load_db():
    if not os.path.exists(DB_FILE):
        return {}
    try:
        with open(DB_FILE, "r") as f:
            return json.load(f)
        
    except json.JSONDecodeError:

        # 🔥 Self-healing mechanism
        backup_file = DB_FILE + ".corrupt"

        # Avoid overwrite crash
        if os.path.exists(backup_file):
            backup_file = DB_FILE + ".corrupt.bak"

        os.rename(DB_FILE, backup_file)

        print(f"[WARN] Corrupted DB backed up as {backup_file}")

        # Start fresh
        return {}


def save_db(db):
    with open(DB_FILE, "w") as f:
        json.dump(db, f, indent=2)


def log_action(user_id, product, action_type="view"):
    db = load_db()

    if user_id not in db:
        db[user_id] = []

    event = {
        "name": product.get("name"),
        "category": product.get("category"),
        "returns": float(product.get("returns") or 0),
        "risk": float(product.get("display_risk") or 5),
        "action": action_type
    }

    db[user_id].append(event)

    # Optional: keep only last 100 events (prevents file bloat)
    db[user_id] = db[user_id][-100:]

    save_db(db)