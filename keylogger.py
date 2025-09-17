# typing_logger.py
# Safe, explicit keystroke capture for your own use (only logs while this window is focused).
# Use responsibly and only with informed consent.

import tkinter as tk
from datetime import datetime

LOGFILE = "keystrokes.log"

def format_event(event):
    """
    Represent the key event in a readable form.
    event.char is the printable character (may be empty for special keys).
    event.keysym is the symbolic key name (e.g., Return, BackSpace, Shift_L).
    """
    char = event.char if event.char and event.char.isprintable() else ''
    keysym = event.keysym
    if char:
        return f"CHAR '{char}' (keysym={keysym})"
    else:
        return f"KEY {keysym}"

def log_key(event):
    entry = f"{datetime.now().isoformat(sep=' ', timespec='seconds')} - {format_event(event)}\n"
    with open(LOGFILE, "a", encoding="utf-8") as f:
        f.write(entry)
    # update UI listbox
    event_list.insert(0, entry.strip())

def clear_logfile():
    with open(LOGFILE, "w", encoding="utf-8") as f:
        f.write("")  # truncate
    event_list.delete(0, tk.END)

def load_logfile():
    event_list.delete(0, tk.END)
    try:
        with open(LOGFILE, "r", encoding="utf-8") as f:
            lines = f.readlines()
        for ln in reversed(lines[-100:]):  # show last 100 entries
            event_list.insert(tk.END, ln.strip())
    except FileNotFoundError:
        pass

# --- UI ---
root = tk.Tk()
root.title("Explicit Keypress Logger (window must be focused)")

frame = tk.Frame(root, padx=10, pady=10)
frame.pack(fill=tk.BOTH, expand=True)

info = tk.Label(frame, text=(
    "This program logs keys WHILE this window is focused. "
    "Only use for your own machine or with informed consent."
), wraplength=450, justify="left")
info.pack(anchor="w", pady=(0,8))

instr = tk.Label(frame, text="Click here and type (or press keys). Special keys like Enter, BackSpace are recorded.", fg="gray")
instr.pack(anchor="w")

# A text box just to capture focus and show typed text
text_box = tk.Text(frame, height=6, width=60)
text_box.pack(fill=tk.X, pady=(6,8))
text_box.insert(tk.END, "Click here and type — keystrokes will be logged (this is not hidden).\n")

# Listbox to show recent log lines
event_list = tk.Listbox(frame, height=10, width=80)
event_list.pack(fill=tk.BOTH, expand=True, pady=(6,8))

btn_frame = tk.Frame(frame)
btn_frame.pack(fill=tk.X)

clear_btn = tk.Button(btn_frame, text="Clear log file", command=clear_logfile)
clear_btn.pack(side=tk.LEFT)

load_btn = tk.Button(btn_frame, text="Reload log file", command=load_logfile)
load_btn.pack(side=tk.LEFT, padx=(6,0))

exit_btn = tk.Button(btn_frame, text="Exit", command=root.destroy)
exit_btn.pack(side=tk.RIGHT)

# Bind key events to text_box and root for convenience.
# Note: .bind on text widget will receive key events when it has focus.
text_box.bind("<Key>", log_key)
# Also bind on root so that arrow keys or other keys when widget focus is elsewhere in window may be captured:
root.bind("<Key>", log_key)

# Populate listbox with existing log contents
load_logfile()

root.mainloop()
