from langchain_groq import ChatGroq
from langchain_core.messages import AIMessage
from state import AgentState

llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.1)

def planner_node(state: AgentState):
    """Decomposes the primary task into manageable steps."""
    user_req = state['messages'][-1].content
    
    # Generate 3-word summary for the sidebar
    title_res = llm.invoke(f"Summarize this in exactly 3 words: {user_req}")
    
    # Standard technical planning
    prompt = (
        "Role: Senior AI Project Architect\n"
        "Constraint: Start the output immediately. No meta-talk.\n"
        f"Task: Create a 3-step execution plan for: {user_req}"
    )
    res = llm.invoke(prompt)
    
    return {
        "plan": res.content.strip().split('\n'),
        "messages": [AIMessage(content=f"Strategizing: {res.content}")],
        "chat_title": title_res.content.strip()
    }

def executor_node(state: AgentState):
    """Executes specific task actions based on context."""
    step = state.get('current_step', 0)
    plan = state.get('plan', [])
    
    if step >= len(plan):
        return {"is_finished": True}
    
    current_task = plan[step]
    context = state.get('memory_ledger', {})
    
    # Worker-like behavior (not a chatbot)
    prompt = f"Context: {context}\nAction: {current_task}\nOutput work directly."
    res = llm.invoke(prompt)
    
    return {
        "messages": [res],
        "current_step": step + 1
    }

def memory_node(state: AgentState):
    """Retains decisions to influence future actions."""
    last_action = state['messages'][-1].content
    new_ledger = state.get('memory_ledger', {}).copy()
    
    # Heuristic: Extracting data strategy context
    if "metric" in last_action.lower():
        new_ledger["data_strategy"] = "Analytics-driven"
    
    return {"memory_ledger": new_ledger}