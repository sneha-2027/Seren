# core/ranking_engine.py

def rank_products(products, user_profile, user_preferences=None):
    """
    Rank products using a weighted multi-factor scoring model
    """

    risk_pref = user_profile["risk_appetite"]  # low / medium / high
    horizon = user_profile["time_horizon_months"]

    # -------------------------
    # Weight profiles
    # -------------------------
    if risk_pref == "low":
        weights = {
            "returns": 0.20,
            "liquidity": 0.25,
            "safety": 0.30,
            "tax": 0.10,
            "risk_penalty": 0.30,
            "lockin_penalty": 0.20,
            "volatility_penalty": 0.25,
        }
    elif risk_pref == "high":
        weights = {
            "returns": 0.40,
            "liquidity": 0.15,
            "safety": 0.10,
            "tax": 0.05,
            "risk_penalty": 0.10,
            "lockin_penalty": 0.15,
            "volatility_penalty": 0.10,
        }
    else:  # medium
        weights = {
            "returns": 0.30,
            "liquidity": 0.20,
            "safety": 0.20,
            "tax": 0.10,
            "risk_penalty": 0.20,
            "lockin_penalty": 0.15,
            "volatility_penalty": 0.15,
        }

    ranked = []

    # --- User Preference Boost ---
    if user_preferences:
        if product.get("category") == user_preferences.get("preferred_category"):
            score += 5  # category affinity boost

        if user_preferences.get("risk_preference") == "low":
            score += (10 - product.get("risk_score", 5))
        elif user_preferences.get("risk_preference") == "high":
            score += product.get("risk_score", 5)

    for p in products:
        score = 0.0

        score += p["return_score"] * weights["returns"] * 100
        score += p["liquidity_score"] * weights["liquidity"] * 100
        score += p["capital_safety"] * weights["safety"]
        score += p["tax_efficiency"] * weights["tax"]

        score -= p["risk_score"] * weights["risk_penalty"]
        score -= p["lockin_penalty"] * weights["lockin_penalty"]
        score -= p["volatility_proxy"] * weights["volatility_penalty"]

        # Horizon mismatch penalty
        if p["tenure_months"] > horizon * 1.5:
            score -= 10

        ranked.append({
            **p,
            "final_score": round(score, 2)
        })

    ranked.sort(key=lambda x: x["final_score"], reverse=True)
    return ranked
