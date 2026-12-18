"""ara1946 core: Amazon ingredients explorer (pure, testable, stdlib only)."""

# months: rough Amazonian season calendar (1-12); storage_days for the fresh form.
CATALOG = [
    {"name": "acai", "category": "fruit", "months": [1, 2, 3, 7, 8, 9, 10],
     "flavor": "earthy, fatty, low sugar", "pairs": "tapioca flour, fried fish", "storage_days": 1},
    {"name": "cupuacu", "category": "fruit", "months": [1, 2, 3, 4],
     "flavor": "tangy, chocolate-pear aroma", "pairs": "cream, chocolate", "storage_days": 4},
    {"name": "tucuma", "category": "fruit", "months": [1, 2, 3, 11, 12],
     "flavor": "oily, carrot-like, dense", "pairs": "x-caboquinho sandwich, coffee", "storage_days": 3},
    {"name": "pupunha", "category": "fruit", "months": [1, 2, 3, 4, 12],
     "flavor": "starchy, chestnut-like when boiled", "pairs": "coffee, honey", "storage_days": 5},
    {"name": "castanha_do_para", "category": "fruit", "months": [1, 2, 3, 4, 5],
     "flavor": "rich, milky, crunchy", "pairs": "farofa, pesto, sweets", "storage_days": 180},
    {"name": "camu_camu", "category": "fruit", "months": [11, 12, 1, 2],
     "flavor": "extremely tart, vitamin C bomb", "pairs": "juice, sorbet", "storage_days": 2},
    {"name": "pirarucu", "category": "fish", "months": [6, 7, 8, 9, 10, 11],
     "flavor": "firm, mild, steak-like", "pairs": "banana farofa, tucupi", "storage_days": 2},
    {"name": "tambaqui", "category": "fish", "months": [5, 6, 7, 8, 9],
     "flavor": "fatty ribs, sweet flesh", "pairs": "farinha, vinagrete", "storage_days": 2},
    {"name": "jambu", "category": "herb", "months": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
     "flavor": "tingling, electric, herbal", "pairs": "tacaca, pato no tucupi", "storage_days": 3},
    {"name": "tucupi", "category": "pantry", "months": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
     "flavor": "sour, umami, fermented manioc broth", "pairs": "jambu, duck, shrimp", "storage_days": 30},
    {"name": "farinha_dagua", "category": "pantry", "months": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
     "flavor": "toasty, crunchy, fermented manioc flour", "pairs": "acai, grilled fish", "storage_days": 90},
    {"name": "goma_de_tapioca", "category": "pantry", "months": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
     "flavor": "neutral, chewy starch", "pairs": "queijo coalho, coconut", "storage_days": 14},
]
CATEGORIES = ("all", "fruit", "fish", "pantry", "herb")


def explore(category="fruit", month=3, limit=5):
    if category not in CATEGORIES:
        raise ValueError("category must be one of " + ", ".join(CATEGORIES))
    if not isinstance(month, (int, float)) or not 1 <= int(month) <= 12:
        raise ValueError("month must be between 1 and 12")
    if not isinstance(limit, (int, float)) or not 1 <= int(limit) <= 20:
        raise ValueError("limit must be between 1 and 20")
    month, limit = int(month), int(limit)
    pool = [c for c in CATALOG if category == "all" or c["category"] == category]
    finds = []
    for item in pool:
        in_season = month in item["months"]
        finds.append({
            "name": item["name"], "category": item["category"],
            "in_season": in_season, "flavor": item["flavor"],
            "pairs": item["pairs"], "storage_days": item["storage_days"],
            "score": (10 if in_season else 3) + min(item["storage_days"], 30) / 10,
        })
    finds.sort(key=lambda f: (-f["score"], f["name"]))
    in_season_count = sum(1 for f in finds if f["in_season"])
    counts = [sum(1 for c in CATALOG if m in c["months"]) for m in range(1, 13)]
    warnings = []
    shown = finds[:limit]
    if any(not f["in_season"] for f in shown):
        warnings.append("off_season")
    if any(f["category"] == "fish" for f in shown):
        warnings.append("check_defeso")
    if any(f["storage_days"] <= 1 for f in shown):
        warnings.append("perishable")
    return {
        "category": category,
        "month": month,
        "in_season_count": in_season_count,
        "peak_month": counts.index(max(counts)) + 1,
        "finds": shown,
        "warnings": warnings,
    }


def demo_input():
    return {"category": "fruit", "month": 3, "limit": 5}


def chart_data():
    labels = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
              "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    return [{"label": labels[m - 1],
             "value": sum(1 for c in CATALOG if m in c["months"])}
            for m in range(1, 13)]
