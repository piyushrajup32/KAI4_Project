# test_memory.py
from memory_manager import show_memory, set_nested, get, set_key

print("Memory before:", show_memory())
set_nested("favorites", "music", "Arijit Singh")
set_key("owner_name", "Piyush Boss")
print("Music saved:", get("favorites"))
print("Memory after:", show_memory())
