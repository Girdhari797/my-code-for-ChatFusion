import tkinter as tk
import math

root = tk.Tk()
root.title("Realistic Compass (Calibrated)")
root.geometry("500x550")
root.configure(bg="#0b1220")

canvas = tk.Canvas(root, width=500, height=500, bg="#0b1220", highlightthickness=0)
canvas.pack()

cx, cy = 250, 250
r = 180

# Compass circle
canvas.create_oval(cx-r, cy-r, cx+r, cy+r, outline="#38bdf8", width=4)

# Labels
for text, angle in [("N",0),("E",90),("S",180),("W",270)]:
    rad = math.radians(angle)
    x = cx + (r-40)*math.sin(rad)
    y = cy - (r-40)*math.cos(rad)
    canvas.create_text(x, y, text=text, fill="#94a3b8", font=("Helvetica", 18, "bold"))

# Needle
needle = canvas.create_line(cx, cy, cx, cy-140, fill="#ef4444", width=5)

# Center
canvas.create_oval(cx-8, cy-8, cx+8, cy+8, fill="#fbbf24", outline="")

# ---- COMPASS LOGIC ----
calibration_angle = 0  # where "North" is set

current_angle = 0

def update_compass():
    # convert current angle to needle position
    rad = math.radians(current_angle - calibration_angle)

    x = cx + 140 * math.sin(rad)
    y = cy - 140 * math.cos(rad)

    canvas.coords(needle, cx, cy, x, y)

    root.after(50, update_compass)

def rotate_left():
    global current_angle
    current_angle = (current_angle - 5) % 360

def rotate_right():
    global current_angle
    current_angle = (current_angle + 5) % 360

def set_north():
    global calibration_angle, current_angle
    calibration_angle = current_angle

# Controls (simulate device rotation)
btn_frame = tk.Frame(root, bg="#0b1220")
btn_frame.pack()

tk.Button(btn_frame, text="Rotate Left", command=rotate_left).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Rotate Right", command=rotate_right).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Set North", command=set_north).grid(row=0, column=2, padx=5)

tk.Label(
    root,
    text="Calibrate direction using buttons (simulates real compass)",
    bg="#0b1220",
    fg="#38bdf8"
).pack(pady=10)

update_compass()
root.mainloop()
