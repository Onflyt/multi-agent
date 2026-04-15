import os
from agents.models.openai_chatcompletions import OpenAIChatCompletionsModel
from openai import AsyncOpenAI


def create_client():
    if os.getenv("USE_OLLAMA", "").lower() in ("1", "true", "yes"):
        return AsyncOpenAI(
            base_url=os.getenv("OLLAMA_HOST", "http://localhost:11434/v1"),
            api_key="ollama",
        )
    elif os.getenv("OPENAI_API_KEY"):
        return AsyncOpenAI()
    else:
        raise ValueError("Set OPENAI_API_KEY or USE_OLLAMA=1")


def create_model():
    client = create_client()
    
    if os.getenv("USE_OLLAMA", "").lower() in ("1", "true", "yes"):
        model_name = os.getenv("MODEL", "qwen2.5:3b")
    else:
        model_name = os.getenv("MODEL", "gpt-4o")

    return OpenAIChatCompletionsModel(model=model_name, openai_client=client)
