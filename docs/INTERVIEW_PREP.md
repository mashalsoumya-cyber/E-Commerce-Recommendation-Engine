# Interview Preparation

## 1. Explain your project.

I built an E-Commerce Product Recommendation Engine that suggests relevant products to users based on their search history, cart activity, purchases, category preferences, product ratings, popularity, and similarity. It uses DSA concepts like hash maps, sets, sorting, heaps, and graphs to generate and rank recommendations efficiently.

## 2. What problem does it solve?

It helps users discover useful products faster instead of manually searching through a large catalog. For a business, better recommendations can increase clicks, add-to-cart rate, purchases, and customer retention.

## 3. Which DSA concepts did you use?

I used hash maps for fast product and user lookup, sets for duplicate removal and purchase filtering, lists for storing candidates, sorting for similarity/category ranking, heaps for top-N recommendation extraction, and a graph-like structure for item-to-item similarity.

## 4. Why did you use a hash map?

A hash map gives near O(1) lookup. This is useful when fetching product details, user histories, category indexes, and interaction records.

## 5. How does recommendation logic work?

The engine first generates candidate products from similar items and preferred categories. It then scores each product using category match, search match, product similarity, rating, popularity, and budget fit. Finally, it uses a priority queue to select the best products.

## 6. Why use a priority queue?

A priority queue efficiently returns the highest-scoring products. This is useful when the catalog grows and we only need the top K results.

## 7. How do you avoid recommending already purchased products?

The engine stores purchased product IDs in a set for the user and skips those products during ranking.

## 8. What is cold start?

Cold start happens when a user has no history or a product has no interactions. In this project, unknown users get popular products and category-based recommendations.

## 9. How can this become more industry-ready?

It can be improved with a database, real-time event streaming, machine learning ranker, product embeddings, offline metrics like Recall@K/NDCG@K, and A/B testing.

## 10. What was the biggest challenge?

The main challenge was designing a scoring system that combines multiple signals while still being explainable for a DSA project.
