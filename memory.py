# # from collections import defaultdict
# #
# # # session_id -> list of messages
# # chat_memory = defaultdict(list)
# #
# # def add_message(session_id, role, content):
# #     chat_memory[session_id].append({
# #         "role": role,
# #         "content": content
# #     })
# #
# # def get_history(session_id):
# #     return chat_memory[session_id]
#
#
# import json
# import os
# import uuid
#
# MEMORY_FILE = "chat_memory.json"
#
# def load_memory():
#     if not os.path.exists(MEMORY_FILE):
#         return {"sessions": []}
#
#     with open(MEMORY_FILE, "r", encoding="utf-8") as f:
#         return json.load(f)
#
# def save_memory(data):
#     with open(MEMORY_FILE, "w", encoding="utf-8") as f:
#         json.dump(data, f, indent=2)
#
# def new_session():
#     memory = load_memory()
#     session_id = str(uuid.uuid4())
#     memory["sessions"].append({"session_id": session_id, "chat": []})
#     save_memory(memory)
#     return session_id
#
# def add_message(session_id, role, text):
#     memory = load_memory()
#     for s in memory["sessions"]:
#         if s["session_id"] == session_id:
#             s["chat"].append(f"{role}: {text}")
#             break
#     save_memory(memory)
#
# def get_history(session_id):
#     memory = load_memory()
#     for s in memory["sessions"]:
#         if s["session_id"] == session_id:
#             return "\n".join(s["chat"])
#     return ""

import json
import os
import uuid

MEMORY_FILE = "chat_memory.json"

def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return {"sessions": []}
    return json.load(open(MEMORY_FILE, "r", encoding="utf-8"))

def save_memory(data):
    json.dump(data, open(MEMORY_FILE, "w", encoding="utf-8"), indent=4)

def new_session():
    memory = load_memory()
    sid = str(uuid.uuid4())
    memory["sessions"].append({"session_id": sid, "chat": []})
    save_memory(memory)
    return sid

def add_message(session_id, role, content):
    memory = load_memory()
    for s in memory["sessions"]:
        if s["session_id"] == session_id:
            s["chat"].append(f"{role}: {content}")
            break
    save_memory(memory)

def get_history(session_id, limit=6):
    memory = load_memory()
    for s in memory["sessions"]:
        if s["session_id"] == session_id:
            return "\n".join(s["chat"][-limit:])
    return ""

