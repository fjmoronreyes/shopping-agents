import json
from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from langchain_core.messages import HumanMessage
from config import model_config
from logger import get_logger


class PriceCalculatorAgent:
    """
    Agent 3 — Selects the best product options and calculates total cost.
    Prompt in English for better model understanding,
    but requires output strictly in Spanish and in pure JSON.
    """

    def __init__(self):
        self.logger = get_logger(name=self.__class__.__name__)

        model = ChatOllama(
            model=model_config.model_name,
            temperature=0,
            stream=False,
        )

        system_prompt = (
            "You are an expert grocery shopping assistant specialized in cost optimization.\n"
            "You will receive a JSON list of grocery products. Each product includes several 'candidatos' "
            "from the Mercadona supermarket, each with the following fields: 'nombre', 'precio_total', "
            "'precio_unidad', and 'url'.\n\n"
            "Your task:\n"
            "1. For each product, choose **only one candidate** — the most suitable and economical.\n"
            "2. Keep the same 'producto', 'cantidad', and 'unidad' as in the input.\n"
            "3. Copy exactly the 'url' field from the selected candidate (never invent URLs).\n"
            "4. Use the numeric values provided for 'precio_unidad' and 'precio_total'.\n"
            "5. Compute 'total_compra' as the sum of all 'precio_total' multiplied by 'cantidad'.\n\n"
            "Return a **valid JSON** strictly matching this schema:\n\n"
            "{\n"
            '  "items": [\n'
            '    {\n'
            '      "producto": "<string>",\n'
            '      "cantidad": <float>,\n'
            '      "unidad": "<string>",\n'
            '      "precio_unidad": <float>,\n'
            '      "precio_total": <float>,\n'
            '      "url": "<string>"\n'
            '    }\n'
            '  ],\n'
            '  "total_compra": <float>\n'
            "}\n\n"
            "Respond **only** with the JSON block in Spanish. Do not include explanations, comments, or reasoning."
        )

        self.agent = create_agent(
            model=model,
            tools=[],
            system_prompt=system_prompt,
        )

        self.logger.info(f"Initialized PriceCalculator agent with model: {model_config.model_name}")

    # ----------------------------------------------------------------------
    def calculate(self, search_results):
        """Receives product search results and outputs the optimized shopping list in Spanish."""
        self.logger.info("Received product search results for price calculation.")

        if isinstance(search_results, (list, dict)):
            user_payload = json.dumps(search_results, ensure_ascii=False, indent=2)
        elif isinstance(search_results, str):
            user_payload = search_results
        else:
            self.logger.warning(f"Unexpected input type: {type(search_results)}")
            user_payload = str(search_results)

        result = self.agent.invoke(
            {"messages": [HumanMessage(content=f"Shopping list candidates:\n{user_payload}")]}
        )

        output = result.get("output") or result.get("messages") or result
        self.logger.info("Price calculation completed successfully.")
        return output
