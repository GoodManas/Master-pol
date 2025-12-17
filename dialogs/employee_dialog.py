"""
Диалог для добавления/редактирования сотрудника
"""
from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QFormLayout,
    QLineEdit, QDateEdit, QComboBox, QCheckBox, QPushButton, QSpinBox
)
from PyQt6.QtCore import Qt, QDate
from PyQt6.QtGui import QFont
from models import Employee
from datetime import datetime


class EmployeeDialog(QDialog):
    """Диалог для работы с сотрудником"""
    
    def __init__(self, parent=None, employee: Employee = None):
        super().__init__(parent)
        self.employee = employee
        self.setWindowTitle("Добавить сотрудника" if employee is None else "Редактировать сотрудника")
        self.setMinimumWidth(500)
        self._setup_ui()
        if employee:
            self._load_employee_data()
    
    def _setup_ui(self):
        """Настройка интерфейса"""
        layout = QVBoxLayout(self)
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)
        
        form_layout = QFormLayout()
        form_layout.setSpacing(12)
        
        # ФИО
        self.full_name_edit = QLineEdit()
        self.full_name_edit.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("ФИО:", self.full_name_edit)
        
        # Дата рождения
        self.birth_date_edit = QDateEdit()
        self.birth_date_edit.setCalendarPopup(True)
        self.birth_date_edit.setDate(QDate.currentDate().addYears(-30))
        self.birth_date_edit.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("Дата рождения:", self.birth_date_edit)
        
        # Паспорт
        passport_layout = QHBoxLayout()
        self.passport_series_edit = QLineEdit()
        self.passport_series_edit.setMaxLength(4)
        self.passport_series_edit.setPlaceholderText("Серия")
        self.passport_series_edit.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        passport_layout.addWidget(self.passport_series_edit)
        
        self.passport_number_edit = QLineEdit()
        self.passport_number_edit.setMaxLength(6)
        self.passport_number_edit.setPlaceholderText("Номер")
        self.passport_number_edit.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        passport_layout.addWidget(self.passport_number_edit)
        form_layout.addRow("Паспорт:", passport_layout)
        
        # Банковские реквизиты
        self.bank_account_edit = QLineEdit()
        self.bank_account_edit.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("Банковские реквизиты:", self.bank_account_edit)
        
        # Наличие семьи
        self.has_family_check = QCheckBox()
        form_layout.addRow("Наличие семьи:", self.has_family_check)
        
        # Состояние здоровья
        self.health_status_edit = QLineEdit()
        self.health_status_edit.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("Состояние здоровья:", self.health_status_edit)
        
        # Тип сотрудника
        self.employee_type_combo = QComboBox()
        self.employee_type_combo.addItems(["regular", "manager", "production_master"])
        self.employee_type_combo.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("Тип сотрудника:", self.employee_type_combo)
        
        # Номер цеха
        self.workshop_spin = QSpinBox()
        self.workshop_spin.setMinimum(0)
        self.workshop_spin.setMaximum(99)
        self.workshop_spin.setSpecialValueText("-")
        self.workshop_spin.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("Номер цеха:", self.workshop_spin)
        
        # Карта доступа
        self.access_card_edit = QLineEdit()
        self.access_card_edit.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("ID карты доступа:", self.access_card_edit)
        
        layout.addLayout(form_layout)
        
        # Кнопки
        buttons_layout = QHBoxLayout()
        buttons_layout.addStretch()
        
        cancel_btn = QPushButton("Отмена")
        cancel_btn.setFixedHeight(35)
        cancel_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        cancel_btn.setStyleSheet("""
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
        cancel_btn.clicked.connect(self.reject)
        buttons_layout.addWidget(cancel_btn)
        
        save_btn = QPushButton("Сохранить")
        save_btn.setFixedHeight(35)
        save_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        save_btn.setStyleSheet("""
            QPushButton {
                background-color: #67BA80;
                color: #FFFFFF;
                border: none;
                border-radius: 5px;
                padding: 6px 20px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #5AA870;
            }
        """)
        save_btn.clicked.connect(self._validate_and_accept)
        buttons_layout.addWidget(save_btn)
        
        layout.addLayout(buttons_layout)
    
    def _load_employee_data(self):
        """Загрузить данные сотрудника в форму"""
        if self.employee:
            self.full_name_edit.setText(self.employee.full_name)
            self.birth_date_edit.setDate(QDate.fromString(
                self.employee.birth_date.strftime("%Y-%m-%d"), "yyyy-MM-dd"
            ))
            self.passport_series_edit.setText(self.employee.passport_series)
            self.passport_number_edit.setText(self.employee.passport_number)
            self.bank_account_edit.setText(self.employee.bank_account)
            self.has_family_check.setChecked(self.employee.has_family)
            self.health_status_edit.setText(self.employee.health_status or "")
            index = self.employee_type_combo.findText(self.employee.employee_type)
            if index >= 0:
                self.employee_type_combo.setCurrentIndex(index)
            if self.employee.workshop_number:
                self.workshop_spin.setValue(self.employee.workshop_number)
            if self.employee.access_card_id:
                self.access_card_edit.setText(self.employee.access_card_id)
    
    def _validate_and_accept(self):
        """Валидация и сохранение"""
        if not self.full_name_edit.text().strip():
            return
        if not self.passport_series_edit.text().strip():
            return
        if not self.passport_number_edit.text().strip():
            return
        self.accept()
    
    def get_employee_data(self):
        """Получить данные сотрудника из формы"""
        workshop = self.workshop_spin.value() if self.workshop_spin.value() > 0 else None
        return {
            "full_name": self.full_name_edit.text().strip(),
            "birth_date": self.birth_date_edit.date().toPyDate(),
            "passport_series": self.passport_series_edit.text().strip(),
            "passport_number": self.passport_number_edit.text().strip(),
            "bank_account": self.bank_account_edit.text().strip(),
            "has_family": self.has_family_check.isChecked(),
            "health_status": self.health_status_edit.text().strip() or None,
            "employee_type": self.employee_type_combo.currentText(),
            "workshop_number": workshop,
            "access_card_id": self.access_card_edit.text().strip() or None,
        }

