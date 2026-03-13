"""AI Agent chat endpoints."""
import uuid
import time
from typing import Dict, Any
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.agent import ChatRequest, ChatResponse, ProcessRequest, ProcessResponse
from app.agent.graph import create_agent_graph
from app.services.llm_service import LLMService

router = APIRouter(prefix="/agent", tags=["AI Agent"])
sessions: Dict[str, Dict[str, Any]] = {}

@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest, db: Session = Depends(get_db)):
    session_id = request.session_id or str(uuid.uuid4())
    if session_id not in sessions:
        sessions[session_id] = {"messages": [], "hcp_id": request.hcp_id, "context": {}}
    session = sessions[session_id]
    if request.hcp_id:
        session["hcp_id"] = request.hcp_id
    graph = create_agent_graph(db)
    state = {
        "messages": session["messages"] + [{"role": "user", "content": request.message}],
        "current_hcp_id": session["hcp_id"],
        "pending_interaction": None,
        "tools_called": [],
        "intent": None,
        "context": session["context"]
    }
    final_state = await graph.ainvoke(state)
    assistant_message = final_state["messages"][-1] if final_state["messages"] else {"content": "I couldn't process that."}
    session["messages"] = final_state["messages"]
    interaction_id = None
    if final_state.get("pending_interaction", {}).get("saved_id"):
        interaction_id = final_state["pending_interaction"]["saved_id"]
    return ChatResponse(
        response=assistant_message.get("content", str(assistant_message)),
        session_id=session_id,
        tools_used=final_state.get("tools_called", []),
        interaction_created=interaction_id,
        suggestions=["Log interaction", "Schedule follow-up", "View HCP profile"]
    )

@router.post("/process", response_model=ProcessResponse)
async def process_text(request: ProcessRequest):
    start_time = time.time()
    llm_service = LLMService()
    result = {}
    if request.task == "enrich":
        enrichment = await llm_service.enrich_interaction(request.text)
        result = enrichment.model_dump()
    elif request.task == "analyze":
        result = await llm_service.analyze_sentiment(request.text)
    elif request.task == "summarize":
        result = {"summary": await llm_service.summarize(request.text)}
    elif request.task == "extract":
        result = await llm_service.extract_form_data(request.text)
    else:
        raise HTTPException(status_code=400, detail=f"Unknown task: {request.task}")
    return ProcessResponse(task=request.task, result=result, processing_time_ms=int((time.time() - start_time) * 1000))
