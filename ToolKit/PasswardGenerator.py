import tkinter as tk
import random
import string
import pyperclip  # pip install pyperclip

# --- MAIN WINDOW ---
root = tk.Tk()
root.title("Password Generator")
root.geometry("420x520")
root.configure(bg="#1e1e2f")

# --- VARIABLES ---
password_var = tk.StringVar()
slider_var = tk.IntVar(value=8)

lower_var = tk.BooleanVar(value=True)
upper_var = tk.BooleanVar(value=True)
num_var = tk.BooleanVar(value=True)
sym_var = tk.BooleanVar(value=True)

# --- FUNCTIONS ---
def generate_password():
    chars = ""
    if lower_var.get(): chars += string.ascii_lowercase
    if upper_var.get(): chars += string.ascii_uppercase
    if num_var.get(): chars += string.digits
    if sym_var.get(): chars += "@-*"

    if chars == "":
        password_var.set("Select options!")
        return

    password = "".join(random.choice(chars) for _ in range(slider_var.get()))
    password_var.set(password)

def copy_password():
    pyperclip.copy(password_var.get())

def update_slider(val):
    slider_value.config(text=str(int(float(val))))

# --- CONTAINER ---
frame = tk.Frame(root, bg="#2a2a40", padx=20, pady=20)
frame.pack(pady=20)

# --- TITLE ---
tk.Label(
    frame,
    text="Password Generator",
    font=("Segoe UI", 18, "bold"),
    bg="#2a2a40",
    fg="white"
).pack(pady=10)

# --- PASSWORD BOX ---
pass_frame = tk.Frame(frame, bg="#2a2a40")
pass_frame.pack(fill="x", pady=10)

entry = tk.Entry(
    pass_frame,
    textvariable=password_var,
    font=("Segoe UI", 12),
    state="readonly",
    readonlybackground="#1e1e2f",
    fg="white",
    bd=0,
    justify="center"
)
entry.pack(side="left", fill="x", expand=True, ipady=10)

tk.Button(
    pass_frame,
    text="📋",
    command=copy_password,
    bg="#3a3a55",
    fg="white",
    bd=0,
    width=3,
    activebackground="#50507a"
).pack(side="right", padx=5)

# --- SLIDER ---
slider_frame = tk.Frame(frame, bg="#2a2a40")
slider_frame.pack(fill="x", pady=10)

slider = tk.Scale(
    slider_frame,
    from_=1,
    to=30,
    orient="horizontal",
    variable=slider_var,
    command=update_slider,
    bg="#2a2a40",
    fg="white",
    troughcolor="#444",
    highlightthickness=0,
    bd=0,
    length=300,
    sliderlength=15
)
slider.pack()

# Slider labels
row1 = tk.Frame(frame, bg="#2a2a40")
row1.pack(fill="x")

tk.Label(row1, text="Password Length", bg="#2a2a40", fg="#cccccc").pack(side="left")

slider_value = tk.Label(
    row1,
    text="8",
    bg="#6c63ff",
    fg="white",
    font=("Segoe UI", 9, "bold"),
    padx=8,
    pady=2
)
slider_value.pack(side="right")

# --- MODERN TOGGLE SWITCH ---
def create_toggle(text, var):
    row = tk.Frame(frame, bg="#2a2a40")
    row.pack(fill="x", pady=6)

    tk.Label(row, text=text, bg="#2a2a40", fg="white").pack(side="left")

    canvas = tk.Canvas(row, width=40, height=20, bg="#2a2a40", highlightthickness=0)
    canvas.pack(side="right")

    def draw():
        canvas.delete("all")
        if var.get():
            canvas.create_rectangle(0, 0, 40, 20, fill="#6c63ff", outline="")
            canvas.create_oval(20, 2, 38, 18, fill="white", outline="")
        else:
            canvas.create_rectangle(0, 0, 40, 20, fill="#555", outline="")
            canvas.create_oval(2, 2, 20, 18, fill="white", outline="")

    def toggle(event=None):
        var.set(not var.get())
        draw()

    canvas.bind("<Button-1>", toggle)
    draw()

# --- TOGGLES ---
create_toggle("Include Lowercase Letters (a-z)", lower_var)
create_toggle("Include Uppercase Letters (A-Z)", upper_var)
create_toggle("Include Numbers (0-9)", num_var)
create_toggle("Include Symbols (@-*)", sym_var)

# --- BUTTON ---
tk.Button(
    frame,
    text="Generate Password",
    command=generate_password,
    bg="#6c63ff",
    fg="white",
    font=("Segoe UI", 11, "bold"),
    bd=0,
    pady=10,
    activebackground="#5a52d6"
).pack(fill="x", pady=15)

# --- RUN ---
root.mainloop()
