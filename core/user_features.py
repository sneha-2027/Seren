import numpy as np

def build_user_vector(risk_appetite, investment_horizon_months, liquidity_need):
    # Risk
    risk_map = {"low": 20, "medium": 40, "high": 70}
    risk_score = risk_map.get(risk_appetite, 40)

    # Liquidity
    liquidity_map = {"low": 30, "medium": 60, "high": 90}
    liquidity_score = liquidity_map.get(liquidity_need, 60)

    tenure_months = investment_horizon_months

    capital_safety = 80 if risk_appetite == "low" else 60
    lockin_penalty = 15
    volatility = 20 if risk_appetite == "low" else 40
    tax_efficiency = 50
    return_score = 50

    return np.array([
        risk_score,          # 1️⃣ risk
        liquidity_score,     # 2️⃣ liquidity
        capital_safety,      # 3️⃣ safety
        lockin_penalty,      # 4️⃣ lock-in
        volatility,          # 5️⃣ volatility
        tax_efficiency,      # 6️⃣ tax
        return_score,        # 7️⃣ return
        tenure_months        # 8️⃣ tenure
    ])
