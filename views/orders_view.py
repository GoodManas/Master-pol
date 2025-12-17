"""
Вид для управления заявками (производство)
"""
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QTableWidget,
    QTableWidgetItem, QHeaderView, QMessageBox, QLabel, QComboBox
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from services.order_service import OrderService
from services.partner_service import PartnerService
from services.employee_service import EmployeeService
from models import OrderStatus
from dialogs.order_dialog import OrderDialog


class OrdersView(QWidget):
    """Вид для управления заявками"""
    
    def __init__(self):
        super().__init__()
        self.order_service = OrderService()
        self.partner_service = PartnerService()
        self.employee_service = EmployeeService()
        self._setup_ui()
        self._load_orders()
    
    def _setup_ui(self):
        """Настройка интерфейса"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        # Заголовок
        header_layout = QHBoxLayout()
        title = QLabel("Управление заявками")
        title.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        title.setStyleSheet("color: #000000;")
        header_layout.addWidget(title)
        header_layout.addStretch()
        
        # Кнопка добавления
        add_btn = QPushButton("+ Создать заявку")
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
        add_btn.clicked.connect(self._add_order)
        header_layout.addWidget(add_btn)
        
        layout.addLayout(header_layout)
        
        # Таблица заявок
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels([
            "ID", "Партнер", "Менеджер", "Дата создания", 
            "Статус", "Сумма"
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
        self.table.doubleClicked.connect(self._view_order)
        layout.addWidget(self.table)
        
        # Кнопки действий
        buttons_layout = QHBoxLayout()
        buttons_layout.addStretch()
        
        view_btn = QPushButton("Просмотр")
        view_btn.setFixedHeight(35)
        view_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        view_btn.setStyleSheet("""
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
        view_btn.clicked.connect(self._view_order)
        buttons_layout.addWidget(view_btn)
        
        change_status_btn = QPushButton("Изменить статус")
        change_status_btn.setFixedHeight(35)
        change_status_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        change_status_btn.setStyleSheet("""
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
        change_status_btn.clicked.connect(self._change_status)
        buttons_layout.addWidget(change_status_btn)
        
        layout.addLayout(buttons_layout)
    
    def _load_orders(self):
        """Загрузить список заявок"""
        orders = self.order_service.get_all()
        self.table.setRowCount(len(orders))
        
        status_names = {
            OrderStatus.CREATED: "Создана",
            OrderStatus.PREPAYMENT_PENDING: "Ожидает предоплаты",
            OrderStatus.PREPAYMENT_RECEIVED: "Предоплата получена",
            OrderStatus.IN_PRODUCTION: "В производстве",
            OrderStatus.READY_FOR_DELIVERY: "Готова к доставке",
            OrderStatus.DELIVERED: "Доставлена",
            OrderStatus.COMPLETED: "Выполнена",
            OrderStatus.CANCELLED: "Отменена",
        }
        
        for row, order in enumerate(orders):
            self.table.setItem(row, 0, QTableWidgetItem(str(order.id)))
            partner_name = order.partner.company_name if order.partner else "-"
            self.table.setItem(row, 1, QTableWidgetItem(partner_name))
            manager_name = order.manager.full_name if order.manager else "-"
            self.table.setItem(row, 2, QTableWidgetItem(manager_name))
            self.table.setItem(row, 3, QTableWidgetItem(order.created_date.strftime("%d.%m.%Y %H:%M")))
            status_name = status_names.get(order.status, str(order.status.value))
            self.table.setItem(row, 4, QTableWidgetItem(status_name))
            self.table.setItem(row, 5, QTableWidgetItem(f"{order.total_cost:.2f} ₽"))
    
    def _add_order(self):
        """Создать новую заявку"""
        partners = self.partner_service.get_all()
        managers = [e for e in self.employee_service.get_all() if e.employee_type == "manager"]
        
        if not partners:
            QMessageBox.warning(self, "Предупреждение", "Нет доступных партнеров. Сначала добавьте партнера.")
            return
        
        if not managers:
            QMessageBox.warning(self, "Предупреждение", "Нет доступных менеджеров. Сначала добавьте менеджера.")
            return
        
        dialog = OrderDialog(self, partners, managers)
        if dialog.exec():
            order_data, items_data = dialog.get_order_data()
            try:
                self.order_service.create(order_data, items_data)
                self._load_orders()
                QMessageBox.information(self, "Успех", "Заявка успешно создана!")
            except Exception as e:
                QMessageBox.critical(self, "Ошибка", f"Не удалось создать заявку:\n{str(e)}")
    
    def _view_order(self):
        """Просмотреть заявку"""
        current_row = self.table.currentRow()
        if current_row < 0:
            QMessageBox.warning(self, "Предупреждение", "Выберите заявку для просмотра")
            return
        
        order_id = int(self.table.item(current_row, 0).text())
        order = self.order_service.get_by_id(order_id)
        
        if order:
            items_text = "\n".join([
                f"- {item.product.name if item.product else 'Неизвестно'} x{item.quantity} = {item.unit_cost * item.quantity:.2f} ₽"
                for item in order.items
            ])
            QMessageBox.information(
                self, 
                f"Заявка №{order.id}",
                f"Партнер: {order.partner.company_name if order.partner else '-'}\n"
                f"Менеджер: {order.manager.full_name if order.manager else '-'}\n"
                f"Статус: {order.status.value}\n"
                f"Сумма: {order.total_cost:.2f} ₽\n\n"
                f"Товары:\n{items_text}"
            )
    
    def _change_status(self):
        """Изменить статус заявки"""
        current_row = self.table.currentRow()
        if current_row < 0:
            QMessageBox.warning(self, "Предупреждение", "Выберите заявку для изменения статуса")
            return
        
        order_id = int(self.table.item(current_row, 0).text())
        order = self.order_service.get_by_id(order_id)
        
        if order:
            dialog = QComboBox()
            dialog.addItems([
                "Создана",
                "Ожидает предоплаты",
                "Предоплата получена",
                "В производстве",
                "Готова к доставке",
                "Доставлена",
                "Выполнена",
                "Отменена"
            ])
            
            status_map = {
                "Создана": OrderStatus.CREATED,
                "Ожидает предоплаты": OrderStatus.PREPAYMENT_PENDING,
                "Предоплата получена": OrderStatus.PREPAYMENT_RECEIVED,
                "В производстве": OrderStatus.IN_PRODUCTION,
                "Готова к доставке": OrderStatus.READY_FOR_DELIVERY,
                "Доставлена": OrderStatus.DELIVERED,
                "Выполнена": OrderStatus.COMPLETED,
                "Отменена": OrderStatus.CANCELLED,
            }
            
            status_dialog = QDialog(self)
            status_dialog.setWindowTitle("Изменить статус заявки")
            layout = QVBoxLayout(status_dialog)
            layout.addWidget(QLabel("Выберите новый статус:"))
            layout.addWidget(dialog)
            
            buttons = QHBoxLayout()
            cancel_btn = QPushButton("Отмена")
            cancel_btn.clicked.connect(status_dialog.reject)
            save_btn = QPushButton("Сохранить")
            save_btn.setStyleSheet("background-color: #67BA80; color: white; padding: 6px 20px;")
            save_btn.clicked.connect(status_dialog.accept)
            buttons.addWidget(cancel_btn)
            buttons.addWidget(save_btn)
            layout.addLayout(buttons)
            
            if status_dialog.exec():
                new_status = status_map[dialog.currentText()]
                try:
                    self.order_service.update_status(order_id, new_status)
                    self._load_orders()
                    QMessageBox.information(self, "Успех", "Статус заявки успешно изменен!")
                except Exception as e:
                    QMessageBox.critical(self, "Ошибка", f"Не удалось изменить статус:\n{str(e)}")

