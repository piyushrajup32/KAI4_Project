import os

gif_path = r"C:\Users\piyus\Desktop\KAI4_Project\robot.gif"   # replace if needed
print("Current folder:", os.getcwd())
print("Exists:", os.path.exists(gif_path))
print("Readable:", os.access(gif_path, os.R_OK))
print("Filename repr:", repr(gif_path))
