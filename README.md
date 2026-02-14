# 🚀 Work OS: Stateful Execution Agent
### **AI Engineering Finalist Technical Submission**

**Developed by:** Abhay Sengar   
**Role:** AI Engineering Intern Finalist

---

## 🌐 Live Demo
You can access the live, hosted version of this agent here:  
👉 **[https://workelate-stateful-agent-submission.streamlit.app/](https://workelate-stateful-agent-submission.streamlit.app/)**

---

## 📦 Project Structure
* **app.py**: Streamlit frontend with thread management and live memory visualization.
* **graph.py**: The state machine logic using `StateGraph` and `MemorySaver`.
* **nodes.py**: The functional logic for planning, executing, and state updates.
* **state.py**: Definition of the `AgentState` schema.
* **utils.py**: Tracing and logging utilities for decision history transparency.

---

## ⚡ Quick Start Guide

Follow these steps to deploy and test the agent locally.

### 1. Clone the Repository
```
git clone <your-repository-link-here>
cd workelate_agent
```

### 2. Initialize Virtual Environment
It is recommended to use Python 3.12 for optimal performance and compatibility.
```
python -m venv venv

# Activate on Windows:
.\venv\Scripts\activate

# Activate on macOS/Linux:
source venv/bin/activate
```

### 3. Configure API Credentials
Create a ```.env``` file in the root directory and add your Groq API Key.
```
echo "GROQ_API_KEY=your_gsk_key_here" > .env
```

### 4. Install Dependencies
```
pip install -r requirements.txt
```

### 5. Launch the Work OS Interface
```
streamlit run app.py
```

## 📝 Thought Process & Reflection

### **What confused you?**
The primary challenge was ensuring strict state synchronization between the **LangGraph orchestrator** and the **Streamlit frontend**. Managing a `TypedDict` state across a streaming interface required implementing defensive `.get()` methods and ensuring that the `memory_ledger` keys were perfectly aligned across all functional nodes to avoid `KeyErrors` during runtime.

### **What would you change about the task?**
I would introduce a **Human-in-the-loop (HITL)** validation node. In an enterprise Work OS environment, the agent should propose a 3-step plan and pause for user approval before proceeding to the execution phase. This would ensure higher operational accuracy for complex SaaS specifications.

### **What blocker ate most time?**
Implementing **Thread-based Persistence**. Moving from a single-session chatbot to a multi-thread "Work OS" that generates automated titles and allows users to jump between previous conversation states required deep integration with LangGraph's checkpointer logic and Streamlit’s `session_state`.

---

## 📦 Project Structure
* **app.py**: Streamlit frontend with thread management and live memory visualization.
* **graph.py**: The state machine logic using `StateGraph` and `MemorySaver`.
* **nodes.py**: The functional logic for planning, executing, and state updates.
* **state.py**: Definition of the `AgentState` schema.
* **utils.py**: Tracing and logging utilities for decision history transparency.

---
**Submission Date:** February 15, 2026  
**Candidate:** Abhay Sengar | AI Engineering Finalist
