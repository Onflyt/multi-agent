import os
import uuid
from contextlib import asynccontextmanager
from typing import Dict, List

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .schemas import ChatRequest, ChatResponse, HealthResponse
from .agents import create_all, get_agent_names


threads: Dict[str, dict] = {}


@asynccontextmanager
async def lifespan(app: FastAPI):
    use_ollama = os.getenv("USE_OLLAMA", "").lower() in ("1", "true", "yes")
    if not use_ollama and not os.getenv("OPENAI_API_KEY"):
        print("WARNING: Set OPENAI_API_KEY or USE_OLLAMA=1")
    yield


app = FastAPI(
    title="Onflyt Multi-Agent",
    description="Multi-agent team: Orchestrator coordinates Planner, Searcher, Writer",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", response_model=HealthResponse)
async def health():
    return HealthResponse(
        status="healthy",
        model=os.getenv("MODEL", "gpt-4o"),
        agents=get_agent_names(),
    )


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    from agents import Runner, MessageOutputItem, ItemHelpers
    
    thread_id = request.thread_id or str(uuid.uuid4())

    if thread_id not in threads:
        threads[thread_id] = {"steps": [], "result": ""}

    agents = create_all()
    steps = []
    final_result = ""

    try:
        # Run orchestrator - it delegates to specialist agents as tools
        result = await Runner.run(
            agents["orchestrator"],
            request.task
        )
        
        # Collect tool calls (what agents were invoked)
        for item in result.new_items:
            if isinstance(item, MessageOutputItem):
                text = ItemHelpers.text_message_output(item)
                if text:
                    steps.append({"type": "agent_output", "content": text})
        
        final_result = str(result.final_output)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    threads[thread_id] = {"steps": steps, "result": final_result}

    return ChatResponse(result=final_result, steps=steps, thread_id=thread_id)


@app.get("/chat/{thread_id}")
async def get_result(thread_id: str):
    if thread_id not in threads:
        raise HTTPException(status_code=404, detail="Thread not found")
    return {"thread_id": thread_id, **threads[thread_id]}
