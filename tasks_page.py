from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit,
    QListWidget, QListWidgetItem, QMessageBox, QHBoxLayout, QFrame
)
from PyQt6.QtCore import Qt
import json

TASK_FILE = "tasks.json"


def load_tasks():
    try:
        with open(TASK_FILE, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_tasks(tasks):
    with open(TASK_FILE, "w") as file:
        json.dump(tasks, file, indent=4)


class TaskPage(QWidget):
    def __init__(self, stacked_widget):
        super().__init__()
        self.stacked_widget = stacked_widget
        self.selected_date = None
        self.setStyleSheet("""
            QWidget {
                background-color: #f8fafc;
                color: #1e293b;
                font-family: 'Segoe UI', Arial, sans-serif; 
                text: bold;
            }
        """)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)

        # Header with back button
        header = QHBoxLayout()
        back_btn = QPushButton("← Back to Calendar")
        back_btn.clicked.connect(self.go_back)
        back_btn.setFixedHeight(40)
        back_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        back_btn.setStyleSheet("""
            QPushButton {
                background-color: #ffffff;
                color: #64748b;
                border: 2px solid #e2e8f0;
                border-radius: 8px;
                padding: 0px 20px;
                font-size: 14px;
                font-weight: 600;
            }
            QPushButton:hover {
                background-color: #f1f5f9;
                color: #334155;
                border-color: #cbd5e1;
            }
        """)
        header.addWidget(back_btn)
        header.addStretch()

        self.date_label = QLabel("Selected Date: ")
        self.date_label.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
            color: #0f172a;
            margin: 10px 0px 20px 0px;
        """)

        # Task list container
        list_container = QFrame()
        list_container.setStyleSheet("""
            QFrame {
                background-color: #ffffff;
                border: 1px solid #e2e8f0;
                border-radius: 12px;
                padding: 15px;
            }
        """)
        list_layout = QVBoxLayout()
        list_layout.setContentsMargins(0, 0, 0, 0)

        list_header = QLabel("📋 Tasks")
        list_header.setStyleSheet("""
            font-size: 18px;
            font-weight: bold;
            color: #0f172a;
            padding: 10px;
        """)

        self.task_list = QListWidget()
        self.task_list.setStyleSheet("""
            QListWidget {
                background-color: #f8fafc;
                border: 2px solid #e2e8f0;
                border-radius: 10px;
                padding: 10px;
                font-size: 14px;
                color: #334155;
            }
            QListWidget::item {
                padding: 12px;
                border-bottom: 1px solid #e2e8f0;
                background-color: #ffffff;
                border-radius: 6px;
                margin: 4px 0px;
            }
            QListWidget::item:hover {
                background-color: #f1f5f9;
            }
        """)

        list_layout.addWidget(list_header)
        list_layout.addWidget(self.task_list)
        list_container.setLayout(list_layout)

        # Input form container
        form_container = QFrame()
        form_container.setStyleSheet("""
            QFrame {
                background-color: #ffffff;
                border: 1px solid #e2e8f0;
                border-radius: 12px;
                padding: 20px;
            }
        """)
        form_layout = QVBoxLayout()
        form_layout.setSpacing(12)

        form_header = QLabel("➕ Add New Task")
        form_header.setStyleSheet("""
            font-size: 18px;
            font-weight: bold;
            color: #0f172a;
            margin-bottom: 10px;
        """)

        input_style = """
            QLineEdit {
                background-color: #f8fafc;
                border: 2px solid #e2e8f0;
                border-radius: 8px;
                padding: 12px 15px;
                font-size: 14px;
                color: #1e293b;
            }
            QLineEdit:focus {
                border-color: #3b82f6;
                background-color: #ffffff;
            }
            QLineEdit::placeholder {
                color: #94a3b8;
            }
        """

        self.task_entry = QLineEdit()
        self.task_entry.setPlaceholderText("📝 Task name")
        self.task_entry.setStyleSheet(input_style)

        self.time_entry = QLineEdit()
        self.time_entry.setPlaceholderText("🕐 Start time (HH:MM)")
        self.time_entry.setStyleSheet(input_style)

        self.location_entry = QLineEdit()
        self.location_entry.setPlaceholderText("📍 Location")
        self.location_entry.setStyleSheet(input_style)

        add_button = QPushButton("Add Task")
        add_button.clicked.connect(self.add_task)
        add_button.setFixedHeight(45)
        add_button.setCursor(Qt.CursorShape.PointingHandCursor)
        add_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #3b82f6, stop:1 #2563eb);
                color: white;
                border: none;
                border-radius: 8px;
                font-size: 15px;
                font-weight: bold;
                margin-top: 8px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #2563eb, stop:1 #1d4ed8);
            }
            QPushButton:pressed {
                background: #1e40af;
            }
        """)

        form_layout.addWidget(form_header)
        form_layout.addWidget(self.task_entry)
        form_layout.addWidget(self.time_entry)
        form_layout.addWidget(self.location_entry)
        form_layout.addWidget(add_button)
        form_container.setLayout(form_layout)

        layout.addLayout(header)
        layout.addWidget(self.date_label)
        layout.addWidget(list_container, 2)
        layout.addWidget(form_container)
        self.setLayout(layout)

    def load_tasks_for_date(self, date):
        self.selected_date = date
        self.date_label.setText(f"📅 {date}")
        self.update_task_list()

    def update_task_list(self):
        self.task_list.clear()
        tasks = [t for t in load_tasks() if t["scheduled_date"] == self.selected_date]

        if not tasks:
            item = QListWidgetItem("No tasks scheduled for this date")
            item.setForeground(Qt.GlobalColor.gray)
            self.task_list.addItem(item)
        else:
            for i, task in enumerate(tasks, start=1):
                status_emoji = "✅" if task['status'] == "Completed" else "⏳"
                display = f"{status_emoji} {task['name']} • {task['start_time']} • 📍 {task['location']}"
                item = QListWidgetItem(display)
                if task['status'] == "Completed":
                    item.setForeground(Qt.GlobalColor.darkGreen)
                self.task_list.addItem(item)

    def add_task(self):
        name = self.task_entry.text().strip()
        time = self.time_entry.text().strip()
        location = self.location_entry.text().strip()

        if not all([name, time, location]):
            msg = QMessageBox(self)
            msg.setIcon(QMessageBox.Icon.Warning)
            msg.setWindowTitle("Missing Information")
            msg.setText("Please fill in all fields to add a task.")
            msg.setStyleSheet("""
                QMessageBox {
                    background-color: #ffffff;
                    color: #1e293b;
                }
                QPushButton {
                    background-color: #3b82f6;
                    color: white;
                    border-radius: 5px;
                    padding: 6px 20px;
                    min-width: 80px;
                }
            """)
            msg.exec()
            return

        new_task = {
            "name": name,
            "scheduled_date": self.selected_date,
            "start_time": time,
            "completed_at": None,
            "status": "Pending",
            "location": location
        }

        tasks = load_tasks()
        tasks.append(new_task)
        save_tasks(tasks)

        msg = QMessageBox(self)
        msg.setIcon(QMessageBox.Icon.Information)
        msg.setWindowTitle("Success")
        msg.setText("Task added successfully!")
        msg.setStyleSheet("""
            QMessageBox {
                background-color: #ffffff;
                color: #1e293b;
            }
            QPushButton {
                background-color: #10b981;
                color: white;
                border-radius: 5px;
                padding: 6px 20px;
                min-width: 80px;
            }
        """)
        msg.exec()

        self.task_entry.clear()
        self.time_entry.clear()
        self.location_entry.clear()
        self.update_task_list()

    def go_back(self):
        self.stacked_widget.setCurrentIndex(0)