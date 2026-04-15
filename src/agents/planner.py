from agents import Agent
from .model import create_model


def create_planner() -> Agent:
    return Agent(
        name="planner",
        instructions="You are a task planner. Break down complex tasks into clear, actionable steps. "
                    "Output a numbered list of steps.",
        model=create_model(),
    )
