from __future__ import annotations

import json
import argparse
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from src.simulation import build_engine


ROOT = Path(__file__).resolve().parent
STATIC_DIR = ROOT / "web"
engine = build_engine()


class RecommendationHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(STATIC_DIR), **kwargs)

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path == "/api/recommend":
            params = parse_qs(parsed.query)
            user_id = params.get("user_id", ["U100"])[0]
            top_n = int(params.get("top", ["8"])[0])
            self._json(engine.recommend(user_id, top_n=top_n))
            return
        if parsed.path == "/api/similar":
            params = parse_qs(parsed.query)
            product_id = params.get("product_id", ["P001"])[0]
            self._json(engine.similar_products(product_id))
            return
        if parsed.path == "/api/category":
            params = parse_qs(parsed.query)
            category = params.get("category", ["Electronics"])[0]
            self._json(engine.top_by_category(category))
            return
        if parsed.path == "/api/meta":
            self._json(
                {
                    "users": engine.users_summary(),
                    "products": engine.products_summary(),
                    "categories": engine.categories(),
                }
            )
            return
        if parsed.path == "/":
            self.path = "/index.html"
        super().do_GET()

    def _json(self, payload) -> None:
        body = json.dumps(payload, indent=2).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run recommendation dashboard")
    parser.add_argument("--port", type=int, default=8010, help="Dashboard port")
    args = parser.parse_args()
    server = ThreadingHTTPServer(("127.0.0.1", args.port), RecommendationHandler)
    try:
        print(f"Dashboard running at http://127.0.0.1:{args.port}", flush=True)
        print("Press Ctrl+C to stop.", flush=True)
    except OSError:
        pass
    server.serve_forever()


if __name__ == "__main__":
    main()
