"""Agent state definition."""
from typing import TypedDict, List, Dict, Any, Optional

class AgentState(TypedDict):
    messages: List[Dict[str, str]]
    current_hcp_id: Optional[int]
    pending_interaction: Optional[Dict[str, Any]]
    tools_called: List[Dict[str, Any]]
    intent: Optional[str]
    context: Dict[str, Any]
    needs_tool: bool
    selected_tool: Optional[str]
    tool_args: Optional[Dict[str, Any]]

INTENTS = {
    "log_interaction": ["log", "record", "save", "met with", "spoke to"],
    "edit_interaction": ["edit", "update", "change", "modify"],
    "get_hcp_profile": ["profile", "info about", "tell me about", "who is"],
    "schedule_followup": ["schedule", "follow up", "remind", "book"],
    "search_products": ["product", "drug", "medication"],
    "analyze_sentiment": ["sentiment", "how did it go", "feeling"],
    "general_chat": []
}
