# src/app/agents/intention_classifier_agent.py

from typing import List
from pydantic import BaseModel, Field
from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from langchain.agents.structured_output import ToolStrategy

from config import model_config
from logger import get_logger


class ShoppingItem(BaseModel):
    producto: str = Field(description="Generic product name in Spanish, e.g., 'leche', 'pan', 'arroz'.")
    cantidad: float = Field(description="Quantity requested by the user. Default to 1 if missing.")
    unidad: str = Field(description="Unit of measure (e.g., 'litros', 'barra', 'kg'). Empty string if missing.")


class ShoppingList(BaseModel):
    items: List[ShoppingItem]


class IntentionClassifier:
    def __init__(self):
        self.logger = get_logger(name=self.__class__.__name__)

        model = ChatOllama(model=model_config.model_name, temperature=0)

        system_prompt = (
            "You are an expert grocery assistant.\n"
            "Read a shopping request written in Spanish and extract ONLY the items the user wants to buy.\n"
            "Normalize:\n"
            " - producto: generic Spanish name (e.g., 'leche', 'pan', 'arroz')\n"
            " - cantidad: numeric (default 1 if missing)\n"
            " - unidad: unit (e.g., 'litros', 'barra', 'kg'); empty string if missing\n\n"
            "Return your answer using the ShoppingList schema."
        )

        self.agent = create_agent(
            model=model,
            tools=[],
            system_prompt=system_prompt,
            response_format=ToolStrategy(ShoppingList),
        )

        self.logger.info(f"Initialized LangChain Agent with model: {model_config.model_name}")

    def chat(self, text: str):
        self.logger.info("Received input text for classification.")

        result = self.agent.invoke(
            {"messages": [{"role": "user", "content": f"User request: {text}"}]}
        )

        structured = result.get("structured_response")
        if not structured:
            self.logger.warning("No structured response returned by the agent.")
            return []

        try:
            items = [item.dict() for item in structured.items]
        except AttributeError:
            self.logger.error("Structured response has unexpected format.")
            return []

        self.logger.info(f"Parsed {len(items)} items successfully.")
        return items
