# core/interpretation_engine.py

def interpret_metrics(product, user_profile):
    """
    Convert raw financial metrics into human readable insights.
    """

    interpretation = {}

    returns = product.get("returns", 0)
    volatility = product.get("volatility_proxy", 0)
    liquidity = product.get("liquidity_score", 0)
    lockin = product.get("lockin_penalty", 0)
    risk = product.get("risk_score", 0)

    user_risk = user_profile.get("risk_appetite", "moderate")
    horizon = user_profile.get("time_horizon_months", 12)

    # -----------------------------
    # RETURNS LABEL
    # -----------------------------
    if returns >= 10:
        interpretation["returns_label"] = "High growth potential"
    elif returns >= 7:
        interpretation["returns_label"] = "Moderate growth"
    else:
        interpretation["returns_label"] = "Stable income"

    # -----------------------------
    # VOLATILITY LABEL
    # -----------------------------
    if volatility >= 30:
        interpretation["volatility_label"] = "Highly volatile investment"
    elif volatility >= 15:
        interpretation["volatility_label"] = "Bumpy ride expected"
    else:
        interpretation["volatility_label"] = "Stable performance"

    # -----------------------------
    # LIQUIDITY LABEL
    # -----------------------------
    if liquidity >= 80:
        interpretation["liquidity_label"] = "Easy exit anytime"
    elif liquidity >= 50:
        interpretation["liquidity_label"] = "Moderate liquidity"
    else:
        interpretation["liquidity_label"] = "Limited exit flexibility"

    # -----------------------------
    # LOCK-IN LABEL
    # -----------------------------
    if lockin == 0:
        interpretation["lockin_label"] = "No lock-in"
    elif lockin <= 12:
        interpretation["lockin_label"] = "Short lock-in period"
    else:
        interpretation["lockin_label"] = "Funds inaccessible during lock-in"

    # -----------------------------
    # RISK ALIGNMENT SCORE
    # -----------------------------
    risk_map = {
        "conservative": 20,
        "moderate": 50,
        "aggressive": 80
    }

    user_risk_score = risk_map.get(user_risk, 50)

    risk_alignment = 100 - abs(risk - user_risk_score)

    interpretation["risk_alignment_score"] = max(0, risk_alignment)

    # -----------------------------
    # HORIZON FIT
    # -----------------------------
    tenure = product.get("tenure_months", 12)

    if tenure <= horizon:
        interpretation["horizon_fit"] = "Matches your investment horizon"
    elif tenure <= horizon + 6:
        interpretation["horizon_fit"] = "Slightly longer than your horizon"
    else:
        interpretation["horizon_fit"] = "Longer commitment than your goal"

    return interpretation