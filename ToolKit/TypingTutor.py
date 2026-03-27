import tkinter as tk
import ttkbootstrap as ttk
import random
import time

class TypingTutor:
    def __init__(self, root):
        self.root = root
        self.root.title("Typing Tutor Pro")
        self.root.attributes('-fullscreen', True)
        self.root.bind("<Escape>", lambda e: self.root.attributes('-fullscreen', False))

        self.style = ttk.Style("darkly")

        # LEVELS
        self.levels = {
            "Home Row": list("asdfjkl;"),
            "Top Row": list("qwertyuiop"),
            "Bottom Row": list("zxcvbnm"),
            "Numbers": list("1234567890"),
            "Symbols": list("!@#$%^&*()"),
            "All Keys": list("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890!@#$%^&*()")
        }

        self.current_level = "Home Row"
        self.characters = self.levels[self.current_level]

        self.current_char = ""
        self.start_time = None
        self.total_typed = 0
        self.correct_typed = 0

        self.keys = {}

        self.create_ui()
        self.next_char()

    def create_ui(self):
        container = ttk.Frame(self.root)
        container.pack(expand=True)

        ttk.Label(container, text="Typing Tutor Pro",
                  font=("Segoe UI", 28, "bold")).pack(pady=10)

        # LEVEL SELECT
        top_frame = ttk.Frame(container)
        top_frame.pack()

        ttk.Label(top_frame, text="Level:").pack(side="left", padx=5)

        self.level_var = tk.StringVar(value=self.current_level)
        level_menu = ttk.Combobox(top_frame,
                                 textvariable=self.level_var,
                                 values=list(self.levels.keys()),
                                 state="readonly")
        level_menu.pack(side="left")
        level_menu.bind("<<ComboboxSelected>>", self.change_level)

        # CHAR DISPLAY
        self.char_label = ttk.Label(container,
                                   text="A",
                                   font=("Consolas", 100, "bold"))
        self.char_label.pack(pady=15)

        self.feedback = ttk.Label(container, text="", font=("Segoe UI", 14))
        self.feedback.pack()

        # INPUT
        self.entry = ttk.Entry(container, font=("Consolas", 20), justify="center")
        self.entry.pack(pady=10, ipadx=10, ipady=8)
        self.entry.focus()
        self.entry.bind("<KeyRelease>", self.check_input)

        # KEYBOARD UI
        self.keyboard_frame = tk.Frame(container, bg="#1e1e1e")
        self.keyboard_frame.pack(pady=20)

        self.create_keyboard()

        # STATS
        stats = ttk.Frame(container)
        stats.pack(pady=10)

        self.wpm_label = ttk.Label(stats, text="WPM: 0")
        self.wpm_label.grid(row=0, column=0, padx=10)

        self.acc_label = ttk.Label(stats, text="Accuracy: 0%")
        self.acc_label.grid(row=0, column=1, padx=10)

    def create_keyboard(self):
        layout = [
            "qwertyuiop",
            "asdfghjkl;",
            "zxcvbnm"
        ]

        for r, row in enumerate(layout):
            for c, char in enumerate(row):
                key = tk.Label(self.keyboard_frame,
                               text=char.upper(),
                               width=4,
                               height=2,
                               bg="#2c2c2c",
                               fg="white",
                               font=("Segoe UI", 12, "bold"),
                               relief="flat")
                key.grid(row=r, column=c, padx=4, pady=4)
                self.keys[char] = key

    def highlight_key(self, char):
        # Reset all
        for k in self.keys.values():
            k.config(bg="#2c2c2c")

        if char.lower() in self.keys:
            self.keys[char.lower()].config(bg="#00ff9c")  # glow

    def flash_key(self, char, correct=True):
        if char.lower() in self.keys:
            color = "green" if correct else "red"
            self.keys[char.lower()].config(bg=color)
            self.root.after(200, lambda: self.highlight_key(self.current_char))

    def next_char(self):
        self.current_char = random.choice(self.characters)
        self.char_label.config(text=self.current_char)
        self.entry.delete(0, tk.END)
        self.highlight_key(self.current_char)

    def check_input(self, event):
        if self.start_time is None:
            self.start_time = time.time()

        typed = self.entry.get()
        if not typed:
            return

        self.total_typed += 1

        if typed[0] == self.current_char:
            self.correct_typed += 1
            self.feedback.config(text="✔ Correct", foreground="green")
            self.flash_key(self.current_char, True)
        else:
            self.feedback.config(text=f"✘ Wrong ({self.current_char})", foreground="red")
            self.flash_key(self.current_char, False)

        self.update_stats()
        self.next_char()

    def update_stats(self):
        elapsed = time.time() - self.start_time if self.start_time else 0
        wpm = int((self.correct_typed / elapsed) * 60) if elapsed > 0 else 0
        accuracy = int((self.correct_typed / self.total_typed) * 100) if self.total_typed else 0

        self.wpm_label.config(text=f"WPM: {wpm}")
        self.acc_label.config(text=f"Accuracy: {accuracy}%")

    def change_level(self, event):
        self.current_level = self.level_var.get()
        self.characters = self.levels[self.current_level]
        self.restart()

    def restart(self):
        self.start_time = None
        self.total_typed = 0
        self.correct_typed = 0
        self.feedback.config(text="")
        self.next_char()


root = tk.Tk()
app = TypingTutor(root)
root.mainloop()
