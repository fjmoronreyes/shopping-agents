from integrations.mercadona_api import get_all_products

def print_results(term: str, items):
    print(f"\n=== RESULTADOS MERCADONA para '{term}' ===")
    if not items:
        print("❌ No se encontraron productos.")
        return

    for i, p in enumerate(items, 1):
        name = p.get("name")
        price = p.get("price")
        unit = p.get("price_unit")
        category = p.get("category")
        url = p.get("url")
        print(f"{i}. {name} — {price} €/ {unit}")
        print(f"   {category}")
        print(f"   {url}\n")

def test_queries():
    """
    Prueba tres consultas comunes en la API del Mercadona
    y muestra resultados legibles.
    """
    queries = ["tomate frito", "lechuga", "pasta"]
    for term in queries:
        items = get_all_products(filter_name=term, max_results=5)
        print_results(term, items)

if __name__ == "__main__":
    print("=== TEST DE INTEGRACIÓN: API MERCADONA ===")
    test_queries()
