import tkinter as tk
import ttkbootstrap as ttk
import subprocess
import threading
import time
from datetime import datetime
import pygame
import os
import sys

class MainMenu:
    def __init__(self, root):
        self.root = root
        self.root.title("ToolKit Pro")
        self.root.attributes('-fullscreen', True)

        # Proper exit handling
        self.root.protocol("WM_DELETE_WINDOW", self.exit_app)
        self.root.bind("<Escape>", lambda e: self.root.attributes('-fullscreen', False))

        # Theme
        self.style = ttk.Style("darkly")

        # Music
        pygame.mixer.init()

        self.show_loading()

    # ---------------- LOADING ----------------
    def show_loading(self):
        self.loading_frame = ttk.Frame(self.root)
        self.loading_frame.pack(expand=True)

        ttk.Label(
            self.loading_frame,
            text="Loading ToolKit...",
            font=("Segoe UI", 34, "bold")
        ).pack(pady=40)

        self.progress = ttk.Progressbar(
            self.loading_frame,
            length=500,
            mode='indeterminate',
            bootstyle="info-striped"
        )
        self.progress.pack(pady=20)
        self.progress.start(10)

        threading.Thread(target=self.load_main).start()

    def load_main(self):
        time.sleep(2)
        self.root.after(0, self.show_main_menu)

    # ---------------- MAIN MENU ----------------
    def show_main_menu(self):
        self.loading_frame.destroy()

        self.main_frame = ttk.Frame(self.root)
        self.main_frame.pack(fill="both", expand=True)

        # Sidebar
        sidebar = ttk.Frame(self.main_frame, width=220)
        sidebar.pack(side="left", fill="y")

        ttk.Label(sidebar, text="ToolKit Pro",
                  font=("Segoe UI", 20, "bold")).pack(pady=30)

        ttk.Button(sidebar, text="Dashboard",
                   command=self.show_dashboard).pack(fill="x", padx=20, pady=5)

        ttk.Button(sidebar, text="Settings",
                   command=self.show_settings).pack(fill="x", padx=20, pady=5)

        ttk.Button(sidebar, text="Exit",
                   bootstyle="danger",
                   command=self.exit_app).pack(side="bottom", fill="x", padx=20, pady=20)

        # Content
        self.content = ttk.Frame(self.main_frame)
        self.content.pack(side="right", expand=True, fill="both")

        self.show_dashboard()

    # ---------------- DASHBOARD ----------------
    def show_dashboard(self):
        self.clear_content()

        header = ttk.Frame(self.content)
        header.pack(fill="x", pady=10)

        self.time_label = ttk.Label(header, font=("Segoe UI", 14))
        self.time_label.pack(side="right", padx=20)

        self.update_clock()

        ttk.Label(self.content, text="Dashboard",
                  font=("Segoe UI", 28, "bold")).pack(pady=20)

        grid = ttk.Frame(self.content)
        grid.pack(pady=10)

        apps = [
            ("🧮 Calculator", "Calculator.py"),
            ("🕒 Clock", "Clock.py"),
            ("📝 Notepad Pro", "NotepadPro.py"),
            ("🔐 Password Generator", "PasswardGenerator.py"),
            ("📋 To-Do List", "To-Do list.py"),
            ("⌨️ Typing Tutor", "TypingTutor.py"),
        ]

        for i, (name, file) in enumerate(apps):
            card = tk.Frame(grid, bg="#2c2c2c")
            card.grid(row=i // 3, column=i % 3, padx=25, pady=25)

            btn = tk.Label(card, text=name,
                           font=("Segoe UI", 14, "bold"),
                           bg="#2c2c2c", fg="white",
                           width=20, height=5,
                           cursor="hand2")
            btn.pack()

            btn.bind("<Enter>", lambda e, b=btn: b.config(bg="#3a3a3a"))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg="#2c2c2c"))
            btn.bind("<Button-1>", lambda e, f=file: self.launch_app(f))

    # ---------------- SETTINGS ----------------
    def show_settings(self):
        self.clear_content()

        ttk.Label(self.content, text="Settings",
                  font=("Segoe UI", 28, "bold")).pack(pady=20)

        # Theme
        ttk.Label(self.content, text="Theme",
                  font=("Segoe UI", 14)).pack(pady=10)

        ttk.Button(self.content, text="Dark Mode",
                   command=lambda: self.style.theme_use("darkly")).pack(pady=5)

        ttk.Button(self.content, text="Light Mode",
                   command=lambda: self.style.theme_use("flatly")).pack(pady=5)

        # Music
        ttk.Label(self.content, text="Music",
                  font=("Segoe UI", 14)).pack(pady=20)

        ttk.Button(self.content, text="Play Music",
                   command=self.play_music).pack(pady=5)

        ttk.Button(self.content, text="Stop Music",
                   command=self.stop_music).pack(pady=5)

        # Volume
        ttk.Label(self.content, text="Volume",
                  font=("Segoe UI", 14)).pack(pady=10)

        self.volume = tk.DoubleVar(value=0.5)

        ttk.Scale(self.content,
                  from_=0, to=1,
                  orient="horizontal",
                  variable=self.volume,
                  command=self.set_volume).pack(pady=10)

    # ---------------- FUNCTIONS ----------------
    def update_clock(self):
        try:
            if hasattr(self, "time_label") and self.time_label.winfo_exists():
                now = datetime.now().strftime("%H:%M:%S")
                self.time_label.config(text=now)
                self.root.after(1000, self.update_clock)
        except:
            pass

    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

        if hasattr(self, "time_label"):
            del self.time_label

    def play_music(self):
        file = "background_music.mp3"

        try:
            pygame.mixer.music.load(file)
            pygame.mixer.music.set_volume(self.volume.get())
            pygame.mixer.music.play(-1)
        except Exception as e:
            print("Error playing music:", e)

    def stop_music(self):
        pygame.mixer.music.stop()

    def set_volume(self, val):
        pygame.mixer.music.set_volume(float(val))

    def launch_app(self, filename):
        try:
            subprocess.Popen(["python", filename])
        except Exception as e:
            print(f"Error launching {filename}: {e}")

    def exit_app(self):
        try:
            pygame.mixer.music.stop()
            pygame.mixer.quit()
        except:
            pass

        self.root.destroy()
        sys.exit()


# ---------------- RUN ----------------
root = tk.Tk()
app = MainMenu(root)
root.mainloop()
