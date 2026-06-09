from core.user_db import load_db


WINDOW_SIZE = 10  # recent actions


def detect_drift(user_id):

    db = load_db()

    if user_id not in db or len(db[user_id]) < WINDOW_SIZE * 2:
        return None  # not enough data

    events = db[user_id]

    old_window = events[-(WINDOW_SIZE * 2):-WINDOW_SIZE]
    recent_window = events[-WINDOW_SIZE:]

    def extract_profile(window):
        risks = [float(e.get("risk", 5)) for e in window if e.get("risk") is not None]
        returns = [float(e.get("returns", 0)) for e in window if e.get("returns") is not None]

        avg_risk = sum(risks) / len(risks) if len(risks) > 0 else 5
        avg_return = sum(returns) / len(returns) if len(returns) > 0 else 0

        return {
            "avg_risk": avg_risk,
            "avg_return": avg_return
        }

    old_profile = extract_profile(old_window)
    new_profile = extract_profile(recent_window)

    drift = {}

    # --- Risk Drift ---
    risk_change = new_profile["avg_risk"] - old_profile["avg_risk"]

    if abs(risk_change) > 1.5:
        drift["risk_shift"] = "increasing" if risk_change > 0 else "decreasing"

    # --- Return Drift ---
    return_change = new_profile["avg_return"] - old_profile["avg_return"]

    if abs(return_change) > 1.5:
        drift["return_shift"] = "increasing" if return_change > 0 else "decreasing"

    return drift if drift else None