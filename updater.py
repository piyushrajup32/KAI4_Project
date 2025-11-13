# updater.py
# Simple safe updater: compares local version with remote GitHub raw file.
import os
import subprocess
import urllib.request

# ==== CONFIGURE THESE ====
# public raw URL to version.txt on your GitHub (change <user> and <repo>)
REMOTE_VERSION_URL = "https://raw.githubusercontent.com/piyushrajup32/KAI4_Project/main/version.txt"
PROJECT_PATH = os.getcwd()
GIT_REMOTE = "origin"
# =========================

LOCAL_VERSION_FILE = os.path.join(PROJECT_PATH, "version.txt")

def read_local_version():
    if not os.path.exists(LOCAL_VERSION_FILE):
        return 0
    with open(LOCAL_VERSION_FILE, "r", encoding="utf-8") as f:
        try:
            return int(f.read().strip())
        except:
            return 0

def read_remote_version():
    try:
        with urllib.request.urlopen(REMOTE_VERSION_URL, timeout=10) as r:
            txt = r.read().decode("utf-8").strip()
            return int(txt)
    except Exception as e:
        print("Could not fetch remote version:", e)
        return None

def run_command(cmd_list, cwd=PROJECT_PATH):
    print("Running:", " ".join(cmd_list))
    proc = subprocess.run(cmd_list, cwd=cwd, shell=False)
    return proc.returncode == 0

def do_update():
    # This will perform a git pull and install requirements (if any)
    # WARNING: This runs commands on your PC - accept only for repos you trust.
    ok = run_command(["git", "pull", GIT_REMOTE, "main"])
    if not ok:
        print("git pull failed.")
        return False
    # If you maintain requirements.txt in the repo, install it
    req = os.path.join(PROJECT_PATH, "requirements.txt")
    if os.path.exists(req):
        run_command([os.path.join(PROJECT_PATH, "venv", "Scripts", "python.exe"), "-m", "pip", "install", "-r", "requirements.txt"])
    print("Update completed.")
    return True

def check_and_prompt_update(ask_user_callback):
    # ask_user_callback(prompt)->bool should ask user and return True to proceed
    local_v = read_local_version()
    remote_v = read_remote_version()
    if remote_v is None:
        print("No remote version available.")
        return False
    print("Local version:", local_v, "Remote version:", remote_v)
    if remote_v > local_v:
        prompt = f"A new KAI update is available (v{remote_v}). Do you want to update now? (yes/no)"
        if ask_user_callback(prompt):
            success = do_update()
            if success:
                # update local version file to remote number
                with open(LOCAL_VERSION_FILE, "w", encoding="utf-8") as f:
                    f.write(str(remote_v))
            return success
    return False

if __name__ == "__main__":
    def console_ask(prompt):
        ans = input(prompt + " ")
        return ans.strip().lower() in ("y","yes")
    check_and_prompt_update(console_ask)
