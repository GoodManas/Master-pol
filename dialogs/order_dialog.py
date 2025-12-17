"""
Диалог для создания заявки
"""
from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QFormLayout,
    QComboBox, QPushButton, QTableWidget, QTableWidgetItem,
    QHeaderView, QDoubleSpinBox, QSpinBox, QDateEdit, QLabel, QMessageBox
)
from PyQt6.QtCore import Qt, QDate
from PyQt6.QtGui import QFont
from datetime import datetime
from models import Partner, Employee, Product
from services.product_service import ProductService


class OrderDialog(QDialog):
    """Диалог для создания заявки"""
    
    def __init__(self, parent=None, partners=None, managers=None):
        super().__init__(parent)
        self.partners = partners or []
        self.managers = managers or []
        self.product_service = ProductService()
        self.items = []
        self.setWindowTitle("Создать заявку")
        self.setMinimumWidth(700)
        self.setMinimumHeight(600)
        self._setup_ui()
    
    def _setup_ui(self):
        """Настройка интерфейса"""
        layout = QVBoxLayout(self)
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)
        
        form_layout = QFormLayout()
        form_layout.setSpacing(12)
        
        # Партнер
        self.partner_combo = QComboBox()
        self.partner_combo.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        for partner in self.partners:
            self.partner_combo.addItem(partner.company_name, partner.id)
        form_layout.addRow("Партнер:", self.partner_combo)
        
        # Менеджер
        self.manager_combo = QComboBox()
        self.manager_combo.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        for manager in self.managers:
            self.manager_combo.addItem(manager.full_name, manager.id)
        form_layout.addRow("Менеджер:", self.manager_combo)
        
        layout.addLayout(form_layout)
        
        # Заголовок для товаров
        items_label = QLabel("Товары в заявке:")
        items_label.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        layout.addWidget(items_label)
        
        # Таблица товаров
        self.items_table = QTableWidget()
        self.items_table.setColumnCount(5)
        self.items_table.setHorizontalHeaderLabels([
            "Продукция", "Количество", "Цена за единицу", "Дата производства", "Удалить"
        ])
        self.items_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.items_table.setStyleSheet("""
            QTableWidget {
                background-color: #FFFFFF;
                border: 1px solid #CCCCCC;
                gridline-color: #CCCCCC;
                font-family: Segoe UI;
                font-size: 10pt;
            }
            QTableWidget::item {
                padding: 5px;
            }
            QHeaderView::section {
                background-color: #F4E8D3;
                color: #000000;
                padding: 8px;
                border: 1px solid #CCCCCC;
                font-weight: bold;
            }
        """)
        layout.addWidget(self.items_table)
        
        # Кнопка добавления товара
        add_item_btn = QPushButton("+ Добавить товар")
        add_item_btn.setFixedHeight(35)
        add_item_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        add_item_btn.setStyleSheet("""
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
        add_item_btn.clicked.connect(self._add_item)
        layout.addWidget(add_item_btn)
        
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
        
        save_btn = QPushButton("Создать заявку")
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
    
    def _add_item(self):
        """Добавить товар в заявку"""
        products = self.product_service.get_all()
        if not products:
            QMessageBox.warning(self, "Предупреждение", "Нет доступной продукции. Сначала добавьте продукцию.")
            return
        
        from PyQt6.QtWidgets import QDialog, QVBoxLayout, QFormLayout, QLineEdit
        item_dialog = QDialog(self)
        item_dialog.setWindowTitle("Добавить товар")
        item_layout = QVBoxLayout(item_dialog)
        
        form = QFormLayout()
        
        product_combo = QComboBox()
        for product in products:
            product_combo.addItem(f"{product.name} ({product.article})", product.id)
        form.addRow("Продукция:", product_combo)
        
        quantity_spin = QSpinBox()
        quantity_spin.setMinimum(1)
        quantity_spin.setMaximum(9999)
        form.addRow("Количество:", quantity_spin)
        
        price_spin = QDoubleSpinBox()
        price_spin.setMaximum(999999.99)
        price_spin.setDecimals(2)
        price_spin.setPrefix("₽ ")
        form.addRow("Цена за единицу:", price_spin)
        
        date_edit = QDateEdit()
        date_edit.setCalendarPopup(True)
        date_edit.setDate(QDate.currentDate().addDays(7))
        form.addRow("Дата производства:", date_edit)
        
        item_layout.addLayout(form)
        
        buttons = QHBoxLayout()
        cancel_btn = QPushButton("Отмена")
        cancel_btn.clicked.connect(item_dialog.reject)
        save_btn = QPushButton("Добавить")
        save_btn.setStyleSheet("background-color: #67BA80; color: white; padding: 6px 20px;")
        save_btn.clicked.connect(item_dialog.accept)
        buttons.addWidget(cancel_btn)
        buttons.addWidget(save_btn)
        item_layout.addLayout(buttons)
        
        if item_dialog.exec():
            row = self.items_table.rowCount()
            self.items_table.insertRow(row)
            
            product_id = product_combo.currentData()
            product = self.product_service.get_by_id(product_id)
            product_name = product.name if product else "-"
            
            self.items_table.setItem(row, 0, QTableWidgetItem(product_name))
            self.items_table.setItem(row, 1, QTableWidgetItem(str(quantity_spin.value())))
            self.items_table.setItem(row, 2, QTableWidgetItem(f"{price_spin.value():.2f} ₽"))
            self.items_table.setItem(row, 3, QTableWidgetItem(date_edit.date().toString("dd.MM.yyyy")))
            
            delete_btn = QPushButton("Удалить")
            delete_btn.setStyleSheet("background-color: #D32F2F; color: white; padding: 4px 10px;")
            delete_btn.clicked.connect(lambda: self._remove_item(row))
            self.items_table.setCellWidget(row, 4, delete_btn)
            
            self.items.append({
                "product_id": product_id,
                "quantity": quantity_spin.value(),
                "unit_cost": price_spin.value(),
                "production_date": date_edit.date().toPyDate(),
            })
    
    def _remove_item(self, row):
        """Удалить товар из заявки"""
        self.items_table.removeRow(row)
        if row < len(self.items):
            self.items.pop(row)
    
    def _validate_and_accept(self):
        """Валидация и сохранение"""
        if self.partner_combo.currentIndex() < 0:
            return
        if self.manager_combo.currentIndex() < 0:
            return
        if len(self.items) == 0:
            QMessageBox.warning(self, "Предупреждение", "Добавьте хотя бы один товар в заявку")
            return
        self.accept()
    
    def get_order_data(self):
        """Получить данные заявки из формы"""
        order_data = {
            "partner_id": self.partner_combo.currentData(),
            "manager_id": self.manager_combo.currentData(),
            "status": "created",
        }
        return order_data, self.items

