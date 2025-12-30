import json
import os
import uuid
from logger import logger

MEMORY_FILE = "chat_memory.json"


def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return {"sessions": []}

    with open(MEMORY_FILE, "r", encoding="utf-8") as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError:
            return {"sessions": []}

    if isinstance(data, list):
        data = {"sessions": data}

    if not isinstance(data, dict):
        return {"sessions": []}

    sessions = data.get("sessions", [])

    if not isinstance(sessions, list):
        sessions = []

    clean_sessions = []
    for s in sessions:
        if isinstance(s, dict) and "session_id" in s and "chat" in s:
            if isinstance(s["chat"], list):
                clean_sessions.append(s)

    return {"sessions": clean_sessions}


def save_memory(memory_data):
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(memory_data, f, indent=4)
    logger.info(f"Memory saved. Sessions: {len(memory_data['sessions'])}")


def start_new_session(memory_data):
    session_id = str(uuid.uuid4())
    session = {
        "session_id": session_id,
        "chat": []
    }
    memory_data["sessions"].append(session)
    logger.info(f"New session started: {session_id}")
    return session_id, session["chat"]


def append_message(memory_data, session_id, role, message):
    prefix = "User" if role == "user" else "Assistant"

    for session in memory_data["sessions"]:
        if session["session_id"] == session_id:
            session["chat"].append(f"{prefix}: {message}")
            return

    logger.warning(f"Session not found: {session_id}")

#
# import json
# import os
# from logger import logger
#
# MEMORY_FILE = "chat_memory.json"
#
# def load_memory():
#     if os.path.exists(MEMORY_FILE):
#         with open(MEMORY_FILE, "r", encoding="utf-8") as f:
#             return json.load(f)
#     return {}
#
# def save_memory(memory_data):
#     with open(MEMORY_FILE, "w", encoding="utf-8") as f:
#         json.dump(memory_data, f, ensure_ascii=False, indent=4)
#
# def start_new_session(memory_data):
#     session_id = str(len(memory_data) + 1)
#     memory_data[session_id] = []
#     return session_id, memory_data
#
# def append_message(memory_data, session_id, role, content):
#     memory_data[session_id].append({"role": role, "content": content})
