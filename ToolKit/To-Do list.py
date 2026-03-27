import tkinter as tk
from tkinter import ttk
from tkcalendar import DateEntry
import json
import os

# ---------------- FILE ----------------
FILE = "tasks.json"

def save_tasks():
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=4)

def load_tasks():
    if os.path.exists(FILE):
        try:
            with open(FILE, "r") as f:
                return json.load(f)
        except:
            return []
    return []

# ---------------- ROOT ----------------
root = tk.Tk()
root.title("To-Do List")
root.geometry("720x620")

# ---------------- THEMES ----------------
LIGHT = {
    "bg": "#f8fafc",
    "surface": "#ffffff",
    "text": "#0f172a",
    "muted": "#64748b",
    "primary": "#4f46e5",
    "success": "#22c55e",
    "danger": "#ef4444",
    "border": "#e2e8f0",
    "input": "#f1f5f9"
}

DARK = {
    "bg": "#020617",
    "surface": "#0f172a",
    "text": "#f8fafc",
    "muted": "#94a3b8",
    "primary": "#6366f1",
    "success": "#22c55e",
    "danger": "#ef4444",
    "border": "#1e293b",
    "input": "#1e293b"
}

dark = False
tasks = load_tasks()

# ---------------- CARD ----------------
shadow = tk.Frame(root, bg="#d1d5db")
shadow.place(relx=0.5, rely=0.5, anchor="center", width=630, height=580)

card = tk.Frame(root)
card.place(relx=0.5, rely=0.5, anchor="center", width=620, height=570)

# ---------------- HEADER ----------------
header = tk.Frame(card)
header.pack(fill="x", padx=25, pady=(15, 5))

title = tk.Label(header, text="To-Do List", font=("Segoe UI", 18, "bold"))
title.pack(side="left")

def toggle_theme():
    global dark
    dark = not dark
    apply_theme()

theme_btn = tk.Button(header, text="🌙", bd=0, command=toggle_theme)
theme_btn.pack(side="right")

# ---------------- PROGRESS ----------------
progress_bg = tk.Frame(card, height=8)
progress_bg.pack(fill="x", padx=25, pady=10)

progress_fill = tk.Frame(progress_bg, width=0)
progress_fill.pack(fill="y")

def update_progress():
    if not tasks:
        progress_fill.config(width=0)
        return
    done = sum(t["done"] for t in tasks)
    progress_fill.config(width=int(580 * (done / len(tasks))))

# ---------------- INPUT ----------------
input_frame = tk.Frame(card)
input_frame.pack(fill="x", padx=25, pady=15)

labels = []

def create_label(text, col):
    lbl = tk.Label(input_frame,
                   text=text,
                   font=("Segoe UI", 8, "bold"))
    lbl.grid(row=0, column=col, sticky="w", padx=6, pady=(0, 4))
    labels.append(lbl)

create_label("Task", 0)
create_label("Due Date", 1)
create_label("Category", 2)

task_entry = tk.Entry(input_frame, relief="flat", font=("Segoe UI", 10))
task_entry.grid(row=1, column=0, padx=6, ipadx=8, ipady=8, sticky="we")

due_entry = DateEntry(input_frame, width=12, date_pattern="yyyy-mm-dd")
due_entry.grid(row=1, column=1, padx=6, ipadx=4, ipady=4)

category = ttk.Combobox(input_frame,
                        values=["Work", "Personal", "Study"],
                        width=12)
category.set("Work")
category.grid(row=1, column=2, padx=6, ipadx=4, ipady=4)

def add_task():
    if not task_entry.get().strip():
        return

    tasks.append({
        "text": task_entry.get(),
        "due": due_entry.get(),
        "cat": category.get(),
        "done": False
    })

    task_entry.delete(0, tk.END)
    save_tasks()          # ✅ SAVE
    render_tasks()

add_btn = tk.Button(input_frame,
                    text="Add",
                    font=("Segoe UI", 10, "bold"),
                    bd=0,
                    command=add_task)
add_btn.grid(row=1, column=3, padx=(10, 0), ipadx=12, ipady=6)

input_frame.columnconfigure(0, weight=3)
input_frame.columnconfigure(1, weight=1)
input_frame.columnconfigure(2, weight=1)

# ---------------- TASK LIST ----------------
task_area = tk.Frame(card)
task_area.pack(fill="both", expand=True, padx=25, pady=10)

def render_tasks():
    for w in task_area.winfo_children():
        w.destroy()

    theme = DARK if dark else LIGHT

    for i, t in enumerate(tasks):
        item = tk.Frame(task_area,
                        bg=theme["surface"],
                        highlightbackground=theme["border"],
                        highlightthickness=1)
        item.pack(fill="x", pady=6)

        left = tk.Frame(item, bg=theme["surface"])
        left.pack(side="left", padx=10)

        tk.Label(left, text=t["text"],
                 font=("Segoe UI", 10, "bold"),
                 bg=theme["surface"],
                 fg=theme["text"]).pack(anchor="w")

        meta = tk.Frame(left, bg=theme["surface"])
        meta.pack(anchor="w")

        tk.Label(meta, text=t["cat"],
                 fg=theme["primary"],
                 bg=theme["surface"],
                 font=("Segoe UI", 8, "bold")).pack(side="left", padx=3)

        tk.Label(meta, text=t["due"],
                 fg=theme["muted"],
                 bg=theme["surface"],
                 font=("Segoe UI", 8)).pack(side="left", padx=3)

        right = tk.Frame(item, bg=theme["surface"])
        right.pack(side="right", padx=10)

        def toggle(i=i):
            tasks[i]["done"] = not tasks[i]["done"]
            save_tasks()      # ✅ SAVE
            render_tasks()

        tk.Button(right, text="✔",
                  bg=theme["success"],
                  fg="white", bd=0,
                  command=toggle).pack(side="left", padx=3)

        def delete(i=i):
            tasks.pop(i)
            save_tasks()      # ✅ SAVE
            render_tasks()

        tk.Button(right, text="🗑",
                  bg=theme["danger"],
                  fg="white", bd=0,
                  command=delete).pack(side="left")

    update_progress()

# ---------------- THEME APPLY ----------------
def apply_theme():
    theme = DARK if dark else LIGHT

    root.configure(bg=theme["bg"])
    card.configure(bg=theme["surface"])
    header.configure(bg=theme["surface"])
    title.configure(bg=theme["surface"], fg=theme["text"])
    theme_btn.configure(bg=theme["surface"], fg=theme["text"])

    progress_bg.configure(bg=theme["border"])
    progress_fill.configure(bg=theme["primary"])

    input_frame.configure(bg=theme["surface"])

    for lbl in labels:
        lbl.configure(bg=theme["surface"], fg=theme["muted"])

    task_entry.configure(bg=theme["input"], fg=theme["text"], insertbackground=theme["text"])
    add_btn.configure(bg=theme["primary"], fg="white")

# ---------------- INIT ----------------
apply_theme()
render_tasks()   # ✅ LOAD UI FROM FILE
root.mainloop()