# Architecture

## Simple Explanation

An e-commerce recommendation engine studies what a customer viewed, searched, added to cart, and purchased. It compares that behavior with product details and shows the most relevant products first.

## Technical Explanation

This project uses a hybrid recommendation approach:

- Content-based: recommends products similar in category, brand, price, and tags
- Behavior-based: gives higher score to categories and products related to user activity
- Popularity-based: handles cold-start users and keeps results useful
- Post-processing: removes purchased products and adds diversity

## Workflow

```text
user/product data -> search/cart/purchase data -> similarity calculation -> ranking -> recommendations
```

## Phase Plan

| Phase | What to do | Why | Expected output | Common mistake |
|---|---|---|---|---|
| 1 | Setup folders | Keep repo clean | GitHub-ready structure | Mixing code and data |
| 2 | Create product dataset | Need catalog | `products.csv` | Too few fields |
| 3 | Create interaction data | Need behavior | `interactions.csv` | No timestamps/events |
| 4 | Build hash maps | Fast lookup | Product/user indexes | Searching lists repeatedly |
| 5 | Calculate similarity | Find related products | Similarity graph | Only using category |
| 6 | Rank products | Order results | Score per product | Not filtering purchases |
| 7 | Use priority queue | Efficient top-N | Best products first | Sorting everything every time |
| 8 | Generate output | Demo results | CLI/API/web output | No sample output |
| 9 | Generate report | Proof of work | JSON report | Not saving evidence |
| 10 | Upload GitHub | Portfolio proof | Public repo | Weak README |

## Advanced Extensions

- Replace scoring with LightGBM or XGBoost ranker
- Store events in SQLite or PostgreSQL
- Add TF-IDF or embedding-based product similarity
- Cache recommendations nightly
- Add A/B testing and Recall@K evaluation
