def generate_explanation(product: dict, user_profile: dict) -> str:
    explanations = []

    # Safe access with fallback keys
    risk_pref = user_profile.get("risk_appetite", "medium")
    horizon = (
        user_profile.get("time_horizon_months")
        or user_profile.get("investment_horizon")
        or 12
    )
    liquidity_need = user_profile.get("liquidity_need", "medium")

    # --- Risk alignment ---
    if risk_pref == "low" and product["risk_score"] <= 30:
        explanations.append("Low risk profile aligns with your conservative preference.")
    elif risk_pref == "high" and product["risk_score"] >= 60:
        explanations.append("Higher risk suits your aggressive investment style.")

    # --- Liquidity ---
    if liquidity_need == "high" and product["liquidity_score"] >= 70:
        explanations.append("High liquidity allows quick access to funds.")

    # --- Horizon suitability ---
    if product["tenure_months"] <= horizon:
        explanations.append("Tenure matches your investment horizon.")

    # --- Capital safety ---
    if product["capital_safety"] >= 80:
        explanations.append("Strong capital safety makes this a stable option.")

    # --- Returns ---
    if product["return_score"] >= 60:
        explanations.append("Offers competitive returns for its category.")

    if not explanations:
        return "Balanced option based on your preferences."

    return " ".join(explanations)
