# src/app/test_product_search_agent.py
from agents.product_search_agent import ProductSearchAgent

if __name__ == "__main__":
    shopping_items = """
    [
      {"producto": "lechuga", "cantidad": 3, "unidad": "paquete"},
      {"producto": "hamburguesa", "cantidad": 1, "unidad": "paquete"}
    ]
    """

    agent = ProductSearchAgent(max_results_per_item=3)
    result = agent.search(shopping_items)

    print("\n=== TEST DEL AGENTE 2 — PRODUCT SEARCH ===")
    print("Entrada:")
    print(shopping_items)
    print("\nSalida del modelo:")
    print(result["output"] if "output" in result else result)
