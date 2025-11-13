# memory_manager.py
# Simple JSON memory manager for KAI 4.0
import json
import os
from typing import Any, Dict

MEMORY_FILE = os.path.join(os.getcwd(), "memory.json")

# Ensure the memory file exists with defaults
DEFAULT_MEMORY = {
    "owner_name": "Piyush Boss",
    "assistant_name": "KAI",
    "language": "auto",
    "gender": "female",
    "favorites": {},        # place to store e.g. music, food
    "settings": {},         # other small settings
}

def ensure_memory_file():
    if not os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "w", encoding="utf-8") as f:
            json.dump(DEFAULT_MEMORY, f, indent=2, ensure_ascii=False)

def load_memory() -> Dict[str, Any]:
    ensure_memory_file()
    with open(MEMORY_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_memory(mem: Dict[str, Any]) -> None:
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(mem, f, indent=2, ensure_ascii=False)

# Convenience helpers
def get(key: str, default=None):
    mem = load_memory()
    return mem.get(key, default)

def set_key(key: str, value: Any):
    mem = load_memory()
    mem[key] = value
    save_memory(mem)

def set_nested(category: str, key: str, value: Any):
    mem = load_memory()
    if category not in mem:
        mem[category] = {}
    mem[category][key] = value
    save_memory(mem)

def remove_key(key: str):
    mem = load_memory()
    if key in mem:
        del mem[key]
        save_memory(mem)

def show_memory():
    mem = load_memory()
    return mem
