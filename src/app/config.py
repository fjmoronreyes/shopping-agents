import os

from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv(override=True)


class DataStorageConfig(BaseModel):
    documents_path: str = os.getenv("DOCUMENTS_PATH", "./test/blabla")


class ModelConfig(BaseModel):
    #model_name: str = os.getenv("MODEL_NAME", "qwen3:0.6b")
    model_name: str = os.getenv("MODEL_NAME", "llama3.1:8b")



data_storage = DataStorageConfig()
model_config = ModelConfig()