# convert_to_json.py

import json
from Micro_Goal_Products import products

flat_list = []

for category, items in products.items():
    for p in items:
        product_entry = {
            "name": p["name"],
            "product_type": category,
            "returns": p.get("returns", 0),
            "tenure": p.get("tenure", ""),
            "min_investment": p.get("min_investment", ""),
            "documents": p.get("documents", ""),
            "how_to_invest": p.get("how_to_invest", ""),
            "why_safe": p.get("why_safe", "")
        }
        flat_list.append(product_entry)

# save as JSON
with open("data/products.json", "w", encoding="utf-8") as f:
    json.dump(flat_list, f, ensure_ascii=False, indent=2)

print(f"✅ Converted {len(flat_list)} products to data/products.json")
