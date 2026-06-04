from __future__ import annotations

import argparse
import json
from pathlib import Path

from src.simulation import build_engine, run_simulation


def print_recommendations(user_id: str, top_n: int) -> None:
    engine = build_engine()
    recommendations = engine.recommend(user_id, top_n=top_n)
    if user_id not in engine.users:
        print(f"Unknown user '{user_id}'. Showing cold-start recommendations.")

    print(f"\nTop {top_n} recommendations for {user_id}")
    print("-" * 72)
    for index, item in enumerate(recommendations, start=1):
        product = item["product"]
        reasons = ", ".join(item["reasons"])
        print(
            f"{index:>2}. {product['product_id']} | {product['title']:<36} "
            f"| {product['category']:<11} | score={item['score']}"
        )
        print(f"    Why: {reasons}")


def interactive_menu() -> None:
    engine = build_engine()
    while True:
        print("\nE-Commerce Product Recommendation Engine")
        print("1. Show users")
        print("2. Recommend products for a user")
        print("3. Show similar products")
        print("4. Show top products by category")
        print("5. Generate simulation report")
        print("0. Exit")
        choice = input("Choose option: ").strip()

        if choice == "1":
            for user in engine.users_summary():
                print(f"{user['user_id']} - {user['name']} - {', '.join(user['preferred_categories'])}")
        elif choice == "2":
            user_id = input("User ID (example U100): ").strip() or "U100"
            top_n = int(input("How many recommendations? ").strip() or "6")
            print_recommendations(user_id, top_n)
        elif choice == "3":
            product_id = input("Product ID (example P001): ").strip() or "P001"
            for item in engine.similar_products(product_id):
                product = item["product"]
                print(f"{product['product_id']} - {product['title']} | similarity={item['similarity']}")
        elif choice == "4":
            category = input(f"Category {engine.categories()}: ").strip() or "Electronics"
            for product in engine.top_by_category(category):
                print(f"{product['product_id']} - {product['title']} | rating={product['rating']}")
        elif choice == "5":
            path = Path("reports/generated_simulation_report.json")
            payload = run_simulation(path)
            print(f"Report saved to {path.resolve()}")
            print(json.dumps(payload["workflow"], indent=2))
        elif choice == "0":
            print("Goodbye.")
            return
        else:
            print("Invalid option.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Hybrid e-commerce recommendation engine")
    parser.add_argument("--user", help="User id for direct recommendation, e.g. U100")
    parser.add_argument("--top", type=int, default=6, help="Number of recommendations")
    parser.add_argument("--simulate", action="store_true", help="Generate JSON simulation report")
    args = parser.parse_args()

    if args.simulate:
        path = Path("reports/generated_simulation_report.json")
        run_simulation(path)
        print(f"Simulation report saved to {path.resolve()}")
    elif args.user:
        print_recommendations(args.user, args.top)
    else:
        interactive_menu()


if __name__ == "__main__":
    main()
