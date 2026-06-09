def build_confidence(product, user):
    bullets = []

    if abs(product["risk_score"] - (30 if user["risk_appetite"]=="low" else 50)) < 15:
        bullets.append("✅ Matches your risk profile")

    if product["tenure_months"] <= user["time_horizon_months"]:
        bullets.append("✅ Fits your time horizon")

    if product["liquidity_score"] >= 70:
        bullets.append("✅ High liquidity")

    if product["capital_safety"] >= 80:
        bullets.append("✅ Strong capital safety")

    if product["lockin_penalty"] > 25:
        bullets.append("⚠️ Moderate lock-in")

    return bullets
