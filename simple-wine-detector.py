import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import subprocess
import shutil
import os
import threading
import platform

# creates the window. okay? GOT IT? ANSWER ME!
window = tk.Tk()
window.title("simple-wine-detector")
window.geometry("1440x900")

main_frame = tk.Frame(window)
main_frame.pack(expand=True)

app_font = ("Arial", 20)

# Displays to the user the current Wine status, path, version and prefix!
wine_status = tk.Label(main_frame, text="Wine status: Not checked yet!", font=app_font)
wine_status.pack()
wine_path_label = tk.Label(main_frame, text="Wine path: Not checked yet!", font=app_font)
wine_path_label.pack()
wine_version_label = tk.Label(main_frame, text="Wine version: Not checked yet!", font=app_font)
wine_version_label.pack()
wine_prefix_label = tk.Label(main_frame, text="Wine prefix: Not checked", font=app_font)
wine_prefix_label.pack()
wine_arch_label = tk.Label(main_frame, text="Wine architecture: Not checked yet!", font=app_font)
wine_arch_label.pack()

def detect_wine():
    wine_path = shutil.which("wine")
    
    if wine_path is not None:
        wine_status.config(text="Wine detected!")
        wine_path_label.config(text=f"Wine path: {wine_path}")
    else:
        wine_status.config(text="Wine wasn't found!")
        wine_path_label.config(text="Wine path: Not found")



def detect_wine_version():
    try:
        wine_version_result = subprocess.run(
        ["wine", "--version"],
        capture_output=True,
        text=True
    )
        wine_version= wine_version_result.stdout.strip()
        wine_version_label.config(text=f"Wine version: {wine_version}")
        
    except FileNotFoundError:
        wine_status.config(text="Wine isn't installed, or it isn't in PATH.")
        wine_version_label.config(text="Wine version: Unavailable")

def detect_wine_prefix():
    wine_prefix = os.environ.get("WINEPREFIX") or os.path.expanduser("~/.wine")

    if os.path.isdir(wine_prefix):
        wine_prefix_label.config(text=f"Wine prefix: {wine_prefix}")

    else:
        wine_prefix_label.config(text="Wine prefix: Could not be found")

def detect_wine_arch():
    wine_prefix = os.environ.get("WINEPREFIX") or os.path.expanduser("~/.wine")
    system_reg = os.path.join(wine_prefix, "system.reg")

    try:
        with open(system_reg, "r", encoding="utf-8") as registry_file:
            for line in registry_file:
                if line.startswith("#arch="):
                    architecture = line.strip().split("=", 1)[1]
                    wine_arch_label.config(text=f"Wine architecture: {architecture}")
                    return

            wine_arch_label.config(text="Wine architecture: Unknown")

    except FileNotFoundError:
        wine_arch_label.config(text="Wine architecture: Unavailable")

def start_detection():
    detect_wine()
    detect_wine_version()
    detect_wine_prefix()
    detect_wine_arch()

detect_button = tk.Button(
    window,
    text="Start Wine detection",
    command=start_detection,
    width=30,
    height=2
)
detect_button.pack()

window.mainloop()



