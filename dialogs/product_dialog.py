"""
Диалог для добавления/редактирования продукции
"""
from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QFormLayout,
    QLineEdit, QTextEdit, QDoubleSpinBox, QSpinBox,
    QPushButton, QLabel
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from models import Product


class ProductDialog(QDialog):
    """Диалог для работы с продукцией"""
    
    def __init__(self, parent=None, product: Product = None):
        super().__init__(parent)
        self.product = product
        self.setWindowTitle("Добавить продукцию" if product is None else "Редактировать продукцию")
        self.setMinimumWidth(500)
        self._setup_ui()
        if product:
            self._load_product_data()
    
    def _setup_ui(self):
        """Настройка интерфейса"""
        layout = QVBoxLayout(self)
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)
        
        form_layout = QFormLayout()
        form_layout.setSpacing(12)
        
        # Артикул
        self.article_edit = QLineEdit()
        self.article_edit.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("Артикул:", self.article_edit)
        
        # Тип
        self.type_edit = QLineEdit()
        self.type_edit.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("Тип:", self.type_edit)
        
        # Наименование
        self.name_edit = QLineEdit()
        self.name_edit.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("Наименование:", self.name_edit)
        
        # Описание
        self.description_edit = QTextEdit()
        self.description_edit.setMaximumHeight(80)
        self.description_edit.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("Описание:", self.description_edit)
        
        # Цена для партнера
        self.price_spin = QDoubleSpinBox()
        self.price_spin.setMaximum(999999.99)
        self.price_spin.setDecimals(2)
        self.price_spin.setPrefix("₽ ")
        self.price_spin.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("Цена для партнера:", self.price_spin)
        
        # Размеры
        size_layout = QHBoxLayout()
        self.length_spin = QDoubleSpinBox()
        self.length_spin.setMaximum(9999.99)
        self.length_spin.setSuffix(" см")
        self.length_spin.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        size_layout.addWidget(QLabel("Длина:"))
        size_layout.addWidget(self.length_spin)
        
        self.width_spin = QDoubleSpinBox()
        self.width_spin.setMaximum(9999.99)
        self.width_spin.setSuffix(" см")
        self.width_spin.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        size_layout.addWidget(QLabel("Ширина:"))
        size_layout.addWidget(self.width_spin)
        
        self.height_spin = QDoubleSpinBox()
        self.height_spin.setMaximum(9999.99)
        self.height_spin.setSuffix(" см")
        self.height_spin.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        size_layout.addWidget(QLabel("Высота:"))
        size_layout.addWidget(self.height_spin)
        
        form_layout.addRow("Размеры упаковки:", size_layout)
        
        # Вес
        weight_layout = QHBoxLayout()
        self.weight_without_spin = QDoubleSpinBox()
        self.weight_without_spin.setMaximum(9999.99)
        self.weight_without_spin.setSuffix(" кг")
        self.weight_without_spin.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        weight_layout.addWidget(QLabel("Без упаковки:"))
        weight_layout.addWidget(self.weight_without_spin)
        
        self.weight_with_spin = QDoubleSpinBox()
        self.weight_with_spin.setMaximum(9999.99)
        self.weight_with_spin.setSuffix(" кг")
        self.weight_with_spin.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        weight_layout.addWidget(QLabel("С упаковкой:"))
        weight_layout.addWidget(self.weight_with_spin)
        
        form_layout.addRow("Вес:", weight_layout)
        
        # Время изготовления
        self.production_time_spin = QSpinBox()
        self.production_time_spin.setMaximum(9999)
        self.production_time_spin.setSuffix(" часов")
        self.production_time_spin.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("Время изготовления:", self.production_time_spin)
        
        # Цех
        self.workshop_spin = QSpinBox()
        self.workshop_spin.setMinimum(1)
        self.workshop_spin.setMaximum(99)
        self.workshop_spin.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("Номер цеха:", self.workshop_spin)
        
        # Количество рабочих
        self.workers_spin = QSpinBox()
        self.workers_spin.setMinimum(1)
        self.workers_spin.setMaximum(100)
        self.workers_spin.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("Количество рабочих:", self.workers_spin)
        
        # Себестоимость
        self.cost_price_spin = QDoubleSpinBox()
        self.cost_price_spin.setMaximum(999999.99)
        self.cost_price_spin.setDecimals(2)
        self.cost_price_spin.setPrefix("₽ ")
        self.cost_price_spin.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("Себестоимость:", self.cost_price_spin)
        
        # Номер стандарта
        self.standard_edit = QLineEdit()
        self.standard_edit.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("Номер стандарта:", self.standard_edit)
        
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
    
    def _load_product_data(self):
        """Загрузить данные продукта в форму"""
        if self.product:
            self.article_edit.setText(self.product.article)
            self.type_edit.setText(self.product.type)
            self.name_edit.setText(self.product.name)
            self.description_edit.setPlainText(self.product.description or "")
            self.price_spin.setValue(self.product.minimum_partner_price)
            self.length_spin.setValue(self.product.length)
            self.width_spin.setValue(self.product.width)
            self.height_spin.setValue(self.product.height)
            self.weight_without_spin.setValue(self.product.weight_without_package)
            self.weight_with_spin.setValue(self.product.weight_with_package)
            self.production_time_spin.setValue(self.product.production_time_hours)
            self.workshop_spin.setValue(self.product.workshop_number)
            self.workers_spin.setValue(self.product.required_workers)
            self.cost_price_spin.setValue(self.product.cost_price)
            self.standard_edit.setText(self.product.standard_number)
    
    def _validate_and_accept(self):
        """Валидация и сохранение"""
        if not self.article_edit.text().strip():
            return
        if not self.name_edit.text().strip():
            return
        self.accept()
    
    def get_product_data(self):
        """Получить данные продукта из формы"""
        return {
            "article": self.article_edit.text().strip(),
            "type": self.type_edit.text().strip(),
            "name": self.name_edit.text().strip(),
            "description": self.description_edit.toPlainText().strip(),
            "minimum_partner_price": self.price_spin.value(),
            "length": self.length_spin.value(),
            "width": self.width_spin.value(),
            "height": self.height_spin.value(),
            "weight_without_package": self.weight_without_spin.value(),
            "weight_with_package": self.weight_with_spin.value(),
            "production_time_hours": self.production_time_spin.value(),
            "workshop_number": self.workshop_spin.value(),
            "required_workers": self.workers_spin.value(),
            "cost_price": self.cost_price_spin.value(),
            "standard_number": self.standard_edit.text().strip(),
        }

