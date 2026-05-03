import os
import time
import threading
import tkinter as tk
from tkinter import messagebox, filedialog

CONFIG_FILE = "config.txt"

def load_config():
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "r") as f:
            path = f.read().strip()
            if os.path.exists(path):
                return path
    return os.path.join(os.path.expanduser("~"), "Downloads")

def save_config(path):
    with open(CONFIG_FILE, "w") as f:
        f.write(path)

DOWNLOAD_DIR = load_config()
running = False

def get_latest_part():
    try:
        parts = [f for f in os.listdir(DOWNLOAD_DIR) if f.endswith(".part") or f.endswith(".crdownload")]
        if not parts:
            return None
        parts.sort(key=lambda f: os.path.getmtime(os.path.join(DOWNLOAD_DIR, f)), reverse=True)
        return parts[0]
    except Exception:
        return None

def format_size(size_bytes):
    if size_bytes < 1024: return f"{size_bytes} B"
    if size_bytes < 1024**2: return f"{size_bytes/1024:.2f} KB"
    if size_bytes < 1024**3: return f"{size_bytes/1024**2:.2f} MB"
    return f"{size_bytes/1024**3:.2f} GB"

def monitor():
    global running

    while running:
        part = get_latest_part()

        if part:
            part_path = os.path.join(DOWNLOAD_DIR, part)
            final_file = part.replace(".part", "").replace(".crdownload", "")
            final_path = os.path.join(DOWNLOAD_DIR, final_file)

            last_size = os.path.getsize(part_path)
            last_time = time.time()

            while os.path.exists(part_path) and running:
                time.sleep(1)
                try:
                    current_size = os.path.getsize(part_path)
                    current_time = time.time()
                    
                    diff_size = current_size - last_size
                    diff_time = current_time - last_time
                    
                    if diff_time > 0:
                        speed = diff_size / diff_time
                        status_label.config(
                            text=f"🔎 Sledujem: {final_file}\n"
                                 f"📦 Stiahnuté: {format_size(current_size)}\n"
                                 f"🚀 Rýchlosť: {format_size(speed)}/s"
                        )
                    
                    last_size = current_size
                    last_time = current_time
                except:
                    break

            if not running: break

            status_label.config(text=f"⌛ Dokončujem súbor...\n{final_file}")
            time.sleep(2)

            # Firefox/Chrome po dokončení prepíšu .part súbor - detekujeme finálny súbor
            final_candidates = [f for f in os.listdir(DOWNLOAD_DIR) 
                                if f == final_file or f == final_file.replace(".crdownload", "")]
            if not final_candidates:
                time.sleep(3)
                final_candidates = [f for f in os.listdir(DOWNLOAD_DIR) 
                                    if f == final_file or f == final_file.replace(".crdownload", "")]

            if running:
                status_label.config(text="✅ Download dokončený!\nPC sa vypne o 10 sekúnd.")
                time.sleep(10)
                if running:
                    os.system("shutdown /s /t 0")
                break

        time.sleep(2)

def start():
    global running
    if not running:
        running = True
        threading.Thread(target=monitor, daemon=True).start()
        status_label.config(text="🟢 Sledovanie spustené...\nČakám na download.")

def stop():
    global running
    running = False
    status_label.config(text="🔴 Sledovanie zastavené")

def change_dir():
    global DOWNLOAD_DIR
    new_dir = filedialog.askdirectory(initialdir=DOWNLOAD_DIR, title="Vyber priečinok na sťahovanie")
    if new_dir:
        DOWNLOAD_DIR = new_dir
        save_config(new_dir)
        dir_label.config(text=f"Priečinok: ...{DOWNLOAD_DIR[-40:]}")
        messagebox.showinfo("Nastavené", f"Priečinok bol zmenený na:\n{DOWNLOAD_DIR}")

def close_app():
    global running
    running = False
    root.destroy()

def start_drag(event):
    global drag_x, drag_y
    drag_x = event.x
    drag_y = event.y

def do_drag(event):
    deltax = event.x - drag_x
    deltay = event.y - drag_y
    x = root.winfo_x() + deltax
    y = root.winfo_y() + deltay
    root.geometry(f"+{x}+{y}")

root = tk.Tk()
root.title("Auto Shutdown")
root.geometry("480x380")
root.configure(bg="#1e1e1e")
root.overrideredirect(True)

screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
x = (screen_width - 480) // 2
y = (screen_height - 380) // 2
root.geometry(f"+{x}+{y}")

title_frame = tk.Frame(root, bg="#1e1e1e")
title_frame.pack(fill="x")
title_frame.bind("<Button-1>", start_drag)
title_frame.bind("<B1-Motion>", do_drag)

tk.Label(title_frame, text="Auto Shutdown", font=("Helvetica", 18, "bold"), bg="#1e1e1e", fg="#ffffff").pack(pady=10)

tk.Button(title_frame, text="✕", command=close_app, bg="#1e1e1e", fg="#888888", font=("Helvetica", 12), bd=0, padx=10, pady=2).place(x=445, y=5)

dir_label = tk.Label(root, text=f"Priečinok: ...{DOWNLOAD_DIR[-40:]}", font=("Helvetica", 9), bg="#1e1e1e", fg="#888888")
dir_label.pack()

tk.Button(root, text="Zmeniť priečinok", command=change_dir, bg="#3d3d3d", fg="#ffffff", font=("Helvetica", 9)).pack(pady=5)

status_label = tk.Label(root, text="Neaktívne", font=("Helvetica", 11), bg="#1e1e1e", fg="#ffffff", height=5, wraplength=430, justify="center")
status_label.pack(pady=10)

tk.Button(root, text="START", command=start, bg="#28a745", fg="white", width=25, height=2, font=("Helvetica", 10, "bold")).pack(pady=5)
tk.Button(root, text="STOP", command=stop, bg="#dc3545", fg="white", width=25, height=2, font=("Helvetica", 10, "bold")).pack(pady=5)

root.mainloop()