import os
from agents import Agent, WebSearchTool
from .model import create_model


def create_searcher() -> Agent:
    use_ollama = os.getenv("USE_OLLAMA", "").lower() in ("1", "true", "yes")
    tools = [] if use_ollama else [WebSearchTool()]

    return Agent(
        name="searcher",
        instructions="You are a research specialist. Find and summarize relevant information for the given task. "
                    "Provide clear, factual summaries.",
        model=create_model(),
        tools=tools,
    )
