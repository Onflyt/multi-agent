from typing import Optional, List
from pydantic import BaseModel


class ChatRequest(BaseModel):
    task: str
    thread_id: Optional[str] = None


class ChatResponse(BaseModel):
    result: str
    steps: List[dict]
    thread_id: str


class HealthResponse(BaseModel):
    status: str
    model: str
    agents: List[str]
