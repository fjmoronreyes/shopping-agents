"""
Agent 2 — ProductSearchAgent (ChatOllama JSON + tool calling)
-------------------------------------------------------------
Uses ChatOllama with native tool-calling to query the Mercadona API
through the LangChain-Ollama integration.
"""

import json
from typing import Any, Dict, List
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage

from integrations.mercadona_tools import search_products
from config import model_config
from logger import get_logger


class ProductSearchAgent:
    """Agent 2 — Finds grocery products on Mercadona using ChatOllama + tool calling."""

    def __init__(self, max_results_per_item: int = 3):
        self.logger = get_logger(name=self.__class__.__name__)
        self.max_results_per_item = max_results_per_item

        # Initialize ChatOllama with JSON mode + bound tools
        self.llm = ChatOllama(
            model=model_config.model_name,
            temperature=0,
            format="json",  # ensures clean JSON output
        ).bind_tools([search_products])

        self.logger.info(f"Initialized with model: {model_config.model_name}")

    # ---------------------------------------------------
    # Main entrypoint
    # ---------------------------------------------------
    def search(self, items_json: str) -> Dict[str, Any]:
        """
        Given a structured JSON list of shopping items, instruct the model
        to invoke the `search_products` tool once with the entire list.

        Input format:
        [
          {"producto": "tomate", "cantidad": 2, "unidad": "kg"},
          {"producto": "leche", "cantidad": 1, "unidad": "litro"}
        ]
        """
        try:
            items: List[Dict[str, Any]] = json.loads(items_json)
            assert isinstance(items, list)
        except Exception as e:
            self.logger.error(f"Invalid input JSON: {e}")
            return {"error": "Invalid JSON input."}

        # Updated prompt: one single tool call with the whole list
        system_prompt = (
            "You are an expert grocery shopping assistant.\n"
            "You will receive a JSON array describing the user's shopping list.\n"
            "Call the `search_products` tool once, passing the entire array as the `items` argument.\n"
            f"Use limit={self.max_results_per_item} internally for each product.\n\n"
            "The tool will return a JSON array with results for each product, matching this schema:\n"
            "[\n"
            "  {\n"
            '    "producto": "<str>",\n'
            '    "cantidad": <num>,\n'
            '    "unidad": "<str>",\n'
            '    "candidatos": [\n'
            '      {"nombre": "<str>", "precio_total": <float|null>, "precio_unidad": <float|null>, "imagen": "<str|null>", "url": "<str|null>"},\n'
            "      ...\n"
            "    ]\n"
            "  }\n"
            "]\n\n"
            "After calling the tool, output exactly the returned JSON and nothing else."
        )

        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=json.dumps(items, ensure_ascii=False, indent=2)),
        ]

        self.logger.info(f"Searching Mercadona for {len(items)} products...")

        try:
            result: AIMessage = self.llm.invoke(messages)
        except Exception as e:
            self.logger.error(f"Error during model invocation: {e}")
            return {"error": str(e)}

        # ---------------------------------------------------
        # Handle tool call (the model triggers it)
        # ---------------------------------------------------
        if getattr(result, "tool_calls", None):
            tool_names = [t["name"] for t in result.tool_calls]
            self.logger.info(f"Tool calls executed: {tool_names}")

            # Execute the tool locally using model-provided arguments
            call = result.tool_calls[0]
            output = search_products.invoke(call["args"])

            self.logger.info("Tool executed successfully with model arguments.")
            return {"output": output}

        else:
            self.logger.warning("No tool calls detected from model.")
            return {"output": []}
