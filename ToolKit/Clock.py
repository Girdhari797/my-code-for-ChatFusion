import tkinter as tk
from time import strftime

# Create main window
root = tk.Tk()
root.title("Elegant Clock")
root.geometry("420x200")
root.resizable(False, False)
root.configure(bg="#0f172a")  # dark navy background

# Clock label (digital display)
clock_label = tk.Label(
    root,
    font=("Helvetica", 40, "bold"),
    background="#0f172a",
    foreground="#38bdf8",  # light blue glow style
)

clock_label.pack(expand=True)

# Date label
date_label = tk.Label(
    root,
    font=("Helvetica", 16),
    background="#0f172a",
    foreground="#94a3b8",
)
date_label.pack()

def update_time():
    current_time = strftime("%H:%M:%S %p")
    current_date = strftime("%A, %d %B %Y")

    clock_label.config(text=current_time)
    date_label.config(text=current_date)

    clock_label.after(1000, update_time)

update_time()

# Add a subtle footer
footer = tk.Label(
    root,
    text="Tkinter Elegant Clock",
    font=("Helvetica", 10),
    bg="#0f172a",
    fg="#475569"
)
footer.pack(side="bottom", pady=8)

root.mainloop()
