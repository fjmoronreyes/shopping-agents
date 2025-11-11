# src/app/agents/intention_classifier_agent.py
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage
from pydantic import BaseModel, Field
from config import model_config
from logger import get_logger


class ShoppingItem(BaseModel):
    """Schema for a single shopping list item."""
    producto: str = Field(description="Generic product name in Spanish, e.g., 'leche', 'pan', 'arroz'.")
    cantidad: float = Field(description="Quantity requested by the user. Default to 1 if missing.")
    unidad: str = Field(description="Unit of measure (e.g., 'litros', 'barra', 'kg'). Empty string if missing.")


class ShoppingList(BaseModel):
    """Wrapper for structured output."""
    items: list[ShoppingItem]


class IntentionClassifierAgent:
    """
    Agent 1 — Understands the user's natural-language shopping request
    and produces a structured list of products, quantities, and units.
    """

    def __init__(self):
        self.logger = get_logger(name=self.__class__.__name__)

        base_llm = ChatOllama(
            model=model_config.model_name,
            temperature=0,
        )

        self.llm = base_llm.with_structured_output(
            schema=ShoppingList,
            include_raw=False,
        )

        self.logger.info(f"Initialized with model: {model_config.model_name} (structured output mode)")

    def _build_prompt(self, user_text: str):
        """Builds an English system prompt."""
        system_prompt = (
            "You are an expert grocery assistant.\n"
            "Your task is to read a shopping request written in Spanish and extract "
            "only the items the user wants to buy.\n\n"
            "Return your answer strictly following the given schema, inside the 'items' list."
        )

        return [
            SystemMessage(content=system_prompt),
            HumanMessage(content=f"User request: {user_text}")
        ]

    def chat(self, text: str):
        """Main entrypoint."""
        self.logger.info("Received input text for classification.")
        messages = self._build_prompt(text)

        try:
            result = self.llm.invoke(messages)
            self.logger.info(f"Parsed {len(result.items)} items successfully.")
            return [i.dict() for i in result.items]
        except Exception as e:
            self.logger.error(f"Error while invoking LLM: {e}")
            return []
