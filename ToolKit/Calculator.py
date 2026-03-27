import tkinter as tk

root = tk.Tk()
root.title("Calculator - By Praneeth Agarwal")
root.geometry("360x480")
root.resizable(False, False)
root.configure(bg="#1e1e1e")

expression = ""

# Display
display_var = tk.StringVar()
display = tk.Entry(
    root,
    textvariable=display_var,
    font=("Segoe UI", 28, "bold"),
    bd=0,
    relief="ridge",
    justify="right",
    bg="#f0f0f0",
    fg="#000000"
)
display.pack(fill="both", ipadx=8, pady=(20,10), padx=20, ipady=10)

# Button frame
frame = tk.Frame(root, bg="#1e1e1e")
frame.pack(expand=True, fill="both", padx=10, pady=10)

# Button layout
buttons = [
    ['7','8','9','/'],
    ['4','5','6','*'],
    ['1','2','3','-'],
    ['0','.','=','+'],
    ['C']
]

# Gradient colors
gradients = {
    'number': ("#5c5c5c", "#3a3a3a"),
    'operator': ("#ffb84d", "#ff9500"),
    'function': ("#e77c7c", "#d9534f")
}

# Button click logic
def press(key):
    global expression
    if key == "C":
        expression = ""
    elif key == "=":
        try:
            result = eval(expression)
            if isinstance(result,float) and result.is_integer():
                result = int(result)
            expression = str(result)
        except:
            expression = "Error"
    else:
        expression += key
    display_var.set(expression)

# Draw gradient once, return rectangle ids
def draw_gradient(canvas, x0, y0, x1, y1, steps, color_top, color_bottom):
    r1, g1, b1 = canvas.winfo_rgb(color_top)
    r2, g2, b2 = canvas.winfo_rgb(color_bottom)
    r1, g1, b1 = r1//256, g1//256, b1//256
    r2, g2, b2 = r2//256, g2//256, b2//256
    rect_ids = []
    for i in range(steps):
        t = i / steps
        r = int(r1*(1-t) + r2*t)
        g = int(g1*(1-t) + g2*t)
        b = int(b1*(1-t) + b2*t)
        color = f'#{r:02x}{g:02x}{b:02x}'
        y_start = y0 + (y1-y0)*i/steps
        y_end = y0 + (y1-y0)*(i+1)/steps
        rect_ids.append(canvas.create_rectangle(x0, y_start, x1, y_end, fill=color, outline=color))
    return rect_ids

# Create a gradient button with shadow
def create_gradient_button(parent, text, row, col, colspan=1):
    if text in '0123456789.':
        color_top, color_bottom = gradients['number']
    elif text in '+-*/=':
        color_top, color_bottom = gradients['operator']
    else:
        color_top, color_bottom = gradients['function']

    width = 70*colspan
    height = 70
    shadow_offset = 4
    steps = 20

    canvas = tk.Canvas(parent, width=width, height=height+shadow_offset, bg=parent['bg'], highlightthickness=0)
    canvas.grid(row=row, column=col, columnspan=colspan, sticky="nsew", padx=5, pady=5)

    # Shadow
    canvas.create_rectangle(5,5+shadow_offset,width-5,height-5+shadow_offset, fill="#222222", outline="#222222")

    # Gradient rectangles
    rect_ids = draw_gradient(canvas,5,5,width-5,height-5,steps,color_top,color_bottom)

    # Text
    canvas_text = canvas.create_text(width/2, height/2, text=text, font=("Segoe UI",20,"bold"), fill="#ffffff")

    # Hover effect
    def on_enter(e):
        for rect in rect_ids:
            canvas.itemconfig(rect, fill="#aaaaaa")  # simple hover effect, lighter
        canvas.itemconfig(canvas_text, fill="#ffffff")

    def on_leave(e):
        # Restore original gradient
        for i, rect in enumerate(rect_ids):
            t = i / steps
            r1, g1, b1 = canvas.winfo_rgb(color_top)
            r2, g2, b2 = canvas.winfo_rgb(color_bottom)
            r1, g1, b1 = r1//256, g1//256, b1//256
            r2, g2, b2 = r2//256, g2//256, b2//256
            r = int(r1*(1-t) + r2*t)
            g = int(g1*(1-t) + g2*t)
            b = int(b1*(1-t) + b2*t)
            color = f'#{r:02x}{g:02x}{b:02x}'
            canvas.itemconfig(rect, fill=color)
        canvas.itemconfig(canvas_text, fill="#ffffff")

    # Click animation
    def on_press(e):
        canvas.move("all",0,2)
    def on_release(e):
        canvas.move("all",0,-2)
        press(text)

    canvas.bind("<Enter>",on_enter)
    canvas.bind("<Leave>",on_leave)
    canvas.bind("<ButtonPress-1>",on_press)
    canvas.bind("<ButtonRelease-1>",on_release)

    return canvas

# Configure grid
total_rows = len(buttons)
total_columns = max(len(row) for row in buttons)
for r in range(total_rows):
    frame.rowconfigure(r, weight=1)
for c in range(total_columns):
    frame.columnconfigure(c, weight=1)

# Create all buttons
for r, row in enumerate(buttons):
    for c, label in enumerate(row):
        if label=='C':
            create_gradient_button(frame,label,r,0,colspan=total_columns)
        else:
            create_gradient_button(frame,label,r,c)

# Keyboard input
def key_input(event):
    key = event.char
    if key in '0123456789+-*/.':
        press(key)
    elif key=='\r':
        press('=')
    elif key=='\x08':
        global expression
        expression = expression[:-1]
        display_var.set(expression)
    elif key.lower()=='c':
        press('C')

root.bind("<Key>",key_input)
root.mainloop()
