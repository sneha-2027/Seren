def generate_differentiators(product, all_products):

    insights = []

    # --- Market Benchmarks ---

    max_return = max(p["returns"] for p in all_products)
    max_liquidity = max(p["liquidity_score"] for p in all_products)
    max_safety = max(p["capital_safety"] for p in all_products)
    min_volatility = min(p["volatility_proxy"] for p in all_products)

    # --- 1. Growth Position ---

    if product["returns"] >= max_return:
        insights.append("Highest growth potential")

    elif product["returns"] >= max_return * 0.9:
        insights.append("Above-average returns")

    # --- 2. Liquidity Advantage ---

    if product["liquidity_score"] == max_liquidity:
        insights.append("Highest liquidity")

    elif product["liquidity_score"] >= 80:
        insights.append("Highest liquidity allows easy exit")

    # --- 3. Capital Safety ---

    if product["capital_safety"] == max_safety:
        insights.append("Strong capital safety")

    elif product["capital_safety"] >= 80:
        insights.append("Reliable capital protection")

    # --- 4. Stability (Volatility) ---

    if product["volatility_proxy"] == min_volatility:
        insights.append("Most stable option")

    elif product["volatility_proxy"] <= 20:
        insights.append("Low volatility profile")

    # --- 5. Risk Positioning ---

    if product["risk_score"] <= 30:
        insights.append("Low risk match")

    elif 30 < product["risk_score"] <= 60:
        insights.append("Balanced growth")

    # --- 6. Lock-in Advantage ---

    if product["lockin_penalty"] == 0:
        insights.append("No lock-in flexibility")

    elif product["lockin_penalty"] <= 10:
        insights.append("Low lock-in commitment")

    elif product["lockin_penalty"] < 20:
        insights.append("Flexible investment horizon")

    # --- Fallback ---

    if not insights:
        insights.append("Well-balanced investment option")

    # --- Final Output (Top 3 only) ---
    
    return insights[:3]