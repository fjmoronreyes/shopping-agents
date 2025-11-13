from agents.price_calculator import PriceCalculator
import json


def test_price_calculator():
    # Datos de entrada simulando el ToolMessage devuelto por ProductSearch
    mock_input = [
        {
            "producto": "lechuga",
            "cantidad": 3,
            "unidad": "paquete",
            "candidatos": [
                {
                    "nombre": "Lechuga Iceberg",
                    "precio_total": 0.9,
                    "precio_unidad": 0.9,
                    "url": "https://tienda.mercadona.es/product/68130/lechuga-iceberg-pieza"
                },
                {
                    "nombre": "Lechuga hoja roble",
                    "precio_total": 1.5,
                    "precio_unidad": 1.5,
                    "url": "https://tienda.mercadona.es/product/69114/lechuga-hoja-roble-paquete"
                },
                {
                    "nombre": "Cogollos de lechuga",
                    "precio_total": 1.05,
                    "precio_unidad": 0.35,
                    "url": "https://tienda.mercadona.es/product/69581/cogollos-lechuga-paquete"
                }
            ]
        },
        {
            "producto": "hamburguesa",
            "cantidad": 1,
            "unidad": "paquete",
            "candidatos": [
                {
                    "nombre": "Pan de hamburguesa Hacendado",
                    "precio_total": 0.95,
                    "precio_unidad": 4.319,
                    "url": "https://tienda.mercadona.es/product/82331/pan-hamburguesa-hacendado-paquete"
                },
                {
                    "nombre": "Hamburguesa de lomo de vacuno",
                    "precio_total": 4.3,
                    "precio_unidad": 17.917,
                    "url": "https://tienda.mercadona.es/product/35884/hamburguesa-lomo-vacuno-paquete"
                },
                {
                    "nombre": "Pan maxi hamburguesa Hacendado",
                    "precio_total": 0.85,
                    "precio_unidad": 2.834,
                    "url": "https://tienda.mercadona.es/product/13803/pan-maxi-hamburguesa-hacendado-paquete"
                }
            ]
        }
    ]

    agent = PriceCalculator()
    result = agent.calculate(mock_input)
    print(result)


if __name__ == "__main__":
    test_price_calculator()