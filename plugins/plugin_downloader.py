# plugin_downloader.py
import os
import urllib.request
import json
from tkinter import messagebox

GITHUB_BASE = "https://raw.githubusercontent.com/<piyushrajup32>/KAI4_Project/main/"

PLUGIN_INDEX_URL = GITHUB_BASE + "plugins/plugins_repository.json"

LOCAL_PLUGIN_FOLDER = "plugins"

def download_file(file_path):
    """Download one plugin file from GitHub"""
    url = GITHUB_BASE + file_path
    local_path = os.path.join(LOCAL_PLUGIN_FOLDER, os.path.basename(file_path))

    try:
        urllib.request.urlretrieve(url, local_path)
        return True
    except:
        return False


def check_and_download_new_features():
    """Checks GitHub for new plugin features and downloads them"""
    if not os.path.exists(LOCAL_PLUGIN_FOLDER):
        os.makedirs(LOCAL_PLUGIN_FOLDER)

    try:
        with urllib.request.urlopen(PLUGIN_INDEX_URL) as req:
            repo_data = json.loads(req.read().decode("utf-8"))
    except Exception as e:
        messagebox.showerror("KAI Plugin Error", f"Could not reach plugin server:\n{e}")
        return

    new_features = list(repo_data.get("features", {}).keys())

    # Ask user
    msg = "New features available:\n\n" + "\n".join(new_features) + "\n\nDownload them now?"
    confirm = messagebox.askyesno("KAI New Features", msg)
    if not confirm:
        return

    success_list = []
    fail_list = []

    # Download each feature file
    for feature, info in repo_data["features"].items():
        for file_path in info["files"]:
            if download_file(file_path):
                success_list.append(feature)
            else:
                fail_list.append(feature)

    summary = "Downloaded:\n" + "\n".join(success_list)
    if fail_list:
        summary += "\n\nFailed:\n" + "\n".join(fail_list)

    messagebox.showinfo("KAI Feature Update", summary)
