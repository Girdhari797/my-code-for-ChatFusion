import os
import json
import sys
import time
import requests

from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QListWidget, QListWidgetItem, QTextEdit, QLineEdit,
    QPushButton, QLabel
)
from PyQt6.QtCore import Qt, QTimer

# ✅ SAME FOLDER SAVE
if getattr(sys, 'frozen', False):
    BASE_DIR = os.path.dirname(sys.executable)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

FILE = os.path.join(BASE_DIR, "notes.json")

FIREBASE_URL = "https://YOUR_PROJECT.firebaseio.com/notes.json"


class NotesApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Notion Notes")
        self.resize(900, 600)

        self.notes = self.load_notes()
        self.active_id = None
        self.dark = False

        # Autosave timer
        self.save_timer = QTimer()
        self.save_timer.setSingleShot(True)
        self.save_timer.timeout.connect(self.save_notes)

        self.init_ui()
        self.render_notes()

    # ---------------- UI ----------------

    def init_ui(self):
        layout = QHBoxLayout(self)

        sidebar = QVBoxLayout()
        sidebar.setSpacing(10)

        self.header = QLabel("📒 Notes")

        self.theme_btn = QPushButton("🌙")
        self.theme_btn.clicked.connect(self.toggle_theme)

        self.search = QLineEdit()
        self.search.setPlaceholderText("Search notes...")
        self.search.textChanged.connect(self.render_notes)

        self.new_btn = QPushButton("+ New Note")
        self.new_btn.clicked.connect(self.create_note)

        self.list_widget = QListWidget()
        self.list_widget.itemClicked.connect(self.open_note)

        sidebar.addWidget(self.header)
        sidebar.addWidget(self.theme_btn)
        sidebar.addWidget(self.search)
        sidebar.addWidget(self.new_btn)
        sidebar.addWidget(self.list_widget)

        editor = QVBoxLayout()
        editor.setSpacing(10)

        self.title = QLineEdit()
        self.title.setPlaceholderText("Note title")

        self.body = QTextEdit()

        self.pin_btn = QPushButton("📌 Pin")
        self.pin_btn.clicked.connect(self.toggle_pin)

        self.delete_btn = QPushButton("Delete")
        self.delete_btn.clicked.connect(self.delete_note)

        self.title.textChanged.connect(self.update_note)
        self.body.textChanged.connect(self.update_note)

        editor.addWidget(self.title)
        editor.addWidget(self.body)
        editor.addWidget(self.pin_btn)
        editor.addWidget(self.delete_btn)

        layout.addLayout(sidebar, 1)
        layout.addLayout(editor, 2)

        # ✅ YOUR ORIGINAL STYLING (UNCHANGED)
        self.setStyleSheet(self.light_style())

    # ---------------- DATA ----------------

    def load_notes(self):
        try:
            # Cloud (safe)
            try:
                r = requests.get(FIREBASE_URL, timeout=3)
                if r.status_code == 200 and r.json():
                    return r.json()
            except:
                pass

            # Local
            if os.path.exists(FILE):
                with open(FILE, "r", encoding="utf-8") as f:
                    return json.load(f)

        except Exception as e:
            print("Load error:", e)

        return []

    def save_notes(self):
        try:
            with open(FILE, "w", encoding="utf-8") as f:
                json.dump(self.notes, f, indent=2)

            # Cloud optional
            try:
                requests.put(FIREBASE_URL, json=self.notes, timeout=3)
            except:
                pass

        except PermissionError:
            print("❌ Permission Denied:", FILE)

        except Exception as e:
            print("Save error:", e)

    # ---------------- CORE ----------------

    def create_note(self):
        note = {
            "id": int(time.time() * 1000),
            "title": "Untitled",
            "body": "",
            "pinned": False,
            "updated": time.ctime()
        }

        self.notes.insert(0, note)
        self.active_id = note["id"]

        self.save_notes()
        self.render_notes()
        self.open_note_by_id(note["id"])

    def render_notes(self):
        self.list_widget.clear()
        query = self.search.text().lower()

        pinned, others = [], []

        for n in self.notes:
            if query in n["title"].lower() or query in n["body"].lower():
                if n["pinned"]:
                    pinned.append(n)
                else:
                    others.append(n)

        def add_section(title, items):
            if items:
                self.list_widget.addItem("")

                section = QListWidgetItem(title)
                section.setFlags(Qt.ItemFlag.NoItemFlags)
                self.list_widget.addItem(section)

                for note in items:
                    label = f"{note['title'] or 'Untitled'}\n{note['updated']}"
                    item = QListWidgetItem(label)
                    item.setData(Qt.ItemDataRole.UserRole, note["id"])

                    if note["id"] == self.active_id:
                        item.setBackground(Qt.GlobalColor.lightGray)

                    self.list_widget.addItem(item)

        add_section("📌 Pinned", pinned)
        add_section("📝 Notes", others)

    def open_note(self, item):
        note_id = item.data(Qt.ItemDataRole.UserRole)
        if not note_id:
            return
        self.open_note_by_id(note_id)

    def open_note_by_id(self, note_id):
        note = next((n for n in self.notes if n["id"] == note_id), None)
        if not note:
            return

        self.active_id = note_id

        self.title.blockSignals(True)
        self.body.blockSignals(True)

        self.title.setText(note["title"])
        self.body.setText(note["body"])

        self.title.blockSignals(False)
        self.body.blockSignals(False)

        self.render_notes()

    # ---------------- AUTOSAVE ----------------

    def update_note(self):
        if self.active_id is None:
            return

        note = next((n for n in self.notes if n["id"] == self.active_id), None)
        if not note:
            return

        note["title"] = self.title.text()
        note["body"] = self.body.toPlainText()
        note["updated"] = time.ctime()

        # 🔥 FIX: restart timer properly (prevents missed saves)
        self.save_timer.stop()
        self.save_timer.start(300)

    # ---------------- FEATURES ----------------

    def delete_note(self):
        if self.active_id is None:
            return

        self.notes = [n for n in self.notes if n["id"] != self.active_id]
        self.active_id = None

        self.title.clear()
        self.body.clear()

        self.save_notes()
        self.render_notes()

    def toggle_pin(self):
        if self.active_id is None:
            return

        note = next((n for n in self.notes if n["id"] == self.active_id), None)
        if note:
            note["pinned"] = not note["pinned"]

        self.save_notes()
        self.render_notes()

    # ---------------- THEME ----------------

    def toggle_theme(self):
        self.dark = not self.dark
        self.setStyleSheet(self.dark_style() if self.dark else self.light_style())

    # ✅ YOUR ORIGINAL STYLES (UNCHANGED)
    def light_style(self):
        return """
        QWidget {
            background: #f8fafc;
            color: #0f172a;
            font-family: system-ui;
        }

        QLineEdit, QTextEdit {
            background: white;
            border: 1px solid #e2e8f0;
            padding: 8px;
            border-radius: 8px;
        }

        QPushButton {
            background: #4f46e5;
            color: white;
            padding: 6px 10px;
            border-radius: 8px;
            max-width: 120px;
        }

        QPushButton:hover {
            background: #4338ca;
        }

        QListWidget {
            border: none;
            padding: 5px;
        }

        QListWidget::item {
            padding: 10px;
            margin-bottom: 6px;
            border-radius: 8px;
        }

        QListWidget::item:hover {
            background: #eef2ff;
        }

        QListWidget::item:selected {
            background: #e0e7ff;
            border: 1px solid #4f46e5;
        }
        """

    def dark_style(self):
        return """
        QWidget {
            background: #020617;
            color: #f8fafc;
            font-family: system-ui;
        }

        QLineEdit, QTextEdit {
            background: #0f172a;
            border: 1px solid #1e293b;
            padding: 8px;
            border-radius: 8px;
            color: white;
        }

        QPushButton {
            background: #4f46e5;
            color: white;
            padding: 6px 10px;
            border-radius: 8px;
            max-width: 120px;
        }

        QPushButton:hover {
            background: #6366f1;
        }

        QListWidget {
            border: none;
            padding: 5px;
        }

        QListWidget::item {
            padding: 10px;
            margin-bottom: 6px;
            border-radius: 8px;
        }

        QListWidget::item:hover {
            background: #1e293b;
        }

        QListWidget::item:selected {
            background: #312e81;
            border: 1px solid #4f46e5;
        }
        """


# ---------------- RUN ----------------

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = NotesApp()
    window.show()
    sys.exit(app.exec())
    
root.mainloop()