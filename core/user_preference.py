from collections import Counter
from core.user_db import load_db


def get_user_preferences(user_id):

    db = load_db()

    if user_id not in db or len(db[user_id]) < 3:
        return None  # not enough data

    events = db[user_id]

    categories = []
    risks = []
    returns = []

    for e in events:
        if e["action"] in ["view", "compare", "select"]:
            categories.append(e.get("category"))
            risks.append(e.get("risk", 5))
            returns.append(e.get("returns", 0))

    # --- Category Preference ---
    category_pref = Counter(categories).most_common(1)[0][0]

    # --- Risk Preference ---
    avg_risk = sum(risks) / len(risks)

    if avg_risk <= 3:
        risk_pref = "low"
    elif avg_risk <= 6:
        risk_pref = "medium"
    else:
        risk_pref = "high"

    # --- Return Bias ---
    avg_return = sum(returns) / len(returns)

    return {
        "preferred_category": category_pref,
        "risk_preference": risk_pref,
        "avg_return_interest": round(avg_return, 2)
    }