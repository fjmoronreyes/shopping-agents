# src/app/test_price_calculator_agent.py
from agents.price_calculator_agent import PriceCalculatorAgent

if __name__ == "__main__":
    mock_input ="[{'producto': 'lechuga', 'cantidad': 3, 'unidad': 'paquete', 'candidatos': [{'nombre': 'Lechuga Iceberg', 'precio_total': 0.9, 'precio_unidad': 0.9, 'imagen': 'https://prod-mercadona.imgix.net/images/e047afab489d1c6a9ffc9e7da122ce3f.jpg?fit=crop&h=300&w=300', 'url': 'https://tienda.mercadona.es/product/68130/lechuga-iceberg-pieza'}, {'nombre': 'Lechuga hoja roble', 'precio_total': 1.5, 'precio_unidad': 1.5, 'imagen': 'https://prod-mercadona.imgix.net/images/76053a23da820d699b8ee7bd4a288131.jpg?fit=crop&h=300&w=300', 'url': 'https://tienda.mercadona.es/product/69114/lechuga-hoja-roble-paquete'}, {'nombre': 'Cogollos de lechuga', 'precio_total': 1.05, 'precio_unidad': 0.35, 'imagen': 'https://prod-mercadona.imgix.net/images/45f7e9b4705a782026f2b7365a72216b.jpg?fit=crop&h=300&w=300', 'url': 'https://tienda.mercadona.es/product/69581/cogollos-lechuga-paquete'}]}, {'producto': 'hamburguesa', 'cantidad': 1, 'unidad': 'paquete', 'candidatos': [{'nombre': 'Pan de hamburguesa Hacendado', 'precio_total': 0.95, 'precio_unidad': 4.319, 'imagen': 'https://prod-mercadona.imgix.net/images/17d0193cde755d314bafdf251ed3a05a.jpg?fit=crop&h=300&w=300', 'url': 'https://tienda.mercadona.es/product/82331/pan-hamburguesa-hacendado-paquete'}, {'nombre': 'Hamburguesa de lomo de vacuno', 'precio_total': 4.3, 'precio_unidad': 17.917, 'imagen': 'https://prod-mercadona.imgix.net/images/fb42955265ec4782f2e54200235d54ba.jpg?fit=crop&h=300&w=300', 'url': 'https://tienda.mercadona.es/product/35884/hamburguesa-lomo-vacuno-paquete'}, {'nombre': 'Pan maxi hamburguesa Hacendado', 'precio_total': 0.85, 'precio_unidad': 2.834, 'imagen': 'https://prod-mercadona.imgix.net/images/004af95bdcfc0463e7d806f7919fc90a.jpg?fit=crop&h=300&w=300', 'url': 'https://tienda.mercadona.es/product/13803/pan-maxi-hamburguesa-hacendado-paquete'}]}]"

    agent = PriceCalculatorAgent()
    result = agent.calculate(mock_input)

    print("\n=== TEST DEL AGENTE 3 — PRICE CALCULATOR ===")
    print(result)
