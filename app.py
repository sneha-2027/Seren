from flask import Flask, render_template, request
#from core.confidence import build_confidence
#from core.feature_engineering import enrich_product
from core.load_data import load_products, classify_category
from core.ranking_engine import rank_products
from core.explainability import generate_explanation
from core.user_preference import get_user_preferences
from core.user_profile import get_user_profile
from core.differentiator_engine import generate_differentiators
from core.interpretation_engine import interpret_metrics
from core.verdict_engine import generate_verdict

import math

app = Flask(__name__)

# ---------------------------
# Load all products once
# ---------------------------
raw_products = load_products()

from core.feature_engineering import enrich_all_products
enriched_products = enrich_all_products(raw_products)

# RISK_CATEGORY_MAP = {
    #"low": {"FD", "RD", "Bond", "Fund"},
    #"medium": {"RD", "Bond", "Fund"},
    #"high": {"Fund"}
#}

# ---------------------------
# Utility Calculations
# ---------------------------
def calculate_required_monthly_investment(goal_amount, time_horizon_months):
    return math.ceil(goal_amount / time_horizon_months)


def calculate_savings_with_return(monthly_investment, rate, months):
    r = rate / 100 / 12
    
    if r == 0:
        future_value = monthly_investment * months
    else:
        future_value = monthly_investment * (((1 + r) ** months - 1) / r) * (1 + r)

    return round(future_value, 2)


# ---------------------------
# Product Filtering Logic
# ---------------------------
def suggest_investment_products(risk_appetite, time_horizon_months, products, filter_type=None):
        
    if products is None:
        raise ValueError("Products list is None — check load_products()")

    filtered = []

    for p in products:
        product_type = p.get("product_type")
        if not product_type:
            continue  # safety guard

        category = classify_category(product_type)

        # Risk filtering
        if risk_appetite.lower() == "low" and category == "Fund":
            continue
        if risk_appetite.lower() == "high" and category in ["FD", "RD"]:
            continue

        # UI filter
        if filter_type and category.lower() != filter_type.lower():
            continue

        # Time horizon logic
        if "Liquid" in product_type and time_horizon_months > 12:
            continue
        if "Short-Term" in product_type and time_horizon_months > 36:
            continue

        filtered.append(p)

    return filtered


# ---------------------------
# Core Plan Generator
# ---------------------------
def compute_pick_badge(p):
    metrics = {
        "liquidity": p.get("liquidity_score", 0),
        "safety": p.get("capital_safety", 0),
        "stability": 100 - p.get("volatility_proxy", 0),
        "returns": p.get("returns", 0)
    }

    key = max(metrics, key=metrics.get)

    return {
        "liquidity": "Highest Liquidity",
        "safety": "Strong Capital Safety",
        "stability": "Best for Stability",
        "returns": "Balanced Growth"
    }[key]

def diversify_top_picks(ranked_products):

    categories = {}
    diversified = []

    for p in ranked_products:
        cat = p["category"]

        if cat not in categories:
            categories[cat] = True
            diversified.append(p)

    for p in ranked_products:
        if len(diversified) >= 5:
            break

        if p not in diversified:
            diversified.append(p)

    return diversified[:5]

def generate_plan(goal_type, goal_amount, time_horizon, monthly_investable, risk_appetite, product_filter):

    required_per_month = calculate_required_monthly_investment(goal_amount, time_horizon)

    if required_per_month > monthly_investable:
        return {
            "warning": "⚠️ Your monthly investable amount is not enough to reach the goal."
        }

    warnings = []
    suggestions = []
    top_picks = []
    market = []

    min_required_time = math.ceil(goal_amount / monthly_investable)

    if not raw_products:
        raise Exception("No products available")

    if monthly_investable < 100:
        warnings.append("⚠️ Minimum monthly investment should be at least ₹100.")
    elif time_horizon < min_required_time:
        warnings.append("⚠️ Time horizon is too short for this goal.")
    else:
        filtered_products = suggest_investment_products(
            risk_appetite,
            time_horizon,
            enriched_products,
            product_filter
        )

        projected_raw = monthly_investable * time_horizon

        # --- Market Context ---
        if filtered_products:
            avg_return = sum(p["returns"] for p in filtered_products) / len(filtered_products)
        else:
            avg_return = 6  # fallback

        market_context = {
            "avg_return": avg_return
        }

        user_profile = {
            "risk_appetite": risk_appetite.lower(),
            "time_horizon_months": time_horizon
        }

        for product in filtered_products:

            projected = calculate_savings_with_return(
                monthly_investable,
                product["returns"],
                time_horizon
            )

            try:
                interpretation = interpret_metrics(product, user_profile)
            except Exception as e:
                print("Interpretation error:", e)
                interpretation = {}
            
            differentiators = generate_differentiators(product, enriched_products)
            
            # --- Seren Verdict ---
            verdict = generate_verdict(product, user_profile, market_context)

            gain = round(projected - projected_raw, 2)
            

            suggestions.append({
                "name": product["name"],
                "product_type": product["product_type"],
                "category": product["category"],
                "cluster_name": product.get("cluster_name", "Unclustered"),
                "returns": product["returns"],
                "return_score": product["returns"] * 10,
                "tenure": product["tenure"],
                "tenure_months": product["tenure_months"],
                "min_investment": product["min_investment"],
                "documents": product["documents"],
                "how_to_invest": product["how_to_invest"],
                "why_safe": product["why_safe"],

                # ML fields
                "risk_score": product["risk_score"],
                "display_risk": round(product["risk_score"] / 10, 1),
                "liquidity_score": product["liquidity_score"],
                "capital_safety": product["capital_safety"],
                "volatility_proxy": product["volatility_proxy"],
                "lockin_penalty": product["lockin_penalty"],
                "tax_efficiency": product["tax_efficiency"],
                "differentiators": differentiators or [],
                "verdict": verdict or "",

                # Human readable interpretations
                "returns_label": interpretation.get("returns_label"),
                "volatility_label": interpretation.get("volatility_label"),
                "liquidity_label": interpretation.get("liquidity_label"),
                "lockin_label": interpretation.get("lockin_label"),
                "risk_alignment_score": interpretation.get("risk_alignment_score"),
                "horizon_fit": interpretation.get("horizon_fit"),
                
                #"confidence": build_confidence(product, user_profile),

                # Explainability
                "explanation": generate_explanation(product, user_profile),

                "pick_badge": compute_pick_badge(product),

                "projected_savings": projected,
                "gain": gain
            })

        # --- Ranking after all products processed ---
        if suggestions:

            from core.user_preference import get_user_preferences
            user_id = "demo_user"  # or session-based later
            user_preferences = get_user_preferences(user_id)
            ranked = rank_products(suggestions, user_profile, user_preferences)
            
            top_picks = diversify_top_picks(ranked)
            market = [p for p in ranked if p not in top_picks]
        else:
            top_picks = []
            market = []

    return {
        "top_picks": top_picks,
        "market": market,
        "suggestions": suggestions,
        "warning": "<br>".join(warnings) if warnings else None
    }

# ---------------------------
# Routes
# ---------------------------
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/plan", methods=["POST"])
def plan():

    goal_type = request.form["goal_type"]
    goal_amount = int(request.form["goal_amount"])
    monthly_investable = int(request.form["monthly_investable"])
    time_horizon = int(request.form["time_horizon"])
    risk_appetite = request.form["risk_appetite"]
    product_filter = request.form.get("product_filter") or None

    result = generate_plan(
        goal_type,
        goal_amount,
        time_horizon,
        monthly_investable,
        risk_appetite,
        product_filter
    )

    from core.drift_engine import detect_drift

    user_id = request.remote_addr or "anonymous"
    drift = detect_drift(user_id)

    from core.user_db import log_action

    user_id = request.remote_addr or "anonymous"
    user_preference = None

    if result.get("top_picks"):
        for product in result["top_picks"]:
            log_action(user_id, product, action_type="view")

    return render_template(
        "result.html",
        top_picks=result["top_picks"],
        market=result["market"],
        goal_type=goal_type,
        goal_amount=goal_amount,
        monthly_investable=monthly_investable,
        time_horizon=time_horizon,
        warning=result.get("warning"),
        highlight=result["top_picks"][0] if result.get("top_picks") else None,
        drift=drift
    )

@app.route("/log-action", methods=["POST"])
def log_user_action():
    from flask import request, jsonify
    from core.user_db import log_action

    data = request.get_json()

    user_id = request.remote_addr or "anonymous"

    product = {
        "name": data.get("name"),
        "category": data.get("category"),
        "returns": data.get("returns"),
        "display_risk": data.get("risk")
    }

    action_type = data.get("action", "view")

    try:
        log_action(user_id, product, action_type)
        return jsonify({"status": "success"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

# ---------------------------
# Run App
# ---------------------------
if __name__ == "__main__":
    app.run(debug=True)
