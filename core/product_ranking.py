def rank_products(products, user_vector, user_prefs=None):
    ranked = []

    for p in products:
        # -------------------------
        # BASE SCORE (DO NOT MOVE)
        # -------------------------
        score = (
            0.30 * p["return_score"] +
            0.20 * p["capital_safety"] +
            0.15 * p["liquidity_score"] -
            0.10 * p["lockin_penalty"] -
            0.10 * p["volatility_proxy"] +
            0.15 * p["tax_efficiency"]
        )

        # -------------------------
        # PERSONALIZATION (ADD HERE)
        # -------------------------
        score = apply_personalization(score, p, user_prefs)

        # -------------------------
        # FINALIZE
        # -------------------------
        p["final_score"] = round(score, 2)
        ranked.append(p)

    ranked.sort(key=lambda x: x["final_score"], reverse=True)
    return ranked


def apply_personalization(score, product, user_prefs):
    # -------------------------
    # SAFETY CHECK
    # -------------------------
    if not user_prefs:
        return score

    # -------------------------
    # CLUSTER AFFINITY BOOST
    # -------------------------
    if product["cluster_name"] == user_prefs["preferred_cluster"]:
        score += 50  # loyalty boost

    # -------------------------
    # RISK ALIGNMENT PENALTY
    # -------------------------
    risk_gap = abs(product["risk_score"] - user_prefs["avg_risk_tolerance"])
    score -= risk_gap * 0.5

    return score
