"""
Mercadona API Client (lean)
--------------------------
Minimal client to query Mercadona's (unofficial) public API.

- Search by product name (string match + simple ratio)
- Return normalized candidates for downstream agents/tools
"""

import difflib
import re
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Any, Dict, List, Optional

import requests

from logger import get_logger

BASE_URL = "https://tienda.mercadona.es/api"


class MercadonaAPIClient:
    """Simple, cached and logged client for Mercadona's public API."""

    def __init__(self, timeout: int = 10, parallel: bool = True, max_workers: int = 8):
        self.logger = get_logger(name=self.__class__.__name__)
        self.session = requests.Session()
        self.session.headers.update({
            "Accept": "application/json",
            "Accept-Encoding": "gzip, deflate, br",
            "User-Agent": "shopping-agents/1.0 (+langchain)"
        })
        self.timeout = timeout
        self.parallel = parallel
        self.max_workers = max_workers
        self._cache: Dict[str, Any] = {}
        self.logger.info("MercadonaAPIClient initialized.")

    # ------------------------
    # HTTP helpers + cache
    # ------------------------
    def _get(self, url: str) -> Optional[Dict[str, Any]]:
        try:
            r = self.session.get(url, timeout=self.timeout)
            r.raise_for_status()
            return r.json()
        except Exception as e:
            self.logger.debug(f"GET {url} failed: {e}")
            return None

    def _get_root_categories(self) -> List[Dict[str, Any]]:
        """GET /api/categories/ (cached)"""
        if "root" in self._cache:
            return self._cache["root"]
        data = self._get(f"{BASE_URL}/categories/")
        results = (data or {}).get("results", []) or []
        self._cache["root"] = results
        self.logger.info(f"Fetched {len(results)} root categories.")
        return results

    def _get_category(self, cat_id: int) -> Dict[str, Any]:
        """GET /api/categories/{id}/ (cached)"""
        key = f"cat:{cat_id}"
        if key in self._cache:
            return self._cache[key]
        data = self._get(f"{BASE_URL}/categories/{cat_id}/") or {}
        self._cache[key] = data
        return data

    # ------------------------
    # Matching / scoring
    # ------------------------
    @staticmethod
    def _word_hit(term: str, text: str) -> bool:
        return re.search(rf"\b{re.escape(term.lower())}\b", text.lower()) is not None

    @staticmethod
    def _ratio(a: str, b: str) -> float:
        return difflib.SequenceMatcher(None, a.lower(), b.lower()).ratio()

    def _score(self, query: str, name: str) -> float:
        # simple & deterministic: word hit boost + ratio
        score = self._ratio(query, name)
        if self._word_hit(query, name):
            score += 0.25
        return score

    @staticmethod
    def _to_float(x: Any) -> Optional[float]:
        try:
            return float(x)
        except Exception:
            return None

    @staticmethod
    def _normalize_candidate(p: Dict[str, Any]) -> Dict[str, Any]:
        """Return minimal candidate fields in Spanish."""
        price_info = p.get("price_instructions", {}) or {}
        precio_total = MercadonaAPIClient._to_float(price_info.get("unit_price"))
        precio_unidad = MercadonaAPIClient._to_float(price_info.get("reference_price"))
        return {
            "nombre": (p.get("display_name") or "").strip(),
            "precio_total": precio_total,
            "precio_unidad": precio_unidad,  # €/kg, €/L, etc. (numérico si lo expone la API)
            "imagen": p.get("thumbnail") or None,
            "url": p.get("share_url") or None,
        }

    # ------------------------
    # Public API
    # ------------------------
    def search_products(self, query: str, limit: int = 10) -> List[Dict[str, Any]]:
        """
        Search by product name and return top-k normalized candidates.
        """
        start = time.time()
        query = (query or "").strip()
        if not query:
            return []

        root = self._get_root_categories()
        if not root:
            return []

        candidates: List[tuple[float, Dict[str, Any]]] = []

        def explore_family(family: Dict[str, Any]):
            for subcat in family.get("categories", []):
                sub_id = subcat.get("id")
                data = self._get_category(sub_id)
                for inner in data.get("categories", []):
                    for p in inner.get("products", []):
                        name = (p.get("display_name") or "").strip()
                        if not name:
                            continue
                        if not self._word_hit(query, name):
                            continue
                        score = self._score(query, name)
                        candidates.append((score, self._normalize_candidate(p)))

        if self.parallel:
            with ThreadPoolExecutor(max_workers=self.max_workers) as ex:
                for _ in as_completed([ex.submit(explore_family, fam) for fam in root]):
                    pass
        else:
            for fam in root:
                explore_family(fam)

        candidates.sort(key=lambda x: x[0], reverse=True)
        top = [item for _, item in candidates[:limit]]

        elapsed_ms = (time.time() - start) * 1000
        self.logger.info(f"Search '{query}': {len(top)} hits (collected {len(candidates)}) in {elapsed_ms:.0f} ms")
        return top

    def get_product(self, product_id: str) -> Optional[Dict[str, Any]]:
        """
        Fetch product details by ID (minimal fields, for completeness).
        """
        url = f"{BASE_URL}/products/{product_id}/"
        data = self._get(url) or {}
        prod = data.get("product", {}) or {}
        if not prod:
            return None
        # Normalize to same candidate shape
        return self._normalize_candidate(prod)
