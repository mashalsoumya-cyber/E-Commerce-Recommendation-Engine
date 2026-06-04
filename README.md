# E-Commerce Product Recommendation Engine

An end-to-end, beginner-friendly recommendation system for an online shopping platform. The project recommends products using user activity, search history, product similarity, ratings, popularity, category preferences, and budget fit.

## Problem Statement

Online stores contain thousands of products. A user may not know what to search for, may abandon the cart, or may miss better alternatives. A recommendation engine solves this by ranking useful products for each user, similar to features like:

- Amazon: "Customers also bought"
- Flipkart/Myntra: "Recommended for you"
- Netflix-style apps: personalized home feed
- Shopping carts: cross-sell and upsell suggestions

## DSA Concepts Used

- Hash Map: fast lookup for users, products, categories, and interactions
- List/Array: store product catalog and recommendation results
- Set: remove duplicates and filter purchased items
- Sorting: rank popular products and similarity lists
- Priority Queue/Heap: extract top-N recommendations efficiently
- Graph: item-to-item similarity graph
- String Matching: search query to product tag matching
- Greedy Re-ranking: category and brand diversity caps

## Architecture

```text
Product CSV + User CSV + Interactions + Search History
        |
        v
Data Loader
        |
        v
Hash Maps and Indexes
        |
        +--> Category Index
        +--> User Interaction Index
        +--> Item Similarity Graph
        |
        v
Candidate Generation
        |
        v
Priority Queue Ranking
        |
        v
Diversity + Cold Start + Exploration
        |
        v
CLI Output / Web Dashboard / JSON Report
```

## Features

- Personalized product recommendations
- Similar-products lookup
- Category-wise top products
- Filters already purchased products
- Cold-start fallback for unknown users
- Exploration item to avoid a filter bubble
- Web dashboard with API endpoints
- CLI menu and direct command mode
- Simulation report generator

## Tech Stack

Recommended student option: Python with standard library only.

This project avoids heavy ML dependencies so it runs easily on Windows, macOS, Linux, and GitHub Codespaces.

## Folder Structure

```text
E-Commerce-Product-Recommendation-Engine/
|-- app.py
|-- main.py
|-- requirements.txt
|-- data/
|   |-- products.csv
|   |-- users.csv
|   |-- interactions.csv
|   |-- search_history.csv
|-- src/
|   |-- data_loader.py
|   |-- models.py
|   |-- recommender.py
|   |-- simulation.py
|-- web/
|   |-- index.html
|   |-- styles.css
|   |-- app.js
|-- docs/
|   |-- ARCHITECTURE.md
|   |-- INTERVIEW_PREP.md
|   |-- PROOF_PLAN.md
|-- reports/
|   |-- sample_simulation_report.json
```

## How to Run

### 1. CLI recommendation

```bash
python main.py --user U100 --top 6
```

### 2. Interactive CLI menu

```bash
python main.py
```

### 3. Generate simulation report

```bash
python main.py --simulate
```

### 4. Run web dashboard

```bash
python app.py
```

Open:

```text
http://127.0.0.1:8010
```

On Windows you can also run:

```powershell
powershell -ExecutionPolicy Bypass -File .\run_server.ps1
```

## API Endpoints

```text
GET /api/meta
GET /api/recommend?user_id=U100&top=8
GET /api/similar?product_id=P001
GET /api/category?category=Electronics
```

## Sample Output

```text
Top 6 recommendations for U100
 1. P003 | Smart Fitness Watch                  | Electronics | score=69.784
    Why: matches preferred category, similar to viewed/cart/purchased items
 2. P005 | Mechanical Gaming Keyboard           | Electronics | score=63.275
    Why: matches preferred category, similar to viewed/cart/purchased items
```

## Screenshot Checklist

- Project folder structure
- Product dataset
- User interaction dataset
- CLI recommendations
- Similar product output
- Category-wise output
- Generated JSON report
- Web dashboard recommendation screen
- GitHub repository preview

## GitHub Upload Steps

```bash
git init
git add .
git commit -m "Initial e-commerce recommendation engine"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/E-Commerce-Product-Recommendation-Engine.git
git push -u origin main
```

Suggested repo description:

```text
Hybrid DSA-based e-commerce recommendation engine with CLI, web dashboard, similarity graph, priority queue ranking, and cold-start handling.
```

Suggested topics:

```text
recommendation-system, dsa, python, ecommerce, heap, hashmap, graph, student-project
```

## Learning Outcomes

After building this project, you can explain how product recommendations work, how DSA supports fast ranking, why filtering/diversity matters, and how a recommendation system can be served through a CLI, API, and dashboard.
