from agents.intention_classifier_agent import IntentionClassifierAgent


def test_agent():
    agent = IntentionClassifierAgent()

    text = "Quiero hacer una compra con 1 brick de tomate y una docena de huevos"

    result = agent.chat(text)

    print("\n=== TEST DEL AGENTE DE INTENCIÓN ===")
    print(f"Entrada:\n{text}")
    print("\nSalida estructurada:")
    print(result)

if __name__ == "__main__":
    test_agent()
