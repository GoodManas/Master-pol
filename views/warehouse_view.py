"""
Вид для управления складом и материалами
"""
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QTableWidget,
    QTableWidgetItem, QHeaderView, QMessageBox, QLabel, QTabWidget
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from services.material_service import MaterialService, SupplierService
from dialogs.material_dialog import MaterialDialog
from dialogs.supplier_dialog import SupplierDialog


class WarehouseView(QWidget):
    """Вид для управления складом и материалами"""
    
    def __init__(self):
        super().__init__()
        self.material_service = MaterialService()
        self.supplier_service = SupplierService()
        self._setup_ui()
        self._load_materials()
        self._load_suppliers()
    
    def _setup_ui(self):
        """Настройка интерфейса"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        # Заголовок
        title = QLabel("Управление складом и материалами")
        title.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        title.setStyleSheet("color: #000000;")
        layout.addWidget(title)
        
        # Вкладки
        self.tabs = QTabWidget()
        self.tabs.setStyleSheet("""
            QTabWidget::pane {
                border: 1px solid #CCCCCC;
                background-color: #FFFFFF;
            }
            QTabBar::tab {
                background-color: #F4E8D3;
                color: #000000;
                padding: 10px 20px;
                border: 1px solid #CCCCCC;
                border-bottom: none;
            }
            QTabBar::tab:selected {
                background-color: #67BA80;
                color: #FFFFFF;
            }
        """)
        
        # Вкладка материалов
        materials_tab = QWidget()
        materials_layout = QVBoxLayout(materials_tab)
        materials_layout.setContentsMargins(0, 0, 0, 0)
        
        # Кнопка добавления материала
        add_material_btn = QPushButton("+ Добавить материал")
        add_material_btn.setFont(QFont("Segoe UI", 11))
        add_material_btn.setFixedHeight(40)
        add_material_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        add_material_btn.setStyleSheet("""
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
        add_material_btn.clicked.connect(self._add_material)
        materials_layout.addWidget(add_material_btn)
        
        # Таблица материалов
        self.materials_table = QTableWidget()
        self.materials_table.setColumnCount(8)
        self.materials_table.setHorizontalHeaderLabels([
            "ID", "Тип", "Наименование", "Поставщик", 
            "Стоимость", "На складе", "Мин. количество", "Процент брака"
        ])
        self.materials_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.materials_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.materials_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.materials_table.setStyleSheet("""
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
        self.materials_table.doubleClicked.connect(self._edit_material)
        materials_layout.addWidget(self.materials_table)
        
        # Кнопки для материалов
        material_buttons = QHBoxLayout()
        material_buttons.addStretch()
        
        edit_material_btn = QPushButton("Редактировать")
        edit_material_btn.setFixedHeight(35)
        edit_material_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        edit_material_btn.setStyleSheet("""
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
        edit_material_btn.clicked.connect(self._edit_material)
        material_buttons.addWidget(edit_material_btn)
        
        delete_material_btn = QPushButton("Удалить")
        delete_material_btn.setFixedHeight(35)
        delete_material_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        delete_material_btn.setStyleSheet("""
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
        delete_material_btn.clicked.connect(self._delete_material)
        material_buttons.addWidget(delete_material_btn)
        
        materials_layout.addLayout(material_buttons)
        
        # Вкладка поставщиков
        suppliers_tab = QWidget()
        suppliers_layout = QVBoxLayout(suppliers_tab)
        suppliers_layout.setContentsMargins(0, 0, 0, 0)
        
        # Кнопка добавления поставщика
        add_supplier_btn = QPushButton("+ Добавить поставщика")
        add_supplier_btn.setFont(QFont("Segoe UI", 11))
        add_supplier_btn.setFixedHeight(40)
        add_supplier_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        add_supplier_btn.setStyleSheet("""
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
        add_supplier_btn.clicked.connect(self._add_supplier)
        suppliers_layout.addWidget(add_supplier_btn)
        
        # Таблица поставщиков
        self.suppliers_table = QTableWidget()
        self.suppliers_table.setColumnCount(5)
        self.suppliers_table.setHorizontalHeaderLabels([
            "ID", "Тип", "Название компании", "ИНН", "Рейтинг качества"
        ])
        self.suppliers_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.suppliers_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.suppliers_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.suppliers_table.setStyleSheet("""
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
        suppliers_layout.addWidget(self.suppliers_table)
        
        self.tabs.addTab(materials_tab, "Материалы")
        self.tabs.addTab(suppliers_tab, "Поставщики")
        
        layout.addWidget(self.tabs)
    
    def _load_materials(self):
        """Загрузить список материалов"""
        materials = self.material_service.get_all()
        self.materials_table.setRowCount(len(materials))
        
        for row, material in enumerate(materials):
            self.materials_table.setItem(row, 0, QTableWidgetItem(str(material.id)))
            self.materials_table.setItem(row, 1, QTableWidgetItem(material.type))
            self.materials_table.setItem(row, 2, QTableWidgetItem(material.name))
            supplier_name = material.supplier.company_name if material.supplier else "-"
            self.materials_table.setItem(row, 3, QTableWidgetItem(supplier_name))
            self.materials_table.setItem(row, 4, QTableWidgetItem(f"{material.cost:.2f} ₽"))
            self.materials_table.setItem(row, 5, QTableWidgetItem(f"{material.quantity_in_stock:.2f}"))
            self.materials_table.setItem(row, 6, QTableWidgetItem(f"{material.minimum_allowed_quantity:.2f}"))
            self.materials_table.setItem(row, 7, QTableWidgetItem(f"{material.defect_percentage:.2f}%"))
    
    def _load_suppliers(self):
        """Загрузить список поставщиков"""
        suppliers = self.supplier_service.get_all()
        self.suppliers_table.setRowCount(len(suppliers))
        
        for row, supplier in enumerate(suppliers):
            self.suppliers_table.setItem(row, 0, QTableWidgetItem(str(supplier.id)))
            self.suppliers_table.setItem(row, 1, QTableWidgetItem(supplier.type))
            self.suppliers_table.setItem(row, 2, QTableWidgetItem(supplier.company_name))
            self.suppliers_table.setItem(row, 3, QTableWidgetItem(supplier.inn))
            self.suppliers_table.setItem(row, 4, QTableWidgetItem(f"{supplier.quality_rating:.2f}"))
    
    def _add_material(self):
        """Добавить новый материал"""
        dialog = MaterialDialog(self, self.supplier_service.get_all())
        if dialog.exec():
            material_data = dialog.get_material_data()
            try:
                self.material_service.create(material_data)
                self._load_materials()
                QMessageBox.information(self, "Успех", "Материал успешно добавлен!")
            except Exception as e:
                QMessageBox.critical(self, "Ошибка", f"Не удалось добавить материал:\n{str(e)}")
    
    def _edit_material(self):
        """Редактировать материал"""
        current_row = self.materials_table.currentRow()
        if current_row < 0:
            QMessageBox.warning(self, "Предупреждение", "Выберите материал для редактирования")
            return
        
        material_id = int(self.materials_table.item(current_row, 0).text())
        material = self.material_service.get_by_id(material_id)
        
        if material:
            dialog = MaterialDialog(self, self.supplier_service.get_all(), material)
            if dialog.exec():
                material_data = dialog.get_material_data()
                try:
                    self.material_service.update(material_id, material_data)
                    self._load_materials()
                    QMessageBox.information(self, "Успех", "Материал успешно обновлен!")
                except Exception as e:
                    QMessageBox.critical(self, "Ошибка", f"Не удалось обновить материал:\n{str(e)}")
    
    def _delete_material(self):
        """Удалить материал"""
        current_row = self.materials_table.currentRow()
        if current_row < 0:
            QMessageBox.warning(self, "Предупреждение", "Выберите материал для удаления")
            return
        
        reply = QMessageBox.question(
            self, "Подтверждение", 
            "Вы уверены, что хотите удалить этот материал?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            material_id = int(self.materials_table.item(current_row, 0).text())
            try:
                if self.material_service.delete(material_id):
                    self._load_materials()
                    QMessageBox.information(self, "Успех", "Материал успешно удален!")
                else:
                    QMessageBox.warning(self, "Ошибка", "Не удалось удалить материал")
            except Exception as e:
                QMessageBox.critical(self, "Ошибка", f"Ошибка при удалении:\n{str(e)}")
    
    def _add_supplier(self):
        """Добавить нового поставщика"""
        dialog = SupplierDialog(self)
        if dialog.exec():
            supplier_data = dialog.get_supplier_data()
            try:
                self.supplier_service.create(supplier_data)
                self._load_suppliers()
                QMessageBox.information(self, "Успех", "Поставщик успешно добавлен!")
            except Exception as e:
                QMessageBox.critical(self, "Ошибка", f"Не удалось добавить поставщика:\n{str(e)}")

