"""
Диалог для добавления поставщика
"""
from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QFormLayout,
    QLineEdit, QDoubleSpinBox, QPushButton
)
from PyQt6.QtCore import Qt


class SupplierDialog(QDialog):
    """Диалог для работы с поставщиком"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Добавить поставщика")
        self.setMinimumWidth(500)
        self._setup_ui()
    
    def _setup_ui(self):
        """Настройка интерфейса"""
        layout = QVBoxLayout(self)
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)
        
        form_layout = QFormLayout()
        form_layout.setSpacing(12)
        
        # Тип
        self.type_edit = QLineEdit()
        self.type_edit.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("Тип:", self.type_edit)
        
        # Название компании
        self.company_name_edit = QLineEdit()
        self.company_name_edit.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("Название компании:", self.company_name_edit)
        
        # ИНН
        self.inn_edit = QLineEdit()
        self.inn_edit.setMaxLength(12)
        self.inn_edit.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("ИНН:", self.inn_edit)
        
        # Рейтинг качества
        self.rating_spin = QDoubleSpinBox()
        self.rating_spin.setMaximum(10.0)
        self.rating_spin.setDecimals(2)
        self.rating_spin.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("Рейтинг качества:", self.rating_spin)
        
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
    
    def _validate_and_accept(self):
        """Валидация и сохранение"""
        if not self.company_name_edit.text().strip():
            return
        if not self.inn_edit.text().strip():
            return
        self.accept()
    
    def get_supplier_data(self):
        """Получить данные поставщика из формы"""
        return {
            "type": self.type_edit.text().strip(),
            "company_name": self.company_name_edit.text().strip(),
            "inn": self.inn_edit.text().strip(),
            "quality_rating": self.rating_spin.value(),
        }

