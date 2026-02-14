from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver # Persistence
from state import AgentState
from nodes import planner_node, executor_node, memory_node

def router(state: AgentState):
    if state.get("is_finished") or state['current_step'] >= len(state['plan']):
        return END
    return "executor"

builder = StateGraph(AgentState)
builder.add_node("planner", planner_node)
builder.add_node("executor", executor_node)
builder.add_node("memory", memory_node)

builder.add_edge(START, "planner")
builder.add_edge("planner", "executor")
builder.add_edge("executor", "memory")
builder.add_conditional_edges("memory", router)

# MemorySaver enables thread resumption/time-travel
checkpointer = MemorySaver()
agent_app = builder.compile(checkpointer=checkpointer)