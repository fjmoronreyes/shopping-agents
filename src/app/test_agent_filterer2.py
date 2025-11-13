# src/app/test_agent_intention_classifier.py

from agents.intention_classifier import IntentionClassifier


def test_agent():
    # Instancia del agente basado en create_agent
    agent = IntentionClassifierAgent()

    # Texto de ejemplo
    text = "Quiero hacer una compra con 1 brick de tomate y una docena de huevos"

    # Ejecutar el agente
    result = agent.chat(text)

    # Mostrar resultado
    print("\n=== TEST DEL AGENTE DE INTENCIÓN ===")
    print(f"Entrada:\n{text}")
    print("\nSalida estructurada:")
    print(result)

if __name__ == "__main__":
    test_agent()
