import os
from agents import Agent
from .model import create_model
from .planner import create_planner
from .searcher import create_searcher
from .writer import create_writer


def create_orchestrator() -> Agent:
    use_ollama = os.getenv("USE_OLLAMA", "").lower() in ("1", "true", "yes")
    
    planner = create_planner()
    writer = create_writer()
    
    tools = [
        planner.as_tool(
            tool_name="plan_task",
            tool_description="Break down a complex task into clear steps",
        ),
        writer.as_tool(
            tool_name="write_response",
            tool_description="Write a clear response based on research",
        ),
    ]
    
    if not use_ollama:
        searcher = create_searcher()
        tools.append(
            searcher.as_tool(
                tool_name="research_task",
                tool_description="Research and find information about a task or topic",
            )
        )
    
    instructions = (
        "You are a research coordinator. Break down the task and synthesize the final response. "
        "Always use the provided tools to get expert help."
    )
    
    if use_ollama:
        instructions += " Note: Search is not available in local mode. Use your training knowledge."
    
    return Agent(
        name="orchestrator",
        instructions=instructions,
        model=create_model(),
        tools=tools,
    )


def create_all():
    use_ollama = os.getenv("USE_OLLAMA", "").lower() in ("1", "true", "yes")
    
    agents = {
        "orchestrator": create_orchestrator(),
        "planner": create_planner(),
        "writer": create_writer(),
    }
    
    if not use_ollama:
        agents["searcher"] = create_searcher()
    
    return agents


def get_agent_names():
    use_ollama = os.getenv("USE_OLLAMA", "").lower() in ("1", "true", "yes")
    if use_ollama:
        return ["orchestrator", "planner", "writer"]
    return ["orchestrator", "planner", "searcher", "writer"]
