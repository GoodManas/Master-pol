"""
Вид для управления сотрудниками
"""
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QTableWidget,
    QTableWidgetItem, QHeaderView, QMessageBox, QLabel
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from services.employee_service import EmployeeService
from dialogs.employee_dialog import EmployeeDialog


class EmployeesView(QWidget):
    """Вид для управления сотрудниками"""
    
    def __init__(self):
        super().__init__()
        self.employee_service = EmployeeService()
        self._setup_ui()
        self._load_employees()
    
    def _setup_ui(self):
        """Настройка интерфейса"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        # Заголовок
        header_layout = QHBoxLayout()
        title = QLabel("Управление сотрудниками")
        title.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        title.setStyleSheet("color: #000000;")
        header_layout.addWidget(title)
        header_layout.addStretch()
        
        # Кнопка добавления
        add_btn = QPushButton("+ Добавить сотрудника")
        add_btn.setFont(QFont("Segoe UI", 11))
        add_btn.setFixedHeight(40)
        add_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        add_btn.setStyleSheet("""
            QPushButton {
                background-color: #67BA80;
                color: #FFFFFF;
                border: none;
                border-radius: 5px;
                padding: 8px 20px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #5AA870;
            }
        """)
        add_btn.clicked.connect(self._add_employee)
        header_layout.addWidget(add_btn)
        
        layout.addLayout(header_layout)
        
        # Таблица сотрудников
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels([
            "ID", "ФИО", "Дата рождения", "Паспорт", 
            "Тип сотрудника", "Цех", "Карта доступа"
        ])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.setStyleSheet("""
            QTableWidget {
                background-color: #FFFFFF;
                border: 1px solid #CCCCCC;
                gridline-color: #CCCCCC;
                font-family: Segoe UI;
                font-size: 10pt;
            }
            QTableWidget::item {
                padding: 8px;
            }
            QTableWidget::item:selected {
                background-color: #67BA80;
                color: #FFFFFF;
            }
            QHeaderView::section {
                background-color: #F4E8D3;
                color: #000000;
                padding: 10px;
                border: 1px solid #CCCCCC;
                font-weight: bold;
            }
        """)
        self.table.doubleClicked.connect(self._edit_employee)
        layout.addWidget(self.table)
        
        # Кнопки действий
        buttons_layout = QHBoxLayout()
        buttons_layout.addStretch()
        
        edit_btn = QPushButton("Редактировать")
        edit_btn.setFixedHeight(35)
        edit_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        edit_btn.setStyleSheet("""
            QPushButton {
                background-color: #FFFFFF;
                color: #000000;
                border: 1px solid #CCCCCC;
                border-radius: 5px;
                padding: 6px 20px;
            }
            QPushButton:hover {
                background-color: #F4E8D3;
            }
        """)
        edit_btn.clicked.connect(self._edit_employee)
        buttons_layout.addWidget(edit_btn)
        
        delete_btn = QPushButton("Удалить")
        delete_btn.setFixedHeight(35)
        delete_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        delete_btn.setStyleSheet("""
            QPushButton {
                background-color: #FFFFFF;
                color: #D32F2F;
                border: 1px solid #CCCCCC;
                border-radius: 5px;
                padding: 6px 20px;
            }
            QPushButton:hover {
                background-color: #FFEBEE;
            }
        """)
        delete_btn.clicked.connect(self._delete_employee)
        buttons_layout.addWidget(delete_btn)
        
        layout.addLayout(buttons_layout)
    
    def _load_employees(self):
        """Загрузить список сотрудников"""
        employees = self.employee_service.get_all()
        self.table.setRowCount(len(employees))
        
        for row, employee in enumerate(employees):
            self.table.setItem(row, 0, QTableWidgetItem(str(employee.id)))
            self.table.setItem(row, 1, QTableWidgetItem(employee.full_name))
            self.table.setItem(row, 2, QTableWidgetItem(employee.birth_date.strftime("%d.%m.%Y")))
            passport = f"{employee.passport_series} {employee.passport_number}"
            self.table.setItem(row, 3, QTableWidgetItem(passport))
            self.table.setItem(row, 4, QTableWidgetItem(employee.employee_type))
            workshop = str(employee.workshop_number) if employee.workshop_number else "-"
            self.table.setItem(row, 5, QTableWidgetItem(workshop))
            card = employee.access_card_id if employee.access_card_id else "-"
            self.table.setItem(row, 6, QTableWidgetItem(card))
    
    def _add_employee(self):
        """Добавить нового сотрудника"""
        dialog = EmployeeDialog(self)
        if dialog.exec():
            employee_data = dialog.get_employee_data()
            try:
                self.employee_service.create(employee_data)
                self._load_employees()
                QMessageBox.information(self, "Успех", "Сотрудник успешно добавлен!")
            except Exception as e:
                QMessageBox.critical(self, "Ошибка", f"Не удалось добавить сотрудника:\n{str(e)}")
    
    def _edit_employee(self):
        """Редактировать сотрудника"""
        current_row = self.table.currentRow()
        if current_row < 0:
            QMessageBox.warning(self, "Предупреждение", "Выберите сотрудника для редактирования")
            return
        
        employee_id = int(self.table.item(current_row, 0).text())
        employee = self.employee_service.get_by_id(employee_id)
        
        if employee:
            dialog = EmployeeDialog(self, employee)
            if dialog.exec():
                employee_data = dialog.get_employee_data()
                try:
                    self.employee_service.update(employee_id, employee_data)
                    self._load_employees()
                    QMessageBox.information(self, "Успех", "Сотрудник успешно обновлен!")
                except Exception as e:
                    QMessageBox.critical(self, "Ошибка", f"Не удалось обновить сотрудника:\n{str(e)}")
    
    def _delete_employee(self):
        """Удалить сотрудника"""
        current_row = self.table.currentRow()
        if current_row < 0:
            QMessageBox.warning(self, "Предупреждение", "Выберите сотрудника для удаления")
            return
        
        reply = QMessageBox.question(
            self, "Подтверждение", 
            "Вы уверены, что хотите удалить этого сотрудника?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            employee_id = int(self.table.item(current_row, 0).text())
            try:
                if self.employee_service.delete(employee_id):
                    self._load_employees()
                    QMessageBox.information(self, "Успех", "Сотрудник успешно удален!")
                else:
                    QMessageBox.warning(self, "Ошибка", "Не удалось удалить сотрудника")
            except Exception as e:
                QMessageBox.critical(self, "Ошибка", f"Ошибка при удалении:\n{str(e)}")

