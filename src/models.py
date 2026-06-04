from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    product_id: str
    title: str
    category: str
    brand: str
    price: float
    rating: float
    popularity: int
    tags: tuple[str, ...]


@dataclass(frozen=True)
class User:
    user_id: str
    name: str
    preferred_categories: tuple[str, ...]
    budget: float


@dataclass(frozen=True)
class Interaction:
    user_id: str
    product_id: str
    event: str
    rating: float | None
    timestamp: str
