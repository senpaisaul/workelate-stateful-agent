import streamlit as st
import uuid
from graph import agent_app
from langchain_core.messages import HumanMessage

st.set_page_config(page_title="WorkElate Agent | Abhay Sengar", layout="wide")
st.title("🚀 Stateful Work OS")

# Thread and Session Management
if "chat_sessions" not in st.session_state:
    st.session_state.chat_sessions = {}
if "current_thread_id" not in st.session_state:
    st.session_state.current_thread_id = str(uuid.uuid4())[:8]

with st.sidebar:
    st.header("📂 Conversation Log")
    if st.button("+ New Chat"):
        st.session_state.current_thread_id = str(uuid.uuid4())[:8]
        st.rerun()

    st.write("---")
    # FIX: Robust sidebar navigation
    for tid, data in st.session_state.chat_sessions.items():
        # Safeguard: Ensure label is always a string to prevent TypeError
        raw_title = data.get("chat_title")
        display_name = str(raw_title) if raw_title else f"Thread: {tid}"
        
        label = display_name
        if tid == st.session_state.current_thread_id:
            label = f"👉 {label} (Active)"
            
        # FIX: Added unique key to avoid Streamlit DuplicateWidgetID
        if st.button(label, key=f"select_{tid}"):
            st.session_state.current_thread_id = tid
            st.rerun()

    st.write("---")
    st.header("🧠 Live State Ledger")
    # Fetch current session memory
    curr_session = st.session_state.chat_sessions.get(st.session_state.current_thread_id, {})
    ledger_data = curr_session.get("ledger", {"User": "Abhay Sengar", "Status": "Finalist"})
    st.json(ledger_data)

# Load current session data with fallback defaults
session = st.session_state.chat_sessions.setdefault(st.session_state.current_thread_id, 
    {"messages": [], "ledger": {"User": "Abhay Sengar", "Status": "Finalist"}, "chat_title": None})

# Display Chat History
for msg in session["messages"]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# --- EXECUTION LOOP ---
if prompt := st.chat_input("Enter project instructions..."):
    session["messages"].append({"role": "user", "content": prompt})
    with st.chat_message("user"): 
        st.markdown(prompt)

    with st.chat_message("assistant"):
        status = st.status(f"Thread [{st.session_state.current_thread_id}] Processing...", expanded=True)
        config = {"configurable": {"thread_id": st.session_state.current_thread_id}}
        
        inputs = {
            "messages": [HumanMessage(content=prompt)],
            "plan": [],
            "memory_ledger": session["ledger"],
            "current_step": 0,
            "is_finished": False
        }

        final_msg = ""
        # Stream output from the LangGraph orchestrator
        for output in agent_app.stream(inputs, config=config):
            for node, update in output.items():
                status.write(f"⚙️ **{node.upper()}** layer active...")
                
                # Update Chat UI
                if "messages" in update:
                    final_msg = update['messages'][-1].content
                    st.write(final_msg)
                
                # Update Session Metadata (Titles and Memory)
                if "chat_title" in update:
                    session["chat_title"] = update["chat_title"]
                
                if "memory_ledger" in update:
                    session["ledger"].update(update["memory_ledger"])

        status.update(label="Sync Complete ✅", state="complete", expanded=False)
        session["messages"].append({"role": "assistant", "content": final_msg})
