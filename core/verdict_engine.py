import random

def generate_verdict(product, user_profile, market_context):
    """
    Generates a 1–2 line advisory verdict for a product
    """

    user_risk = user_profile.get("risk_appetite", "medium")
    product_risk = product.get("risk", "medium")
    returns = product.get("returns", 0)
    volatility = product.get("volatility_proxy", 0)

    market_avg = market_context.get("avg_return", 6)

    # --- Risk Alignment ---
    if product_risk == user_risk:
        alignment = "aligned"
    elif product_risk == "high" and user_risk in ["low", "medium"]:
        alignment = "over-risk"
    elif product_risk == "medium" and user_risk == "low":
        alignment = "over-risk"
    else:
        alignment = "under-risk"

    # --- Return Level ---
    if returns > market_avg + 1:
        return_level = "high"
    elif returns < market_avg - 1:
        return_level = "low"
    else:
        return_level = "moderate"

    # --- Volatility ---
    if volatility > 0.6:
        vol_flag = "high"
    else:
        vol_flag = "low"

    # --- Phrase Pools ---
    stable_phrases = [
        "Stable and predictable returns",
        "Consistent performance with low variability",
        "Reliable returns with minimal fluctuation"
    ]

    growth_phrases = [
        "Strong return potential",
        "Good growth opportunity",
        "Attractive return profile"
    ]

    caution_phrases = [
        "though returns may fluctuate",
        "but comes with noticeable volatility",
        "with some level of uncertainty"
    ]

    # --- Build Sentence ---
    if alignment == "aligned":
        if vol_flag == "low":
            line1 = random.choice(stable_phrases)
            line2 = "Well-suited for your risk level."
        else:
            line1 = random.choice(growth_phrases)
            line2 = random.choice(caution_phrases)

    elif alignment == "over-risk":
        line1 = random.choice(growth_phrases)
        line2 = "but risk exceeds your comfort level."

    else:  # under-risk
        line1 = random.choice(stable_phrases)
        line2 = "but returns may be lower than your preference."

    verdict = f"{line1}. {line2}"

    return verdict