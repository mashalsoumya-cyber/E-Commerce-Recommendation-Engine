import json
from pathlib import Path

from .data_loader import load_interactions, load_products, load_search_history, load_users
from .recommender import RecommendationEngine


def build_engine() -> RecommendationEngine:
    return RecommendationEngine(
        products=load_products(),
        users=load_users(),
        interactions=load_interactions(),
        search_history=load_search_history(),
    )


def run_simulation(output_path: Path) -> dict:
    engine = build_engine()
    payload = {
        "project": "E-Commerce Product Recommendation Engine",
        "workflow": [
            "load product and user data",
            "index products with hash maps",
            "build item-item similarity graph",
            "generate personalized candidates",
            "rank with weighted scoring and priority queue",
            "apply diversity and exploration controls",
        ],
        "users": {},
        "similar_products_for_P001": engine.similar_products("P001", 5),
        "top_electronics": engine.top_by_category("Electronics", 5),
    }
    for user_id in sorted(engine.users):
        payload["users"][user_id] = engine.recommend(user_id, top_n=6, explore=0)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return payload
