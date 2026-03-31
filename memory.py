import json
import os

DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)


def get_memory_file(user_id):
    return os.path.join(DATA_DIR, f"{user_id}.json")


def load_memory(user_id):
    file = get_memory_file(user_id)

    if not os.path.exists(file):
        with open(file, "w", encoding="utf-8") as f:
            json.dump({"profile": {}, "events": []}, f)

    with open(file, "r", encoding="utf-8") as f:
        return json.load(f)


def save_memory(user_id, memory):
    file = get_memory_file(user_id)
    with open(file, "w", encoding="utf-8") as f:
        json.dump(memory, f, ensure_ascii=False, indent=2)


def add_profile_memory(user_id, key, value):
    memory = load_memory(user_id)
    memory["profile"][key] = value
    save_memory(user_id, memory)


def add_event_memory(user_id, event):
    memory = load_memory(user_id)
    memory["events"].append(event)
    memory["events"] = memory["events"][-10:]
    save_memory(user_id, memory)


def get_memory_text(user_id):
    memory = load_memory(user_id)

    profile_text = ""
    for k, v in memory["profile"].items():
        profile_text += f"{k}: {v}\n"

    events_text = ""
    for e in memory["events"]:
        events_text += f"- {e}\n"

    return f"""
用户信息：
{profile_text}

最近发生的事情：
{events_text}
"""