"""
Диалог для добавления/редактирования материала
"""
from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QFormLayout,
    QLineEdit, QTextEdit, QDoubleSpinBox, QSpinBox, QComboBox, QPushButton
)
from PyQt6.QtCore import Qt
from models import Material, Supplier


class MaterialDialog(QDialog):
    """Диалог для работы с материалом"""
    
    def __init__(self, parent=None, suppliers=None, material: Material = None):
        super().__init__(parent)
        self.material = material
        self.suppliers = suppliers or []
        self.setWindowTitle("Добавить материал" if material is None else "Редактировать материал")
        self.setMinimumWidth(500)
        self._setup_ui()
        if material:
            self._load_material_data()
    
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
        
        # Наименование
        self.name_edit = QLineEdit()
        self.name_edit.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("Наименование:", self.name_edit)
        
        # Поставщик
        self.supplier_combo = QComboBox()
        self.supplier_combo.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        for supplier in self.suppliers:
            self.supplier_combo.addItem(f"{supplier.company_name} (ID: {supplier.id})", supplier.id)
        form_layout.addRow("Поставщик:", self.supplier_combo)
        
        # Количество в упаковке
        self.quantity_per_package_spin = QSpinBox()
        self.quantity_per_package_spin.setMinimum(1)
        self.quantity_per_package_spin.setMaximum(99999)
        self.quantity_per_package_spin.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("Количество в упаковке:", self.quantity_per_package_spin)
        
        # Единица измерения
        self.unit_edit = QLineEdit()
        self.unit_edit.setPlaceholderText("шт, кг, м и т.д.")
        self.unit_edit.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("Единица измерения:", self.unit_edit)
        
        # Описание
        self.description_edit = QTextEdit()
        self.description_edit.setMaximumHeight(80)
        self.description_edit.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("Описание:", self.description_edit)
        
        # Стоимость
        self.cost_spin = QDoubleSpinBox()
        self.cost_spin.setMaximum(999999.99)
        self.cost_spin.setDecimals(2)
        self.cost_spin.setPrefix("₽ ")
        self.cost_spin.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("Стоимость:", self.cost_spin)
        
        # Количество на складе
        self.quantity_spin = QDoubleSpinBox()
        self.quantity_spin.setMaximum(999999.99)
        self.quantity_spin.setDecimals(2)
        self.quantity_spin.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("Количество на складе:", self.quantity_spin)
        
        # Минимальное допустимое количество
        self.min_quantity_spin = QDoubleSpinBox()
        self.min_quantity_spin.setMaximum(999999.99)
        self.min_quantity_spin.setDecimals(2)
        self.min_quantity_spin.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("Мин. допустимое количество:", self.min_quantity_spin)
        
        # Процент брака
        self.defect_spin = QDoubleSpinBox()
        self.defect_spin.setMaximum(100.0)
        self.defect_spin.setDecimals(2)
        self.defect_spin.setSuffix(" %")
        self.defect_spin.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("Процент брака:", self.defect_spin)
        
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
    
    def _load_material_data(self):
        """Загрузить данные материала в форму"""
        if self.material:
            self.type_edit.setText(self.material.type)
            self.name_edit.setText(self.material.name)
            # Найти индекс поставщика
            for i in range(self.supplier_combo.count()):
                if self.supplier_combo.itemData(i) == self.material.supplier_id:
                    self.supplier_combo.setCurrentIndex(i)
                    break
            self.quantity_per_package_spin.setValue(self.material.quantity_per_package)
            self.unit_edit.setText(self.material.unit_of_measure)
            self.description_edit.setPlainText(self.material.description or "")
            self.cost_spin.setValue(self.material.cost)
            self.quantity_spin.setValue(self.material.quantity_in_stock)
            self.min_quantity_spin.setValue(self.material.minimum_allowed_quantity)
            self.defect_spin.setValue(self.material.defect_percentage)
    
    def _validate_and_accept(self):
        """Валидация и сохранение"""
        if not self.name_edit.text().strip():
            return
        if self.supplier_combo.currentIndex() < 0:
            return
        self.accept()
    
    def get_material_data(self):
        """Получить данные материала из формы"""
        return {
            "type": self.type_edit.text().strip(),
            "name": self.name_edit.text().strip(),
            "supplier_id": self.supplier_combo.currentData(),
            "quantity_per_package": self.quantity_per_package_spin.value(),
            "unit_of_measure": self.unit_edit.text().strip(),
            "description": self.description_edit.toPlainText().strip() or None,
            "cost": self.cost_spin.value(),
            "quantity_in_stock": self.quantity_spin.value(),
            "minimum_allowed_quantity": self.min_quantity_spin.value(),
            "defect_percentage": self.defect_spin.value(),
        }

