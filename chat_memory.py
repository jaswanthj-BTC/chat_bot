

import json
import os
import uuid

MEMORY_FILE = "chat_memory.json"

def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return {"sessions": []}

    with open(MEMORY_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_memory(data):
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

def new_session():
    memory = load_memory()
    sid = str(uuid.uuid4())
    memory["sessions"].append({
        "session_id": sid,
        "chat": []
    })
    save_memory(memory)
    return sid

def add_message(session_id, role, content):
    memory = load_memory()
    for s in memory["sessions"]:
        if s["session_id"] == session_id:
            s["chat"].append({
                "role": role,
                "content": content
            })
            save_memory(memory)
            return

def get_history(session_id):
    memory = load_memory()
    for s in memory["sessions"]:
        if s["session_id"] == session_id:
            return s["chat"]
    return []
