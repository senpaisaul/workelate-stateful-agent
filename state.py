from typing import Annotated, List, Dict
from typing_extensions import TypedDict
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages

class AgentState(TypedDict):
    messages: Annotated[List[BaseMessage], add_messages] # Persistent chat history
    plan: List[str] # Dynamic task breakdown
    memory_ledger: Dict[str, str] # Long-term context storage
    current_step: int 
    is_finished: bool
    chat_title: str # For the sidebar summary