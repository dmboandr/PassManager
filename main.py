"""
Менеджер паролей — графическое приложение на PySide6.

Запуск:
    python main.py
"""

import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLineEdit, QTableWidget, QTableWidgetItem,
    QHeaderView, QLabel, QListWidget, QSplitter, QFrame,
    QToolButton, QMessageBox, QStatusBar
)
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QFont, QIcon


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Менеджер паролей")
        self.setMinimumSize(900, 600)
        self.resize(960, 640)

        self._setup_ui()

    def _setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # --- Левая панель (категории) ---
        left_panel = QFrame()
        left_panel.setObjectName("leftPanel")
        left_panel.setFixedWidth(200)
        left_layout = QVBoxLayout(left_panel)
        left_layout.setContentsMargins(12, 20, 12, 20)
        left_layout.setSpacing(8)

        title = QLabel("PassKeeper")
        title.setObjectName("appTitle")
        title_font = QFont("Segoe UI", 18, QFont.Weight.Bold)
        title.setFont(title_font)
        left_layout.addWidget(title)

        left_layout.addSpacing(16)

        categories_label = QLabel("Категории")
        categories_label.setObjectName("categoriesLabel")
        cat_font = QFont("Segoe UI", 10)
        categories_label.setFont(cat_font)
        left_layout.addWidget(categories_label)

        self.category_list = QListWidget()
        self.category_list.setObjectName("categoryList")
        for cat in ["Все записи", "Работа", "Личное", "Почта",
                     "Соцсети", "Банки", "Прочее"]:
            self.category_list.addItem(cat)
        self.category_list.setCurrentRow(0)
        left_layout.addWidget(self.category_list)

        left_layout.addStretch()

        version_label = QLabel("v1.0.0")
        version_label.setObjectName("versionLabel")
        version_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        left_layout.addWidget(version_label)

        main_layout.addWidget(left_panel)

        # --- Правая панель (основной контент) ---
        right_panel = QFrame()
        right_panel.setObjectName("rightPanel")
        right_layout = QVBoxLayout(right_panel)
        right_layout.setContentsMargins(20, 20, 20, 20)
        right_layout.setSpacing(12)

        # Поиск
        search_layout = QHBoxLayout()
        self.search_input = QLineEdit()
        self.search_input.setObjectName("searchInput")
        self.search_input.setPlaceholderText("🔍  Поиск по сервису или логину...")
        search_layout.addWidget(self.search_input)

        main_layout.addWidget(right_panel)

        # Кнопки действий
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(8)

        self.btn_add = QPushButton("+ Добавить")
        self.btn_add.setObjectName("btnAdd")
        self.btn_edit = QPushButton("✏  Редактировать")
        self.btn_edit.setObjectName("btnEdit")
        self.btn_delete = QPushButton("🗑  Удалить")
        self.btn_delete.setObjectName("btnDelete")
        self.btn_generate = QPushButton("🎲  Сгенерировать")
        self.btn_generate.setObjectName("btnGenerate")

        btn_layout.addWidget(self.btn_add)
        btn_layout.addWidget(self.btn_edit)
        btn_layout.addWidget(self.btn_delete)
        btn_layout.addWidget(self.btn_generate)
        btn_layout.addStretch()
        right_layout.addLayout(btn_layout)

        # Таблица паролей
        self.table = QTableWidget()
        self.table.setObjectName("passwordTable")
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(
            ["Сервис", "Логин/Email", "Пароль", "Категория", "Добавлено"]
        )
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.horizontalHeader().setSectionResizeMode(
            0, QHeaderView.ResizeMode.Stretch
        )
        self.table.horizontalHeader().setSectionResizeMode(
            1, QHeaderView.ResizeMode.Stretch
        )
        self.table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )
        self.table.setSelectionMode(
            QTableWidget.SelectionMode.SingleSelection
        )
        self.table.setAlternatingRowColors(True)
        self.table.verticalHeader().setVisible(False)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)

        # Заглушка-пример данных
        self.table.setRowCount(3)
        sample = [
            ("GitHub", "user@example.com", "••••••••", "Работа", "2026-05-20"),
            ("VK", "user@mail.ru", "••••••••", "Соцсети", "2026-05-18"),
            ("Tinkoff", "user@tinkoff.ru", "••••••••", "Банки", "2026-05-15"),
        ]
        for row, (service, login, pwd, cat, date) in enumerate(sample):
            self.table.setItem(row, 0, QTableWidgetItem(service))
            self.table.setItem(row, 1, QTableWidgetItem(login))
            self.table.setItem(row, 2, QTableWidgetItem(pwd))
            self.table.setItem(row, 3, QTableWidgetItem(cat))
            self.table.setItem(row, 4, QTableWidgetItem(date))

        right_layout.addWidget(self.table)

        # Статус-бар
        self.status_bar = QStatusBar()
        self.status_bar.setObjectName("statusBar")
        self.status_bar.showMessage("Готово • 3 записи")
        self.setStatusBar(self.status_bar)

        # --- Стилизация ---
        self.setStyleSheet("""
            /* Глобальный фон */
            QMainWindow, QWidget {
                background-color: #1e1e2e;
                color: #cdd6f4;
                font-family: "Segoe UI", "Arial", sans-serif;
            }

            /* Левая панель */
            #leftPanel {
                background-color: #181825;
                border-right: 1px solid #313244;
            }

            #appTitle {
                color: #cba6f7;
                font-size: 20px;
                padding: 0;
            }

            #categoriesLabel {
                color: #6c7086;
                font-size: 10px;
                text-transform: uppercase;
                letter-spacing: 1px;
            }

            #categoryList {
                background-color: transparent;
                border: none;
                font-size: 14px;
                color: #cdd6f4;
                outline: none;
            }
            #categoryList::item {
                padding: 8px 12px;
                border-radius: 6px;
            }
            #categoryList::item:selected {
                background-color: #313244;
                color: #cba6f7;
            }
            #categoryList::item:hover:!selected {
                background-color: #252536;
            }

            #versionLabel {
                color: #585b70;
                font-size: 11px;
            }

            /* Правая панель */
            #rightPanel {
                background-color: #1e1e2e;
            }

            /* Поиск */
            #searchInput {
                background-color: #313244;
                border: 1px solid #45475a;
                border-radius: 8px;
                padding: 10px 14px;
                font-size: 14px;
                color: #cdd6f4;
                min-height: 20px;
            }
            #searchInput:focus {
                border-color: #cba6f7;
            }

            /* Кнопки */
            QPushButton {
                background-color: #313244;
                border: 1px solid #45475a;
                border-radius: 8px;
                padding: 8px 18px;
                font-size: 13px;
                color: #cdd6f4;
                min-height: 20px;
            }
            QPushButton:hover {
                background-color: #45475a;
                border-color: #585b70;
            }
            QPushButton:pressed {
                background-color: #585b70;
            }

            #btnAdd {
                background-color: #a6e3a1;
                color: #1e1e2e;
                border: none;
                font-weight: bold;
            }
            #btnAdd:hover {
                background-color: #94e2d5;
            }
            #btnAdd:pressed {
                background-color: #74c7a4;
            }

            #btnDelete {
                color: #f38ba8;
            }

            /* Таблица */
            #passwordTable {
                background-color: #1e1e2e;
                border: 1px solid #313244;
                border-radius: 8px;
                font-size: 13px;
                color: #cdd6f4;
                gridline-color: #313244;
            }
            #passwordTable::item {
                padding: 6px 12px;
            }
            #passwordTable::item:selected {
                background-color: #313244;
                color: #cba6f7;
            }
            #passwordTable QHeaderView::section {
                background-color: #181825;
                color: #6c7086;
                padding: 10px 12px;
                border: none;
                border-bottom: 1px solid #313244;
                font-weight: bold;
                font-size: 11px;
                text-transform: uppercase;
            }

            /* Статус-бар */
            #statusBar {
                background-color: #181825;
                border-top: 1px solid #313244;
                font-size: 12px;
                color: #6c7086;
                padding: 4px 12px;
            }
        """)

    def show_add_dialog(self):
        """Заглушка — будет открывать диалог добавления записи."""
        QMessageBox.information(
            self, "Добавить запись",
            "Здесь будет форма для добавления нового пароля."
        )


def main():
    app = QApplication(sys.argv)
    app.setApplicationName("PassKeeper")
    app.setOrganizationName("PM_Project")

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
