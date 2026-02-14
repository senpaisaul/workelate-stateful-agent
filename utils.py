import json
from datetime import datetime

def trace_decision(node: str, action: str, reasoning: str):
    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "node": node,
        "action": action,
        "reasoning": reasoning
    }
    with open("decision_trace.json", "a") as f:
        f.write(json.dumps(log_entry) + "\n")
    return reasoning