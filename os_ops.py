import os
import subprocess as sp
import shutil
from pathlib import Path

paths = {
    'notepad': "C:\\Program Files\\Notepad++\\notepad++.exe",
    'discord': "C:\\Users\\ashut\\AppData\\Local\\Discord\\app-1.0.9003\\Discord.exe",
    'calculator': "C:\\Windows\\System32\\calc.exe"
}

def open_camera():
    sp.run('start microsoft.windows.camera:', shell=True)

def open_notepad():
    notepad_plus_plus = shutil.which("notepad++")
    if notepad_plus_plus:
        sp.Popen([notepad_plus_plus])
        return

    windows_notepad = Path(os.environ.get("WINDIR", r"C:\Windows")) / "System32" / "notepad.exe"
    sp.Popen([str(windows_notepad)])

def open_discord():
    discord_dir = Path.home() / "AppData" / "Local" / "Discord"
    candidates = sorted(discord_dir.glob("app-*"), reverse=True)
    for candidate in candidates:
        executable = candidate / "Discord.exe"
        if executable.exists():
            sp.Popen([str(executable)])
            return
    sp.Popen(["explorer.exe", "discord://"])

def open_calculator():
    sp.Popen(paths['calculator'])

def open_cmd():
    os.system('start cmd')