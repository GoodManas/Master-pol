"""
Диалог для добавления/редактирования партнера
"""
from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QFormLayout,
    QLineEdit, QTextEdit, QSpinBox, QPushButton, QListWidget, QComboBox, QLabel
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from models import Partner


class PartnerDialog(QDialog):
    """Диалог для работы с партнером"""
    
    def __init__(self, parent=None, partner: Partner = None):
        super().__init__(parent)
        self.partner = partner
        self.setWindowTitle("Добавить партнера" if partner is None else "Редактировать партнера")
        self.setMinimumWidth(500)
        self._setup_ui()
        if partner:
            self._load_partner_data()
    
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
        
        # Юридический адрес
        self.address_edit = QTextEdit()
        self.address_edit.setMaximumHeight(60)
        self.address_edit.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("Юридический адрес:", self.address_edit)
        
        # ФИО директора
        self.director_edit = QLineEdit()
        self.director_edit.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("ФИО директора:", self.director_edit)
        
        # Телефон
        self.phone_edit = QLineEdit()
        self.phone_edit.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("Телефон:", self.phone_edit)
        
        # Email
        self.email_edit = QLineEdit()
        self.email_edit.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("Email:", self.email_edit)
        
        # Рейтинг
        self.rating_spin = QSpinBox()
        self.rating_spin.setMinimum(0)
        self.rating_spin.setMaximum(10)
        self.rating_spin.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        form_layout.addRow("Рейтинг:", self.rating_spin)
        
        layout.addLayout(form_layout)
        
        # Места продаж
        places_label = QLabel("Места продаж:")
        places_label.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        layout.addWidget(places_label)
        
        places_layout = QHBoxLayout()
        
        self.places_list = QListWidget()
        self.places_list.setMaximumHeight(100)
        self.places_list.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        places_layout.addWidget(self.places_list)
        
        places_buttons = QVBoxLayout()
        
        self.place_type_combo = QComboBox()
        self.place_type_combo.addItems(["розничный магазин", "оптовый магазин", "интернет-магазин", "компания"])
        self.place_type_combo.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        places_buttons.addWidget(self.place_type_combo)
        
        self.place_name_edit = QLineEdit()
        self.place_name_edit.setPlaceholderText("Название места продаж")
        self.place_name_edit.setStyleSheet("padding: 6px; border: 1px solid #CCCCCC; border-radius: 3px;")
        places_buttons.addWidget(self.place_name_edit)
        
        add_place_btn = QPushButton("Добавить")
        add_place_btn.setFixedHeight(30)
        add_place_btn.setStyleSheet("background-color: #67BA80; color: white; padding: 4px 10px;")
        add_place_btn.clicked.connect(self._add_sales_place)
        places_buttons.addWidget(add_place_btn)
        
        remove_place_btn = QPushButton("Удалить")
        remove_place_btn.setFixedHeight(30)
        remove_place_btn.setStyleSheet("background-color: #D32F2F; color: white; padding: 4px 10px;")
        remove_place_btn.clicked.connect(self._remove_sales_place)
        places_buttons.addWidget(remove_place_btn)
        
        places_layout.addLayout(places_buttons)
        layout.addLayout(places_layout)
        
        self.sales_places_data = []
        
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
    
    def _load_partner_data(self):
        """Загрузить данные партнера в форму"""
        if self.partner:
            self.type_edit.setText(self.partner.type)
            self.company_name_edit.setText(self.partner.company_name)
            self.inn_edit.setText(self.partner.inn)
            self.address_edit.setPlainText(self.partner.legal_address)
            self.director_edit.setText(self.partner.director_full_name)
            self.phone_edit.setText(self.partner.phone)
            self.email_edit.setText(self.partner.email)
            self.rating_spin.setValue(self.partner.rating)
            
            # Загружаем места продаж
            self.sales_places_data = []
            for place in self.partner.sales_places:
                place_text = f"{place.place_type}: {place.place_name}"
                self.places_list.addItem(place_text)
                self.sales_places_data.append({
                    "place_type": place.place_type,
                    "place_name": place.place_name,
                    "address": place.address
                })
    
    def _add_sales_place(self):
        """Добавить место продаж"""
        place_name = self.place_name_edit.text().strip()
        if not place_name:
            return
        
        place_type = self.place_type_combo.currentText()
        place_text = f"{place_type}: {place_name}"
        self.places_list.addItem(place_text)
        self.sales_places_data.append({
            "place_type": place_type,
            "place_name": place_name,
            "address": None
        })
        self.place_name_edit.clear()
    
    def _remove_sales_place(self):
        """Удалить место продаж"""
        current_item = self.places_list.currentItem()
        if current_item:
            row = self.places_list.row(current_item)
            self.places_list.takeItem(row)
            if row < len(self.sales_places_data):
                self.sales_places_data.pop(row)
    
    def _validate_and_accept(self):
        """Валидация и сохранение"""
        if not self.company_name_edit.text().strip():
            return
        if not self.inn_edit.text().strip():
            return
        self.accept()
    
    def get_partner_data(self):
        """Получить данные партнера из формы"""
        return {
            "type": self.type_edit.text().strip(),
            "company_name": self.company_name_edit.text().strip(),
            "inn": self.inn_edit.text().strip(),
            "legal_address": self.address_edit.toPlainText().strip(),
            "director_full_name": self.director_edit.text().strip(),
            "phone": self.phone_edit.text().strip(),
            "email": self.email_edit.text().strip(),
            "rating": self.rating_spin.value(),
        }
    
    def get_sales_places_data(self):
        """Получить данные мест продаж"""
        return self.sales_places_data

