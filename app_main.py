from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QStackedWidget, 
    QHBoxLayout, QPushButton, QLabel, QFrame
)
from PyQt6.QtCore import Qt
import sys
from calender import CalendarPage
from tasks_page import TaskPage
from schedule_page import SchedulePage


class Sidebar(QWidget):
    """Navigation sidebar with app branding and page links"""
    def __init__(self, stacked_widget):
        super().__init__()
        self.stacked_widget = stacked_widget
        self.setFixedWidth(220)
        self.setStyleSheet("""
            QWidget {
                background-color: #ffffff;
                border-right: 1px solid #e2e8f0;
            }
        """)
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout()
        layout.setSpacing(10)
        layout.setContentsMargins(15, 25, 15, 25)

        # App title
        title = QLabel("📅 Schedulora")
        title.setStyleSheet("""
            font-size: 24px;
            font-weight: bold;
            color: #0f172a;
            margin-bottom: 10px;
            padding: 10px;
        """)
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Subtitle
        subtitle = QLabel("Your Smart\nTask Manager")
        subtitle.setStyleSheet("""
            font-size: 14px;
            color: #64748b;
            margin-bottom: 30px;
            padding: 5px;
        """)
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setWordWrap(True)

        # Navigation buttons
        self.calendar_btn = self.create_nav_button("🗓️  Calendar", 0)
        self.schedule_btn = self.create_nav_button("📆  Schedule", 1)
        
        # Initially set calendar as active
        self.set_active_button(self.calendar_btn)

        # Info section
        info_frame = QFrame()
        info_frame.setStyleSheet("""
            QFrame {
                background-color: #f1f5f9;
                border-radius: 10px;
                padding: 15px;
            }
        """)
        info_layout = QVBoxLayout()
        info_layout.setSpacing(10)
        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addWidget(self.schedule_btn)
        layout.addWidget(self.calendar_btn)
        layout.addStretch()
        layout.addWidget(info_frame)
        self.setLayout(layout)

    def create_nav_button(self, text, page_index):
        """Create a navigation button"""
        btn = QPushButton(text)
        btn.setFixedHeight(45)
        btn.setCursor(Qt.CursorShape.PointingHandCursor)
        btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: #64748b;
                border: none;
                border-radius: 8px;
                padding: 0px 15px;
                font-size: 15px;
                font-weight: 600;
                text-align: left;
            }
            QPushButton:hover {
                background-color: #f1f5f9;
                color: #334155;
            }
        """)
        btn.clicked.connect(lambda: self.navigate_to(page_index, btn))
        return btn

    def navigate_to(self, page_index, clicked_button):
        """Navigate to selected page"""
        self.stacked_widget.setCurrentIndex(page_index)
        # Update button styles
        self.set_active_button(clicked_button)
        
        # Reload schedule if navigating to schedule page
        if page_index == 1:
            schedule_page = self.stacked_widget.widget(1)
            schedule_page.load_schedule()

    def set_active_button(self, active_btn):
        """Update button styles to show active page"""
        # Reset all buttons
        for btn in [self.calendar_btn, self.schedule_btn]:
            btn.setStyleSheet("""
                QPushButton {
                    background-color: transparent;
                    color: #64748b;
                    border: none;
                    border-radius: 8px;
                    padding: 0px 15px;
                    font-size: 15px;
                    font-weight: 600;
                    text-align: left;
                }
                QPushButton:hover {
                    background-color: #f1f5f9;
                    color: #334155;
                }
            """)
        
        # Set active button style
        active_btn.setStyleSheet("""
            QPushButton {
                background-color: #3b82f6;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 0px 15px;
                font-size: 15px;
                font-weight: 600;
                text-align: left;
            }
            QPushButton:hover {
                background-color: #2563eb;
            }
        """)


class MainWindow(QWidget):
    """Main application window"""
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Schedulora - Smart Task Manager")
        self.setGeometry(100, 100, 1200, 800)
        self.setMinimumSize(1000, 650)

        # Main layout with sidebar
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Stack to switch between pages
        self.stacked_widget = QStackedWidget()
        
        # Create pages
        self.calendar_page = CalendarPage(self.stacked_widget)
        self.schedule_page = SchedulePage(self.stacked_widget)
        self.task_page = TaskPage(self.stacked_widget)

        # Add pages to stack (order matters for index)
        self.stacked_widget.addWidget(self.calendar_page)  # Index 0
        self.stacked_widget.addWidget(self.schedule_page)  # Index 1
        self.stacked_widget.addWidget(self.task_page)      # Index 2

        # Create sidebar
        self.sidebar = Sidebar(self.stacked_widget)

        # Add sidebar and pages to main layout
        main_layout.addWidget(self.sidebar)
        main_layout.addWidget(self.stacked_widget, 1)
        self.setLayout(main_layout)

        # Set window background
        self.setStyleSheet("""
            QWidget {
                background-color: #f8fafc;
                color: #1e293b;
                font-family: 'Segoe UI', Arial, sans-serif;
            }
        """)


def main():
    """Application entry point"""
    app = QApplication(sys.argv)
    
    # Set application-wide font
    font = app.font()
    font.setFamily("Segoe UI")
    font.setPointSize(10)
    app.setFont(font)
    
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()