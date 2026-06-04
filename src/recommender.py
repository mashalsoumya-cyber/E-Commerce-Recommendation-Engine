from __future__ import annotations

import heapq
import random
from collections import Counter, defaultdict
from dataclasses import asdict
from typing import Iterable

from .models import Interaction, Product, User


EVENT_WEIGHTS = {"view": 1.0, "cart": 3.0, "purchase": 5.0}


class RecommendationEngine:
    """Hybrid recommender using hash maps, sets, heaps, and similarity scoring."""

    def __init__(
        self,
        products: dict[str, Product],
        users: dict[str, User],
        interactions: list[Interaction],
        search_history: dict[str, list[str]],
    ) -> None:
        self.products = products
        self.users = users
        self.interactions = interactions
        self.search_history = search_history
        self.by_category = self._build_category_index()
        self.user_events = self._build_user_events()
        self.item_similarity = self._build_item_similarity_graph()

    def _build_category_index(self) -> dict[str, list[str]]:
        index: dict[str, list[str]] = defaultdict(list)
        for product in self.products.values():
            index[product.category].append(product.product_id)
        for ids in index.values():
            ids.sort(key=lambda pid: self.products[pid].popularity, reverse=True)
        return dict(index)

    def _build_user_events(self) -> dict[str, list[Interaction]]:
        index: dict[str, list[Interaction]] = defaultdict(list)
        for interaction in self.interactions:
            index[interaction.user_id].append(interaction)
        return dict(index)

    def _build_item_similarity_graph(self) -> dict[str, list[tuple[str, float]]]:
        graph: dict[str, list[tuple[str, float]]] = {}
        ids = list(self.products)
        for left in ids:
            scores = []
            for right in ids:
                if left == right:
                    continue
                score = self.product_similarity(left, right)
                if score > 0:
                    scores.append((right, score))
            graph[left] = sorted(scores, key=lambda item: item[1], reverse=True)
        return graph

    def product_similarity(self, left_id: str, right_id: str) -> float:
        left = self.products[left_id]
        right = self.products[right_id]
        tag_overlap = self._jaccard(left.tags, right.tags)
        category_bonus = 0.30 if left.category == right.category else 0.0
        brand_bonus = 0.10 if left.brand == right.brand else 0.0
        price_gap = abs(left.price - right.price) / max(left.price, right.price, 1)
        price_score = max(0.0, 1.0 - price_gap) * 0.15
        return round(tag_overlap * 0.45 + category_bonus + brand_bonus + price_score, 4)

    def recommend(self, user_id: str, top_n: int = 8, explore: float = 0.10) -> list[dict]:
        user = self.users.get(user_id)
        purchased = self._products_for_user(user_id, event_filter={"purchase"})
        candidates = self._candidate_ids(user_id)
        heap: list[tuple[float, str, dict]] = []

        for product_id in candidates:
            if product_id in purchased:
                continue
            score, reasons = self._score_product(user, user_id, product_id)
            heapq.heappush(heap, (-score, product_id, reasons))

        ranked = []
        while heap and len(ranked) < top_n * 3:
            negative_score, product_id, reasons = heapq.heappop(heap)
            product = self.products[product_id]
            ranked.append(
                {
                    "product": asdict(product),
                    "score": round(-negative_score, 3),
                    "reasons": reasons,
                }
            )

        ranked = self._apply_diversity(ranked, top_n)
        return self._apply_exploration(ranked, user_id, top_n, explore)

    def similar_products(self, product_id: str, top_n: int = 6) -> list[dict]:
        return [
            {"product": asdict(self.products[pid]), "similarity": score}
            for pid, score in self.item_similarity.get(product_id, [])[:top_n]
        ]

    def top_by_category(self, category: str, top_n: int = 6) -> list[dict]:
        ids = self.by_category.get(category, [])
        return [asdict(self.products[pid]) for pid in ids[:top_n]]

    def categories(self) -> list[str]:
        return sorted(self.by_category)

    def users_summary(self) -> list[dict]:
        return [asdict(user) for user in self.users.values()]

    def products_summary(self) -> list[dict]:
        return [asdict(product) for product in self.products.values()]

    def _candidate_ids(self, user_id: str) -> set[str]:
        seeds = self._products_for_user(user_id)
        candidate_ids: set[str] = set()
        for seed in seeds:
            candidate_ids.update(pid for pid, _ in self.item_similarity.get(seed, [])[:10])

        categories = self._preferred_categories(user_id)
        for category in categories:
            candidate_ids.update(self.by_category.get(category, [])[:10])

        if not candidate_ids:
            candidate_ids.update(
                product.product_id
                for product in sorted(
                    self.products.values(), key=lambda item: item.popularity, reverse=True
                )[:12]
            )
        return candidate_ids

    def _score_product(
        self, user: User | None, user_id: str, product_id: str
    ) -> tuple[float, list[str]]:
        product = self.products[product_id]
        score = 0.0
        reasons: list[str] = []

        category_counts = Counter()
        seed_similarity = 0.0
        for event in self.user_events.get(user_id, []):
            seed = self.products[event.product_id]
            weight = EVENT_WEIGHTS.get(event.event, 1.0)
            category_counts[seed.category] += weight
            seed_similarity = max(seed_similarity, self.product_similarity(seed.product_id, product_id))

        if user and product.category in user.preferred_categories:
            score += 18
            reasons.append("matches preferred category")

        if category_counts[product.category]:
            score += category_counts[product.category] * 4
            reasons.append("category appears in past activity")

        if seed_similarity:
            score += seed_similarity * 35
            reasons.append("similar to viewed/cart/purchased items")

        query_score = self._query_match_score(user_id, product)
        if query_score:
            score += query_score * 12
            reasons.append("matches search history")

        if user:
            budget_gap = abs(product.price - user.budget) / max(user.budget, 1)
            if budget_gap <= 0.35:
                score += 8
                reasons.append("fits user budget")

        score += product.rating * 4
        score += product.popularity / 8
        return score, reasons or ["popular cold-start recommendation"]

    def _preferred_categories(self, user_id: str) -> set[str]:
        categories = set(self.users.get(user_id, User(user_id, "", (), 0)).preferred_categories)
        for event in self.user_events.get(user_id, []):
            categories.add(self.products[event.product_id].category)
        return categories

    def _products_for_user(
        self, user_id: str, event_filter: set[str] | None = None
    ) -> set[str]:
        return {
            event.product_id
            for event in self.user_events.get(user_id, [])
            if event_filter is None or event.event in event_filter
        }

    def _query_match_score(self, user_id: str, product: Product) -> float:
        haystack = {product.category.lower(), product.brand.lower(), *product.tags}
        score = 0
        for query in self.search_history.get(user_id, []):
            score += sum(1 for token in query.split() if token in haystack)
        return min(score / 4, 1.0)

    def _apply_diversity(self, ranked: list[dict], top_n: int) -> list[dict]:
        result = []
        category_count: Counter[str] = Counter()
        brand_count: Counter[str] = Counter()
        for item in ranked:
            product = item["product"]
            if category_count[product["category"]] >= 3:
                continue
            if brand_count[product["brand"]] >= 2:
                continue
            category_count[product["category"]] += 1
            brand_count[product["brand"]] += 1
            result.append(item)
            if len(result) == top_n:
                break
        return result

    def _apply_exploration(
        self, ranked: list[dict], user_id: str, top_n: int, explore: float
    ) -> list[dict]:
        if len(ranked) >= top_n and random.random() >= explore:
            return ranked[:top_n]

        existing = {item["product"]["product_id"] for item in ranked}
        purchased = self._products_for_user(user_id, {"purchase"})
        pool = [
            product
            for product in self.products.values()
            if product.product_id not in existing and product.product_id not in purchased
        ]
        if pool:
            surprise = random.choice(pool)
            ranked.append(
                {
                    "product": asdict(surprise),
                    "score": round(surprise.rating * 4 + surprise.popularity / 10, 3),
                    "reasons": ["exploration item to reduce filter bubble"],
                }
            )
        return ranked[:top_n]

    @staticmethod
    def _jaccard(left: Iterable[str], right: Iterable[str]) -> float:
        left_set, right_set = set(left), set(right)
        if not left_set or not right_set:
            return 0.0
        return len(left_set & right_set) / len(left_set | right_set)
