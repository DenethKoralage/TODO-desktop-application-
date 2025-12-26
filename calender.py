from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QCalendarWidget, QFrame, QLabel
)
from PyQt6.QtCore import Qt, QDate
from PyQt6.QtGui import QTextCharFormat, QColor, QFont


class CalendarPage(QWidget):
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
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)

        # Calendar container
        calendar_container = QFrame()
        calendar_container.setStyleSheet("""
            QFrame {
                background-color: #ffffff;
                border: 1px solid #e2e8f0;
                border-radius: 15px;
                padding: 25px;
            }
        """)
        calendar_layout = QVBoxLayout()

        calendar_title = QLabel("Select a Date")
        calendar_title.setStyleSheet("""
            font-size: 22px;
            font-weight: bold;
            color: #0f172a;
            margin-bottom: 15px;
        """)

        # Calendar widget
        self.calendar = QCalendarWidget()
        self.calendar.setGridVisible(True)
        self.calendar.setVerticalHeaderFormat(
            QCalendarWidget.VerticalHeaderFormat.NoVerticalHeader
        )
        
        # Highlight today's date
        today_format = QTextCharFormat()
        today_format.setBackground(QColor("#3b82f6"))
        today_format.setForeground(QColor("#ffffff"))
        today_format.setFontWeight(QFont.Weight.Bold)
        self.calendar.setDateTextFormat(QDate.currentDate(), today_format)
        
        self.calendar.setStyleSheet("""
            QCalendarWidget {
                background-color: #f8fafc;
                border-radius: 12px;
            }
            
            /* Navigation bar */
            QCalendarWidget QWidget#qt_calendar_navigationbar {
                background-color: #ffffff;
                padding: 8px;
            }
            
            /* Month/Year buttons */
            QCalendarWidget QToolButton {
                color: #1e293b;
                background-color: #f1f5f9;
                border: 1px solid #e2e8f0;
                border-radius: 6px;
                padding: 8px;
                font-size: 14px;
                font-weight: bold;
                margin: 2px;
            }
            
            QCalendarWidget QToolButton:hover {
                background-color: #e2e8f0;
                border-color: #cbd5e1;
            }
            
            QCalendarWidget QToolButton::menu-indicator {
                image: none;
            }
            
            /* Day names header */
            QCalendarWidget QWidget {
                alternate-background-color: #ffffff;
                color: #64748b;
            }
            
            QCalendarWidget QAbstractItemView:enabled {
                background-color: #f8fafc;
                color: #334155;
                selection-background-color: #3b82f6;
                selection-color: #ffffff;
                font-size: 13px;
                border-radius: 8px;
                padding: 5px;
            }
            
            QCalendarWidget QAbstractItemView:disabled {
                color: #cbd5e1;
            }
            
            /* Day cells */
            QCalendarWidget QTableView {
                border: none;
            }
        """)
        
        self.calendar.clicked.connect(self.open_task_page)

        calendar_layout.addWidget(calendar_title)
        calendar_layout.addWidget(self.calendar)
        calendar_container.setLayout(calendar_layout)

        layout.addWidget(calendar_container)
        self.setLayout(layout)

    def open_task_page(self):
        """Navigate to task page with selected date"""
        selected_date = self.calendar.selectedDate().toString("yyyy-MM-dd")
        task_page = self.stacked_widget.widget(2)
        task_page.load_tasks_for_date(selected_date)
        self.stacked_widget.setCurrentIndex(2)