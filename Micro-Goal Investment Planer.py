import math

# Risk Mapping Rules
risk_mapping = {
    "low": [
        "Post Office RD",
        "Top Public Sector Bank RDs",
        "Post Office FD",
        "Top RBI or Government Bonds",
        "Safe Corporate FDs (AAA-rated)",
        "Liquid Mutual Funds"
    ],
    "medium": [
        "Top Private Bank RDs",
        "Top Fixed Deposit Schemes",
        "Ultra Short-Term Debt Funds",
        "Short-Term Debt Mutual Funds"
    ],
    "high": [
        "SIP in Debt Funds",
        "Liquid Mutual Funds",
        "Ultra Short-Term Debt Funds"
    ]
}

# Products Catalog (with descriptions)
products = {
    "Liquid Mutual Funds": [
        {"name": "ICICI Prudential Liquid Fund", "returns": 6.5, "tenure": "1 day to 3 months", "min_investment": "₹100", "documents": "PAN, Aadhaar, KYC", "how_to_invest": "Through AMC website or broker", "why_safe": "Invests in short-term debt with high liquidity"},
        {"name": "Nippon India Liquid Fund", "returns": 6.4, "tenure": "1 day to 3 months", "min_investment": "₹100", "documents": "PAN, Aadhaar, KYC", "how_to_invest": "Nippon India portal / app", "why_safe": "AAA-rated instruments, regulated by SEBI"},
        {"name": "Axis Liquid Fund", "returns": 6.35, "tenure": "1 day to 3 months", "min_investment": "₹500", "documents": "PAN, Aadhaar", "how_to_invest": "Axis AMC site", "why_safe": "Invests in safe, liquid instruments"},
        {"name": "HDFC Liquid Fund", "returns": 6.4, "tenure": "1 day to 3 months", "min_investment": "₹100", "documents": "KYC, PAN", "how_to_invest": "HDFC AMC or app", "why_safe": "Backed by strong AMC, low risk instruments"},
        {"name": "SBI Liquid Fund", "returns": 6.2, "tenure": "1 day to 3 months", "min_investment": "₹500", "documents": "PAN, Aadhaar", "how_to_invest": "SBI Mutual Fund app", "why_safe": "High credit quality portfolio"},
        {"name": "Aditya Birla Sun Life Liquid Fund", "returns": 6.3, "tenure": "1 day to 3 months", "min_investment": "₹100", "documents": "KYC, PAN", "how_to_invest": "Birla AMC", "why_safe": "Low duration, high liquidity"},
        {"name": "Kotak Liquid Fund", "returns": 6.25, "tenure": "1 day to 3 months", "min_investment": "₹100", "documents": "KYC", "how_to_invest": "Kotak AMC", "why_safe": "Stable short-term returns"},
        {"name": "UTI Liquid Cash Plan", "returns": 6.2, "tenure": "1 day to 3 months", "min_investment": "₹500", "documents": "PAN, Aadhaar", "how_to_invest": "UTI site or broker", "why_safe": "Conservative investment policy"}
    ],
    "Ultra Short-Term Debt Funds": [
        {"name": "ICICI Prudential Ultra Short Term Fund", "returns": 7.1, "tenure": "3–12 months", "min_investment": "₹500", "documents": "PAN, KYC", "how_to_invest": "AMC / app", "why_safe": "Low duration, high-quality debt instruments"},
        {"name": "HDFC Ultra Short Term Fund", "returns": 6.9, "tenure": "3–12 months", "min_investment": "₹100", "documents": "KYC", "how_to_invest": "HDFC AMC", "why_safe": "AAA rated debt only"},
        {"name": "Axis Ultra Short Term Fund", "returns": 6.8, "tenure": "3–12 months", "min_investment": "₹100", "documents": "PAN, Aadhaar", "how_to_invest": "Axis AMC", "why_safe": "Low risk, short-term bonds"},
        {"name": "Kotak Ultra Short Term Fund", "returns": 6.85, "tenure": "3–12 months", "min_investment": "₹500", "documents": "KYC", "how_to_invest": "Kotak AMC", "why_safe": "Very short maturity instruments"},
        {"name": "Aditya Birla Sun Life Ultra ST Fund", "returns": 7.0, "tenure": "3–12 months", "min_investment": "₹100", "documents": "PAN, KYC", "how_to_invest": "Birla AMC", "why_safe": "Backed by top credit-rated issuers"},
        {"name": "SBI Magnum Ultra Short Duration Fund", "returns": 6.7, "tenure": "3–12 months", "min_investment": "₹500", "documents": "KYC", "how_to_invest": "SBI Mutual Fund", "why_safe": "Top PSU/AAA holdings"},
        {"name": "Bandhan Ultra Short Term Fund", "returns": 6.8, "tenure": "3–12 months", "min_investment": "₹500", "documents": "PAN, Aadhaar", "how_to_invest": "Bandhan AMC", "why_safe": "Regulated by SEBI"}
    ],
    "Short-Term Debt Mutual Funds": [
        {"name": "HDFC Short Term Debt Fund", "returns": 7.2, "tenure": "1–3 years", "min_investment": "₹100", "documents": "KYC", "how_to_invest": "AMC site", "why_safe": "Diversified short-term corporate debt"},
        {"name": "ICICI Prudential Short Term Fund", "returns": 7.15, "tenure": "1–3 years", "min_investment": "₹500", "documents": "PAN", "how_to_invest": "ICICI AMC", "why_safe": "Moderate risk, stable income"},
        {"name": "Axis Short Term Fund", "returns": 7.1, "tenure": "1–3 years", "min_investment": "₹100", "documents": "PAN, Aadhaar", "how_to_invest": "Axis AMC", "why_safe": "Good track record"},
        {"name": "Bandhan Short Term Debt Fund", "returns": 7.0, "tenure": "1–3 years", "min_investment": "₹100", "documents": "KYC", "how_to_invest": "Bandhan AMC", "why_safe": "Quality debt holdings"},
        {"name": "Nippon India Short Term Fund", "returns": 7.1, "tenure": "1–3 years", "min_investment": "₹100", "documents": "PAN", "how_to_invest": "Nippon portal", "why_safe": "AAA debt only"},
        {"name": "Kotak Bond Short Term Fund", "returns": 7.05, "tenure": "1–3 years", "min_investment": "₹500", "documents": "KYC", "how_to_invest": "Kotak AMC", "why_safe": "Good past performance"}
    ],
    "Top Public Sector Bank RDs": [
        {"name": "SBI Recurring Deposit", "returns": 6.5, "tenure": "6 months – 10 years", "min_investment": "₹100", "documents": "PAN, Aadhaar", "how_to_invest": "SBI Branch or NetBanking", "why_safe": "Backed by largest PSU bank"},
        {"name": "Bank of Boroda RD", "returns": 6.4, "tenure": "6 months – 10 years", "min_investment": "₹100", "documents": "ID, Address Proof", "how_to_invest": "BOB NetBanking", "why_safe": "Government backed"},
        {"name": "PNB RD", "returns": 6.5, "tenure": "6 months – 10 years", "min_investment": "₹100", "documents": "KYC", "how_to_invest": "PNB Online", "why_safe": "Safe PSU bank"},
        {"name": "Union Bank RD", "returns": 6.5, "tenure": "6 months – 10 years", "min_investment": "₹100", "documents": "PAN, Aadhaar", "how_to_invest": "Union Bank branch", "why_safe": "Reliable and safe"}
    ],
    "Top Private Bank RDs": [
        {"name": "HDFC RD", "returns": 7.0, "tenure": "6 months – 10 years", "min_investment": "₹1000", "documents": "PAN, Aadhaar", "how_to_invest": "HDFC NetBanking", "why_safe": "High credit rating"},
        {"name": "ICICI RD", "returns": 6.95, "tenure": "6 months – 10 years", "min_investment": "₹500", "documents": "KYC", "how_to_invest": "ICICI iMobile", "why_safe": "Trusted private lender"},
        {"name": "Axis RD", "returns": 6.85, "tenure": "6 months – 10 years", "min_investment": "₹500", "documents": "PAN, Aadhaar", "how_to_invest": "Axis Bank app", "why_safe": "Good returns and reliable"}
    ],
    "Top RBI or Government Bonds": [
        {"name": "Treasury Bills (T-Bills)", "returns": 6.8, "tenure": "91/182/364 days", "min_investment": "₹10,000", "documents": "PAN, Demat", "how_to_invest": "RBI Retail Direct / NSE goBID", "why_safe": "Government backed"},
        {"name": "RBI Floating Rate Savings Bonds (FRSB)", "returns": 7.5, "tenure": "7 years", "min_investment": "₹1000", "documents": "PAN, Aadhaar", "how_to_invest": "Through PSU banks", "why_safe": "Fully government backed"},
        {"name": "Government Securities (G-Secs)", "returns": 7.0, "tenure": "2 to 40 years", "min_investment": "₹10,000", "documents": "Demat + PAN", "how_to_invest": "RBI or NSE", "why_safe": "Sovereign guarantee"}
    ],
    "Safe Corporate FDs (AAA-rated)": [
        {"name": "HDFC Ltd FD", "returns": 7.25, "tenure": "1 to 5 years", "min_investment": "₹5000", "documents": "PAN, Aadhaar", "how_to_invest": "Through HDFC portal", "why_safe": "AAA-rated NBFC"},
        {"name": "Bajaj Finance FD", "returns": 7.4, "tenure": "1 to 5 years", "min_investment": "₹15000", "documents": "KYC", "how_to_invest": "Bajaj Finserv", "why_safe": "High safety rating"},
        {"name": "Mahindra Finance FD", "returns": 7.2, "tenure": "1 to 5 years", "min_investment": "₹5000", "documents": "KYC", "how_to_invest": "Mahindra Finance portal", "why_safe": "Reputed NBFC"},
        {"name": "LIC Housing Finance FD", "returns": 7.1, "tenure": "1 to 5 years", "min_investment": "₹20000", "documents": "PAN", "how_to_invest": "LIC portal", "why_safe": "LIC backed"},
        {"name": "ICICI Home Finance FD", "returns": 7.15, "tenure": "1 to 5 years", "min_investment": "₹10000", "documents": "KYC", "how_to_invest": "ICICI Home Fin", "why_safe": "AAA rated"},
        {"name": "PNB Housing Finance FD", "returns": 7.1, "tenure": "1 to 5 years", "min_investment": "₹10000", "documents": "PAN", "how_to_invest": "PNB HF", "why_safe": "PSU-linked NBFC"},
        {"name": "Sundaram Finance FD", "returns": 7.2, "tenure": "1 to 5 years", "min_investment": "₹10000", "documents": "KYC", "how_to_invest": "Sundaram Fin", "why_safe": "Stable track record"}
    ],
    "Top Fixed Deposit Schemes": [
        {"name": "India Post Time Deposit (Post Office FD)", "returns": 6.9, "tenure": "1 to 5 years", "min_investment": "₹1000", "documents": "Aadhaar, PAN, PO savings account", "how_to_invest": "Visit local post office", "why_safe": "Backed by Government of India"},
        {"name": "SBI Fixed Deposit", "returns": 6.5, "tenure": "1 to 5 years", "min_investment": "₹1000", "documents": "PAN, Aadhaar", "how_to_invest": "SBI NetBanking", "why_safe": "Trusted PSU Bank"},
        {"name": "HDFC Bank FD", "returns": 6.8, "tenure": "1 to 5 years", "min_investment": "₹5000", "documents": "PAN", "how_to_invest": "HDFC Bank app", "why_safe": "Private bank option"},
        {"name": "ICICI Bank FD", "returns": 6.9, "tenure": "1 to 5 years", "min_investment": "₹10000", "documents": "KYC", "how_to_invest": "ICICI app", "why_safe": "Stable private option"},
        {"name": "Axis Bank FD", "returns": 6.85, "tenure": "1 to 5 years", "min_investment": "₹10000", "documents": "PAN, Aadhaar", "how_to_invest": "Axis NetBanking", "why_safe": "Good interest with safety"},
        {"name": "IDFC First Bank FD", "returns": 7.0, "tenure": "1 to 5 years", "min_investment": "₹1000", "documents": "KYC", "how_to_invest": "IDFC NetBanking", "why_safe": "Safe private option"},
        {"name": "RBI Floating Rate Bond", "returns": 7.5, "tenure": "7 years", "min_investment": "₹1000", "documents": "PAN", "how_to_invest": "Via banks", "why_safe": "Sovereign guarantee"}
    ],
    "Post Office RD": [
        {"name": "Post Office Recurring Deposit (PORD)", "returns": 6.7, "tenure": "5 years", "min_investment": "₹100", "documents": "Aadhaar, PAN", "how_to_invest": "Post Office", "why_safe": "Govt of India backed"}
    ]
}

def calculate_required_monthly_investment(goal_amount, time_horizon_months):
    return math.ceil(goal_amount / time_horizon_months)

def calculate_savings_with_return(monthly_investment, rate, months):
    r = rate / 100 / 12
    future_value = monthly_investment * (((1 + r)**months - 1) / r) * (1 + r)
    return round(future_value, 2)

def suggest_investment_products(risk_appetite, time_horizon_months):
    suitable_products = []
    for product in risk_mapping[risk_appetite.lower()]:
        if product in products:
            if "Ultra Short" in product and time_horizon_months <= 12:
                suitable_products.append(product)
            elif "Short-Term" in product and time_horizon_months <= 36:
                suitable_products.append(product)
            elif "RD" in product or "FD" in product or "Bond" in product:
                suitable_products.append(product)
            elif "Liquid" in product and time_horizon_months <= 12:
                suitable_products.append(product)
    return suitable_products

def generate_plan(goal_type, goal_amount, time_horizon_months, monthly_investable, risk_appetite):
    print(f"\n--- Micro-Goal Investment Plan for: {goal_type} ---")
    required_per_month = calculate_required_monthly_investment(goal_amount, time_horizon_months)
    print(f"\nTotal Goal Amount: ₹{goal_amount}")
    print(f"Time Horizon: {time_horizon_months} months")
    print(f"Monthly Investable: ₹{monthly_investable}")
    print(f"Required Monthly Investment: ₹{required_per_month}")

    if required_per_month > monthly_investable:
        print("\n⚠️ Warning: Your monthly investable amount is not enough to reach the goal.")
        return

    projected_savings = monthly_investable * time_horizon_months
    print(f"Projected total savings without interest: ₹{projected_savings}")

    print(f"\nSuggested Products Based on '{risk_appetite.title()}' Risk Appetite:")
    suggested = suggest_investment_products(risk_appetite, time_horizon_months)
    for prod_type in suggested:
        print(f"\n🔹  \033[1m{prod_type}: \033[0m\n")
        schemes = sorted(products.get(prod_type, []), key=lambda x: x['returns'], reverse=True)
        for scheme in schemes:
            estimated_value = calculate_savings_with_return(monthly_investable, scheme['returns'], time_horizon_months)
            gain = round(estimated_value - projected_savings, 2)
            print(f"\n   • \033[1m{scheme['name']}\033[0m \n")
            print(f"     - Returns: {scheme['returns']}% p.a.")
            print(f"     - Tenure: {scheme['tenure']}")
            print(f"     - Minimum Investment: {scheme['min_investment']}")
            print(f"     - Documents Needed: {scheme['documents']}")
            print(f"     - How to Invest: {scheme['how_to_invest']}")
            print(f"     - Why Safe: {scheme['why_safe']}")
            print(f"     - Projected Savings in {time_horizon_months} months: ₹{estimated_value}")
            print(f"     - Approx. Gain over raw saving: ₹{gain}")

    print("\n✅ Recommendation generated. Adjust tenure or investment amount if needed.")

def get_user_inputs():
    print("\nWelcome to Micro-Goal Investment Planner!\n")
    goal_type = input("Enter your goal type (Gadget, Travel, Gold, Course Fee, Rent Deposit): ").strip()
    goal_amount = int(input("Enter your goal amount (in INR): "))
    monthly_investable = int(input("Enter how much you can invest monthly (in INR): "))

    min_time_horizon = math.ceil(goal_amount / monthly_investable)
    print(f"\nBased on your monthly investment, minimum time horizon should be: {min_time_horizon} months")

    time_horizon = int(input("Enter your time horizon (in months): "))

    if time_horizon < min_time_horizon:
        print("\n⚠️ Warning: Your time horizon is not enough to reach the goal.")
        return

    risk_appetite = input("Enter your risk appetite (low, medium, high): ").strip().lower()

    generate_plan(goal_type, goal_amount, time_horizon, monthly_investable, risk_appetite)

if __name__ == "__main__":
    get_user_inputs()
