from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QScrollArea
)
from PyQt6.QtCore import Qt, QDate
import json

TASK_FILE = "tasks.json"


def load_tasks():
    try:
        with open(TASK_FILE, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


class SchedulePage(QWidget):
    def __init__(self, stacked_widget):
        super().__init__()
        self.stacked_widget = stacked_widget
        self.setStyleSheet("""
            QWidget {
                background-color: #f8fafc;
                color: #1e293b;
                font-family: 'Segoe UI', Arial, sans-serif;
            }
        """)
        self.setup_ui()

    def setup_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(30, 30, 30, 30)
        main_layout.setSpacing(20)

        # Page title
        title = QLabel("📆 7-Day Schedule Overview")
        title.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
            color: #0f172a;
            margin-bottom: 10px;
        """)

        # Current date subtitle
        current_date = QDate.currentDate().toString("MMMM dd, yyyy")
        subtitle = QLabel(f"Today: {current_date}")
        subtitle.setStyleSheet("""
            font-size: 16px;
            color: #64748b;
            margin-bottom: 20px;
        """)

        # Scrollable area for schedule cards
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("""
            QScrollArea {
                border: none;
                background-color: transparent;
            }
        """)

        # Container for schedule cards
        scroll_widget = QWidget()
        self.schedule_layout = QVBoxLayout()
        self.schedule_layout.setSpacing(15)
        scroll_widget.setLayout(self.schedule_layout)
        scroll.setWidget(scroll_widget)

        main_layout.addWidget(title)
        main_layout.addWidget(subtitle)
        main_layout.addWidget(scroll)
        self.setLayout(main_layout)

        # Load schedule
        self.load_schedule()

    def load_schedule(self):
        """Load and display tasks for the next 7 days"""
        # Clear existing schedule cards
        while self.schedule_layout.count():
            child = self.schedule_layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()

        tasks = load_tasks()
        
        # Get current date and next 6 days
        for day_offset in range(7):
            date = QDate.currentDate().addDays(day_offset)
            date_str = date.toString("yyyy-MM-dd")
            
            # Filter tasks for this date
            day_tasks = [t for t in tasks if t["scheduled_date"] == date_str]
            
            # Create day card
            day_card = self.create_day_card(date, day_tasks, day_offset == 0)
            self.schedule_layout.addWidget(day_card)

        self.schedule_layout.addStretch()

    def create_day_card(self, date, tasks, is_today):
        """Create a card for a single day's schedule"""
        card = QFrame()
        
        # Different styling for today
        if is_today:
            card.setStyleSheet("""
                QFrame {
                    background-color: #ffffff;
                    border: 2px solid #3b82f6;
                    border-radius: 12px;
                    padding: 20px;
                }
            """)
        else:
            card.setStyleSheet("""
                QFrame {
                    background-color: #ffffff;
                    border: 1px solid #e2e8f0;
                    border-radius: 12px;
                    padding: 20px;
                }
            """)

        card_layout = QVBoxLayout()
        card_layout.setSpacing(12)

        # Date header
        header_layout = QHBoxLayout()
        
        day_name = date.toString("dddd")
        date_str = date.toString("MMM dd, yyyy")
        
        if is_today:
            day_label = QLabel(f"🌟 {day_name} (TODAY)")
            day_label.setStyleSheet("""
                font-size: 20px;
                font-weight: bold;
                color: #3b82f6;
            """)
        else:
            day_label = QLabel(f"📅 {day_name}")
            day_label.setStyleSheet("""
                font-size: 18px;
                font-weight: bold;
                color: #0f172a;
            """)

        date_label = QLabel(date_str)
        date_label.setStyleSheet("""
            font-size: 14px;
            color: #64748b;
        """)

        header_layout.addWidget(day_label)
        header_layout.addStretch()
        header_layout.addWidget(date_label)

        # Task count badge
        task_count = len(tasks)
        count_badge = QLabel(f"{task_count} task{'s' if task_count != 1 else ''}")
        if task_count == 0:
            count_badge.setStyleSheet("""
                background-color: #f1f5f9;
                color: #64748b;
                padding: 6px 12px;
                border-radius: 12px;
                font-size: 12px;
                font-weight: 600;
            """)
        else:
            count_badge.setStyleSheet("""
                background-color: #dbeafe;
                color: #1e40af;
                padding: 6px 12px;
                border-radius: 12px;
                font-size: 12px;
                font-weight: 600;
            """)
        header_layout.addWidget(count_badge)

        # Divider
        divider = QFrame()
        divider.setFrameShape(QFrame.Shape.HLine)
        divider.setStyleSheet("background-color: #e2e8f0;")
        divider.setFixedHeight(1)

        card_layout.addLayout(header_layout)
        card_layout.addWidget(divider)

        # Tasks list
        if not tasks:
            no_tasks = QLabel("No tasks scheduled")
            no_tasks.setStyleSheet("""
                font-size: 14px;
                color: #94a3b8;
                padding: 10px;
                font-style: italic;
            """)
            card_layout.addWidget(no_tasks)
        else:
            # Sort tasks by start time
            sorted_tasks = sorted(tasks, key=lambda x: x['start_time'])
            
            for task in sorted_tasks:
                task_widget = self.create_task_item(task)
                card_layout.addWidget(task_widget)

        card.setLayout(card_layout)
        return card

    def create_task_item(self, task):
        """Create a widget for a single task"""
        task_frame = QFrame()
        task_frame.setStyleSheet("""
            QFrame {
                background-color: #f8fafc;
                border-radius: 8px;
                padding: 12px;
            }
        """)

        task_layout = QHBoxLayout()
        task_layout.setContentsMargins(0, 0, 0, 0)
        task_layout.setSpacing(12)

        # Status icon
        if task['status'] == "Completed":
            status_icon = QLabel("✅")
            status_style = "color: #10b981;"
        else:
            status_icon = QLabel("⏳")
            status_style = "color: #f59e0b;"
        
        status_icon.setStyleSheet(f"""
            font-size: 18px;
            {status_style}
        """)
        status_icon.setFixedWidth(30)

        # Task details
        details_layout = QVBoxLayout()
        details_layout.setSpacing(4)

        task_name = QLabel(task['name'])
        task_name.setStyleSheet("""
            font-size: 15px;
            font-weight: 600;
            color: #0f172a;
        """)

        task_info = QLabel(f"🕐 {task['start_time']}  •  📍 {task['location']}")
        task_info.setStyleSheet("""
            font-size: 13px;
            color: #64748b;
        """)

        details_layout.addWidget(task_name)
        details_layout.addWidget(task_info)

        task_layout.addWidget(status_icon)
        task_layout.addLayout(details_layout, 1)

        task_frame.setLayout(task_layout)
        return task_frame