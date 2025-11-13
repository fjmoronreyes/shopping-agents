from agents.intention_classifier_llm import IntentionClassifierLLM


def test_agent():
    agent = IntentionClassifierLLM()
    text = "Quiero hacer una compra con 1 brick de tomate y una docena de huevos"
    result = agent.chat(text)

    print("\n=== TEST DEL AGENTE ===")
    print(f"Entrada: {text}")
    print("\nSalida del modelo:")
    print(result)


if __name__ == "__main__":
    test_agent()
