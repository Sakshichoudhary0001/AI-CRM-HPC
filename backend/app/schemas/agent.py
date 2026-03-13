"""Agent and Chat Pydantic schemas."""
from typing import Optional, List, Dict, Any, Literal
from pydantic import BaseModel

class ChatMessage(BaseModel):
    role: Literal["user", "assistant", "system"]
    content: str

class ChatRequest(BaseModel):
    message: str
    hcp_id: Optional[int] = None
    session_id: Optional[str] = None
    context: Optional[Dict[str, Any]] = None

class ToolCall(BaseModel):
    tool_name: str
    arguments: Dict[str, Any]
    result: Optional[Any] = None
    success: bool = True

class ChatResponse(BaseModel):
    response: str
    session_id: str
    tools_used: Optional[List[ToolCall]] = None
    interaction_created: Optional[int] = None
    suggestions: Optional[List[str]] = None

class ProcessRequest(BaseModel):
    text: str
    task: Literal["enrich", "analyze", "summarize", "extract"]

class ProcessResponse(BaseModel):
    task: str
    result: Dict[str, Any]
    processing_time_ms: int
