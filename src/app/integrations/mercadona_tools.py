"""
Mercadona tools (LangChain-compatible, batch mode)
--------------------------------------------------
This tool can handle a full shopping list in a single call.

Input format (list of products):
[
  {"producto": "tomate", "cantidad": 3, "unidad": "litros"},
  {"producto": "chocolate", "cantidad": 2, "unidad": "tableta"}
]

Output format:
[
  {
    "producto": "<str>",
    "cantidad": <num>,
    "unidad": "<str>",
    "candidatos": [
      {"nombre": "<str>", "precio_total": <float|null>, "precio_unidad": <float|null>,
       "imagen": "<str|null>", "url": "<str|null>"},
      ...
    ]
  },
  ...
]
"""

from typing import Any, Dict, List, Optional, Union
import json

from langchain.tools import tool
from integrations.mercadona_client import MercadonaAPIClient

_client = MercadonaAPIClient()


@tool("search_products")
def search_products(
    items: Union[str, List[Dict[str, Any]]],
    limit: int = 5,
) -> List[Dict[str, Any]]:
    """
    Search Mercadona for all products in the given list and return structured output.

    Args:
        items: JSON string or Python list of dicts like:
            [
              {"producto": "tomate", "cantidad": 3, "unidad": "litros"},
              {"producto": "chocolate", "cantidad": 2, "unidad": "tableta"}
            ]
        limit: Max number of candidate products to return per item.

    Returns:
        List of dicts, each containing the product and candidate results.
    """
    # Parse input safely
    if isinstance(items, str):
        try:
            items = json.loads(items)
        except Exception:
            return [{"error": "Invalid JSON input"}]

    if not isinstance(items, list):
        return [{"error": "Input must be a list of items"}]

    results = []

    for item in items:
        producto = item.get("producto")
        cantidad = item.get("cantidad", 1)
        unidad = item.get("unidad", "")

        if not producto:
            continue

        hits: List[Dict[str, Any]] = _client.search_products(producto, limit=limit)

        results.append({
            "producto": producto,
            "cantidad": cantidad,
            "unidad": unidad,
            "candidatos": hits,
        })

    return results
