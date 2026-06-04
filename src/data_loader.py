import csv
from pathlib import Path

from .models import Interaction, Product, User


ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"


def _split_pipe(value: str) -> tuple[str, ...]:
    return tuple(part.strip() for part in value.split("|") if part.strip())


def _split_tags(value: str) -> tuple[str, ...]:
    return tuple(token.lower().strip() for token in value.split() if token.strip())


def load_products(path: Path | None = None) -> dict[str, Product]:
    path = path or DATA_DIR / "products.csv"
    with path.open(newline="", encoding="utf-8") as handle:
        rows = csv.DictReader(handle)
        return {
            row["product_id"]: Product(
                product_id=row["product_id"],
                title=row["title"],
                category=row["category"],
                brand=row["brand"],
                price=float(row["price"]),
                rating=float(row["rating"]),
                popularity=int(row["popularity"]),
                tags=_split_tags(row["tags"]),
            )
            for row in rows
        }


def load_users(path: Path | None = None) -> dict[str, User]:
    path = path or DATA_DIR / "users.csv"
    with path.open(newline="", encoding="utf-8") as handle:
        rows = csv.DictReader(handle)
        return {
            row["user_id"]: User(
                user_id=row["user_id"],
                name=row["name"],
                preferred_categories=_split_pipe(row["preferred_categories"]),
                budget=float(row["budget"]),
            )
            for row in rows
        }


def load_interactions(path: Path | None = None) -> list[Interaction]:
    path = path or DATA_DIR / "interactions.csv"
    with path.open(newline="", encoding="utf-8") as handle:
        rows = csv.DictReader(handle)
        interactions = []
        for row in rows:
            rating = float(row["rating"]) if row["rating"] else None
            interactions.append(
                Interaction(
                    user_id=row["user_id"],
                    product_id=row["product_id"],
                    event=row["event"],
                    rating=rating,
                    timestamp=row["timestamp"],
                )
            )
        return interactions


def load_search_history(path: Path | None = None) -> dict[str, list[str]]:
    path = path or DATA_DIR / "search_history.csv"
    history: dict[str, list[str]] = {}
    with path.open(newline="", encoding="utf-8") as handle:
        rows = csv.DictReader(handle)
        for row in rows:
            history.setdefault(row["user_id"], []).append(row["query"].lower())
    return history
