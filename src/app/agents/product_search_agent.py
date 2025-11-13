import json
from typing import Any, Dict, List
from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from langchain_core.messages import HumanMessage

from integrations.mercadona_tools import search_products
from config import model_config
from logger import get_logger


class ProductSearchAgent:
    """Agent 2 — Finds grocery products on Mercadona using LangChain agent runtime."""

    def __init__(self, max_results_per_item: int = 3):
        self.logger = get_logger(name=self.__class__.__name__)
        self.max_results_per_item = max_results_per_item

        model = ChatOllama(
            model=model_config.model_name,
            temperature=0,
            stream=False,
        )

        system_prompt = (
            "You are an expert grocery shopping assistant.\n"
            "You will receive a JSON array describing the user's shopping list.\n"
            "Call the `search_products` tool exactly once, passing the full array as the `items` argument.\n"
            f"Use limit={self.max_results_per_item} internally for each product.\n"
            "The tool returns a JSON array of results per product with fields:\n"
            "[{'producto': str, 'cantidad': num, 'unidad': str, 'candidatos': [ ... ]}].\n"
            "After the tool call, output only the returned JSON."
        )

        self.agent = create_agent(
            model=model,
            tools=[search_products],
            system_prompt=system_prompt,
        )

        self.logger.info(f"Initialized ProductSearchAgent with model: {model_config.model_name}")

    def search(self, items_json: str) -> Dict[str, Any]:
        """Invoke the agent with a list of shopping items in JSON format."""
        try:
            items = json.loads(items_json)
        except json.JSONDecodeError:
            self.logger.error("Invalid JSON input for search().")
            return {"error": "Invalid JSON input."}

        if not isinstance(items, list):
            self.logger.warning("Expected a JSON list of items.")
            return {"error": "Input must be a list of items."}

        self.logger.info(f"Searching Mercadona for {len(items)} products...")

        result = self.agent.invoke(
            {"messages": [HumanMessage(content=json.dumps(items, ensure_ascii=False, indent=2))]}
        )

        # Agent result should include the tool's output under the last message
        output = result.get("output") or result.get("structured_response") or result
        if not output:
            self.logger.warning("Agent returned no output.")
            return {"output": []}

        self.logger.info("Tool executed successfully within agent runtime.")
        return {"output": output}