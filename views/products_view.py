"""
Вид для управления продукцией
"""
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QTableWidget,
    QTableWidgetItem, QHeaderView, QMessageBox, QLabel
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from services.product_service import ProductService
from dialogs.product_dialog import ProductDialog


class ProductsView(QWidget):
    """Вид для управления продукцией"""
    
    def __init__(self):
        super().__init__()
        self.product_service = ProductService()
        self._setup_ui()
        self._load_products()
    
    def _setup_ui(self):
        """Настройка интерфейса"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        # Заголовок
        header_layout = QHBoxLayout()
        title = QLabel("Управление продукцией")
        title.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        title.setStyleSheet("color: #000000;")
        header_layout.addWidget(title)
        header_layout.addStretch()
        
        # Кнопка добавления
        add_btn = QPushButton("+ Добавить продукцию")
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
        add_btn.clicked.connect(self._add_product)
        header_layout.addWidget(add_btn)
        
        layout.addLayout(header_layout)
        
        # Таблица продукции
        self.table = QTableWidget()
        self.table.setColumnCount(8)
        self.table.setHorizontalHeaderLabels([
            "ID", "Артикул", "Тип", "Наименование", 
            "Цена для партнера", "Время изготовления (ч)", "Цех", "На складе"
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
        self.table.doubleClicked.connect(self._edit_product)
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
        edit_btn.clicked.connect(self._edit_product)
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
        delete_btn.clicked.connect(self._delete_product)
        buttons_layout.addWidget(delete_btn)
        
        layout.addLayout(buttons_layout)
    
    def _load_products(self):
        """Загрузить список продукции"""
        products = self.product_service.get_all()
        self.table.setRowCount(len(products))
        
        for row, product in enumerate(products):
            self.table.setItem(row, 0, QTableWidgetItem(str(product.id)))
            self.table.setItem(row, 1, QTableWidgetItem(product.article))
            self.table.setItem(row, 2, QTableWidgetItem(product.type))
            self.table.setItem(row, 3, QTableWidgetItem(product.name))
            self.table.setItem(row, 4, QTableWidgetItem(f"{product.minimum_partner_price:.2f} ₽"))
            self.table.setItem(row, 5, QTableWidgetItem(str(product.production_time_hours)))
            self.table.setItem(row, 6, QTableWidgetItem(str(product.workshop_number)))
            self.table.setItem(row, 7, QTableWidgetItem(f"{product.quantity_in_stock:.2f}"))
    
    def _add_product(self):
        """Добавить новую продукцию"""
        dialog = ProductDialog(self)
        if dialog.exec():
            product_data = dialog.get_product_data()
            try:
                self.product_service.create(product_data)
                self._load_products()
                QMessageBox.information(self, "Успех", "Продукция успешно добавлена!")
            except Exception as e:
                QMessageBox.critical(self, "Ошибка", f"Не удалось добавить продукцию:\n{str(e)}")
    
    def _edit_product(self):
        """Редактировать продукцию"""
        current_row = self.table.currentRow()
        if current_row < 0:
            QMessageBox.warning(self, "Предупреждение", "Выберите продукцию для редактирования")
            return
        
        product_id = int(self.table.item(current_row, 0).text())
        product = self.product_service.get_by_id(product_id)
        
        if product:
            dialog = ProductDialog(self, product)
            if dialog.exec():
                product_data = dialog.get_product_data()
                try:
                    self.product_service.update(product_id, product_data)
                    self._load_products()
                    QMessageBox.information(self, "Успех", "Продукция успешно обновлена!")
                except Exception as e:
                    QMessageBox.critical(self, "Ошибка", f"Не удалось обновить продукцию:\n{str(e)}")
    
    def _delete_product(self):
        """Удалить продукцию"""
        current_row = self.table.currentRow()
        if current_row < 0:
            QMessageBox.warning(self, "Предупреждение", "Выберите продукцию для удаления")
            return
        
        reply = QMessageBox.question(
            self, "Подтверждение", 
            "Вы уверены, что хотите удалить эту продукцию?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            product_id = int(self.table.item(current_row, 0).text())
            try:
                if self.product_service.delete(product_id):
                    self._load_products()
                    QMessageBox.information(self, "Успех", "Продукция успешно удалена!")
                else:
                    QMessageBox.warning(self, "Ошибка", "Не удалось удалить продукцию")
            except Exception as e:
                QMessageBox.critical(self, "Ошибка", f"Ошибка при удалении:\n{str(e)}")

