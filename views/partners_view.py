"""
Вид для управления партнерами
"""
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QTableWidget,
    QTableWidgetItem, QHeaderView, QMessageBox, QLabel
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from services.partner_service import PartnerService
from dialogs.partner_dialog import PartnerDialog


class PartnersView(QWidget):
    """Вид для управления партнерами"""
    
    def __init__(self):
        super().__init__()
        self.partner_service = PartnerService()
        self._setup_ui()
        self._load_partners()
    
    def _setup_ui(self):
        """Настройка интерфейса"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        # Заголовок
        header_layout = QHBoxLayout()
        title = QLabel("Управление партнерами")
        title.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        title.setStyleSheet("color: #000000;")
        header_layout.addWidget(title)
        header_layout.addStretch()
        
        # Кнопка добавления
        add_btn = QPushButton("+ Добавить партнера")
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
        add_btn.clicked.connect(self._add_partner)
        header_layout.addWidget(add_btn)
        
        layout.addLayout(header_layout)
        
        # Таблица партнеров
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels([
            "ID", "Тип", "Название компании", "ИНН", 
            "Директор", "Телефон", "Рейтинг"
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
        self.table.doubleClicked.connect(self._edit_partner)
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
        edit_btn.clicked.connect(self._edit_partner)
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
        delete_btn.clicked.connect(self._delete_partner)
        buttons_layout.addWidget(delete_btn)
        
        layout.addLayout(buttons_layout)
    
    def _load_partners(self):
        """Загрузить список партнеров"""
        partners = self.partner_service.get_all()
        self.table.setRowCount(len(partners))
        
        for row, partner in enumerate(partners):
            self.table.setItem(row, 0, QTableWidgetItem(str(partner.id)))
            self.table.setItem(row, 1, QTableWidgetItem(partner.type))
            self.table.setItem(row, 2, QTableWidgetItem(partner.company_name))
            self.table.setItem(row, 3, QTableWidgetItem(partner.inn))
            self.table.setItem(row, 4, QTableWidgetItem(partner.director_full_name))
            self.table.setItem(row, 5, QTableWidgetItem(partner.phone))
            self.table.setItem(row, 6, QTableWidgetItem(str(partner.rating)))
    
    def _add_partner(self):
        """Добавить нового партнера"""
        dialog = PartnerDialog(self)
        if dialog.exec():
            partner_data = dialog.get_partner_data()
            sales_places_data = dialog.get_sales_places_data()
            try:
                self.partner_service.create(partner_data, sales_places_data)
                self._load_partners()
                QMessageBox.information(self, "Успех", "Партнер успешно добавлен!")
            except Exception as e:
                QMessageBox.critical(self, "Ошибка", f"Не удалось добавить партнера:\n{str(e)}")
    
    def _edit_partner(self):
        """Редактировать партнера"""
        current_row = self.table.currentRow()
        if current_row < 0:
            QMessageBox.warning(self, "Предупреждение", "Выберите партнера для редактирования")
            return
        
        partner_id = int(self.table.item(current_row, 0).text())
        partner = self.partner_service.get_by_id(partner_id)
        
        if partner:
            dialog = PartnerDialog(self, partner)
            if dialog.exec():
                partner_data = dialog.get_partner_data()
                sales_places_data = dialog.get_sales_places_data()
                try:
                    self.partner_service.update(partner_id, partner_data)
                    self.partner_service.update_sales_places(partner_id, sales_places_data)
                    self._load_partners()
                    QMessageBox.information(self, "Успех", "Партнер успешно обновлен!")
                except Exception as e:
                    QMessageBox.critical(self, "Ошибка", f"Не удалось обновить партнера:\n{str(e)}")
    
    def _delete_partner(self):
        """Удалить партнера"""
        current_row = self.table.currentRow()
        if current_row < 0:
            QMessageBox.warning(self, "Предупреждение", "Выберите партнера для удаления")
            return
        
        reply = QMessageBox.question(
            self, "Подтверждение", 
            "Вы уверены, что хотите удалить этого партнера?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            partner_id = int(self.table.item(current_row, 0).text())
            try:
                if self.partner_service.delete(partner_id):
                    self._load_partners()
                    QMessageBox.information(self, "Успех", "Партнер успешно удален!")
                else:
                    QMessageBox.warning(self, "Ошибка", "Не удалось удалить партнера")
            except Exception as e:
                QMessageBox.critical(self, "Ошибка", f"Ошибка при удалении:\n{str(e)}")

