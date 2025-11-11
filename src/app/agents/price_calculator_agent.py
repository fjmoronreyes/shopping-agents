# src/app/agents/price_calculator_agent.py

from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage
from pydantic import BaseModel, Field
from typing import List
from config import model_config
from logger import get_logger


class FinalItem(BaseModel):
    """Schema for a single product in the final shopping list."""
    producto: str = Field(description="Product name chosen as the final purchase option.")
    cantidad: float = Field(description="Quantity requested by the user.")
    unidad: str = Field(description="Unit of measure (kg, litros, pieza, etc.).")
    precio_unidad: float = Field(description="Unit price (€) of the selected product.")
    precio_total: float = Field(description="Total price (€) = cantidad × precio_unidad.")
    url: str = Field(description="Product URL on Mercadona.", default="")


class FinalShoppingList(BaseModel):
    """Final structured shopping list."""
    items: List[FinalItem]
    total_compra: float = Field(description="Total amount of the entire shopping list (€).")


class PriceCalculatorAgent:
    """
    Agent 3 — Calculates the final shopping list choosing the best
    (logical and economical) option for each product.
    """

    def __init__(self):
        self.logger = get_logger(name=self.__class__.__name__)

        base_llm = ChatOllama(
            model=model_config.model_name,
            temperature=0,
        )

        # Structured output: final shopping list
        self.llm = base_llm.with_structured_output(
            schema=FinalShoppingList,
            include_raw=False,
        )

        self.logger.info(f"Initialized with model: {model_config.model_name} (structured output mode)")

    def _build_prompt(self, search_results: list[dict]):
        """Build system prompt for precise price selection and calculation."""
        system_prompt = (
            "You are an expert grocery assistant specialized in cost optimization.\n"
            "You will receive a JSON list of products. Each product has several 'candidatos' from Mercadona, "
            "with fields 'nombre', 'precio_total', 'precio_unidad', and 'url'.\n\n"
            "Your task:\n"
            "1. For each product, choose **only one candidate** — the one that is:\n"
            "   - Most relevant to the original product name (semantic similarity), and\n"
            "2. Keep the same 'producto', 'cantidad', and 'unidad' as in the input.\n"
            "3. Copy exactly the 'url' field from the chosen candidate (do not invent URLs).\n"
            "4. Set 'precio_unidad' and 'precio_total' using the chosen candidate’s numeric values.\n"
            "5. Compute 'total_compra' as the sum of all 'precio_total' × 'cantidad' across products.\n"
            "6. Return a valid JSON matching this schema strictly:\n\n"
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
            "Be precise, consistent, and avoid hallucinating values or URLs."
        )

        return [
            SystemMessage(content=system_prompt),
            HumanMessage(content=f"Shopping list candidates:\n{search_results}")
        ]

    def calculate(self, search_results: list[dict]):
        """Main entrypoint."""
        self.logger.info("Received product search results for price calculation.")
        messages = self._build_prompt(search_results)

        try:
            result = self.llm.invoke(messages)
            total_items = len(result.items)
            self.logger.info(f"Generated final list with {total_items} products.")
            return result.dict()
        except Exception as e:
            self.logger.error(f"Error while invoking LLM: {e}")
            return {"error": str(e)}
