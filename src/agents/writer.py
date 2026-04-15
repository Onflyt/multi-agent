from agents import Agent
from .model import create_model


def create_writer() -> Agent:
    return Agent(
        name="writer",
        instructions="You are a content writer. Based on the research provided, "
                    "write a clear, well-structured response.",
        model=create_model(),
    )
