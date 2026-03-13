"""LangGraph agent graph definition."""
from typing import Literal
from langgraph.graph import StateGraph, END
from sqlalchemy.orm import Session
from app.agent.state import AgentState, INTENTS
from app.agent.tools import log_interaction_tool, edit_interaction_tool, get_hcp_profile_tool, schedule_followup_tool, search_products_tool, analyze_sentiment_tool
from app.services.llm_service import LLMService

def create_agent_graph(db: Session):
    llm_service = LLMService()
    tools = {
        "log_interaction": lambda args: log_interaction_tool(db, args),
        "edit_interaction": lambda args: edit_interaction_tool(db, args),
        "get_hcp_profile": lambda args: get_hcp_profile_tool(db, args),
        "schedule_followup": lambda args: schedule_followup_tool(db, args),
        "search_products": lambda args: search_products_tool(db, args),
        "analyze_sentiment": lambda args: analyze_sentiment_tool(llm_service, args)
    }

    async def process_input(state: AgentState) -> AgentState:
        state["needs_tool"] = False
        return state

    async def determine_intent(state: AgentState) -> AgentState:
        messages = state.get("messages", [])
        if not messages:
            state["intent"] = "general_chat"
            return state
        user_message = messages[-1].get("content", "").lower()
        detected = "general_chat"
        for intent, keywords in INTENTS.items():
            if any(k in user_message for k in keywords):
                detected = intent
                break
        state["intent"] = detected
        state["needs_tool"] = detected != "general_chat"
        if state["needs_tool"]:
            state["selected_tool"] = detected
            state["tool_args"] = {"hcp_id": state.get("current_hcp_id"), "text": user_message}
        return state

    async def execute_tool(state: AgentState) -> AgentState:
        if not state.get("needs_tool"):
            return state
        tool_name = state["selected_tool"]
        tool_args = state.get("tool_args", {})
        try:
            result = await tools[tool_name](tool_args)
            state["tools_called"] = state.get("tools_called", []) + [{"tool_name": tool_name, "arguments": tool_args, "result": result, "success": True}]
            state["context"]["last_tool_result"] = result
            if tool_name == "log_interaction" and result.get("interaction_id"):
                state["pending_interaction"] = {"saved_id": result["interaction_id"]}
        except Exception as e:
            state["tools_called"] = state.get("tools_called", []) + [{"tool_name": tool_name, "error": str(e), "success": False}]
        return state

    async def generate_response(state: AgentState) -> AgentState:
        messages = state.get("messages", [])
        context = state.get("context", {})
        user_message = messages[-1].get("content", "") if messages else ""
        response = await llm_service.generate_response(user_message, context, messages[:-1])
        state["messages"] = messages + [{"role": "assistant", "content": response}]
        return state

    def should_execute_tool(state: AgentState) -> Literal["execute_tool", "generate_response"]:
        return "execute_tool" if state.get("needs_tool") else "generate_response"

    workflow = StateGraph(AgentState)
    workflow.add_node("process_input", process_input)
    workflow.add_node("determine_intent", determine_intent)
    workflow.add_node("execute_tool", execute_tool)
    workflow.add_node("generate_response", generate_response)
    workflow.set_entry_point("process_input")
    workflow.add_edge("process_input", "determine_intent")
    workflow.add_conditional_edges("determine_intent", should_execute_tool, {"execute_tool": "execute_tool", "generate_response": "generate_response"})
    workflow.add_edge("execute_tool", "generate_response")
    workflow.add_edge("generate_response", END)
    return workflow.compile()
