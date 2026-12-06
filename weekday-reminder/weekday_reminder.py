#!/usr/bin/env python3
"""Weekday Reminder - a list of things that can only be done during business hours.

Usage:
    python weekday_reminder.py                 Open the list window (add / remove items)
    python weekday_reminder.py add "Call bank" Add an item from the command line
    python weekday_reminder.py list            Print the list
    python weekday_reminder.py popup           Show the big red popup right now
    python weekday_reminder.py watch           Run in the background; pops up Monday at 10:00 AM

Only needs Python 3 (tkinter is built in).  The list is stored in
~/.weekday_reminder.json so it survives restarts.
"""
import datetime as dt
import json
import sys
import time
from pathlib import Path

import tkinter as tk
from tkinter import font as tkfont

DATA = Path.home() / ".weekday_reminder.json"
POPUP_DAY = 0      # Monday (Mon=0 ... Sun=6)
POPUP_HOUR = 10    # 10 AM local time


def load():
    if DATA.exists():
        try:
            return json.loads(DATA.read_text())
        except Exception:
            pass
    return {"items": [], "last_popup": ""}


def save(d):
    DATA.write_text(json.dumps(d, indent=2))


def add_item(text):
    text = text.strip()
    if text:
        d = load()
        d["items"].append(text)
        save(d)


# ---------------------------------------------------------------- popup
def show_popup():
    items = load()["items"]
    if not items:
        return
    root = tk.Tk()
    root.title("REMEMBER")
    root.configure(bg="#cc0000")
    root.attributes("-topmost", True)
    sw, sh = root.winfo_screenwidth(), root.winfo_screenheight()
    w, h = int(sw * 0.7), int(sh * 0.7)
    root.geometry(f"{w}x{h}+{(sw - w) // 2}+{(sh - h) // 2}")
    root.overrideredirect(True)  # borderless, so our own X is the close button

    # X button in the top right corner
    close = tk.Button(root, text="✕", command=root.destroy,
                      font=("Helvetica", 22, "bold"), fg="white", bg="#990000",
                      activebackground="#660000", activeforeground="white",
                      bd=0, padx=14, pady=4, cursor="hand2")
    close.place(relx=1.0, x=-10, y=10, anchor="ne")
    root.bind("<Escape>", lambda e: root.destroy())

    tk.Label(root, text="REMEMBER - DO THESE TODAY", bg="#cc0000", fg="white",
             font=("Helvetica", 30, "bold")).pack(pady=(30, 10))

    # Word-wrapped, scrollable text at a readable size
    body = tk.Text(root, wrap="word", bg="#cc0000", fg="white", bd=0,
                   highlightthickness=0, font=("Helvetica", 20),
                   padx=40, pady=10, spacing1=6, spacing3=6)
    body.pack(fill="both", expand=True, padx=20, pady=(0, 30))
    body.insert("end", "\n".join(f"• {i}" for i in items))
    body.configure(state="disabled")

    root.focus_force()
    root.mainloop()


# ---------------------------------------------------------------- list window
def show_list():
    root = tk.Tk()
    root.title("Weekday To-Do List")
    root.geometry("520x480")

    lb = tk.Listbox(root, font=("Helvetica", 14), activestyle="none")
    lb.pack(fill="both", expand=True, padx=10, pady=10)

    def refresh():
        lb.delete(0, "end")
        for i in load()["items"]:
            lb.insert("end", i)

    row = tk.Frame(root)
    row.pack(fill="x", padx=10)
    entry = tk.Entry(row, font=("Helvetica", 14))
    entry.pack(side="left", fill="x", expand=True)

    def on_add(_=None):
        add_item(entry.get())
        entry.delete(0, "end")
        refresh()

    def on_remove():
        sel = lb.curselection()
        if sel:
            d = load()
            d["items"].pop(sel[0])
            save(d)
            refresh()

    entry.bind("<Return>", on_add)
    tk.Button(row, text="Add", command=on_add).pack(side="left", padx=4)
    btns = tk.Frame(root)
    btns.pack(fill="x", padx=10, pady=10)
    tk.Button(btns, text="Remove selected (done)", command=on_remove).pack(side="left")
    tk.Button(btns, text="Preview popup", command=show_popup).pack(side="right")

    refresh()
    entry.focus()
    root.mainloop()


# ---------------------------------------------------------------- background watcher
def watch():
    while True:
        now = dt.datetime.now()
        today = now.date().isoformat()
        d = load()
        if (now.weekday() == POPUP_DAY and now.hour >= POPUP_HOUR
                and d.get("last_popup") != today):
            d["last_popup"] = today
            save(d)
            show_popup()
        time.sleep(30)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "add":
        add_item(" ".join(sys.argv[2:]))
        print("Added.")
    elif cmd == "list":
        for n, i in enumerate(load()["items"], 1):
            print(f"{n}. {i}")
    elif cmd == "popup":
        show_popup()
    elif cmd == "watch":
        watch()
    else:
        show_list()
