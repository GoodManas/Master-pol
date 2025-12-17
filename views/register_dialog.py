"""
Диалог регистрации
"""
from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QFormLayout,
    QLineEdit, QPushButton, QLabel, QMessageBox
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from services.auth_service import AuthService


class RegisterDialog(QDialog):
    """Диалог регистрации нового пользователя"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Регистрация")
        self.setMinimumWidth(450)
        self.setModal(True)
        self._setup_ui()
    
    def _setup_ui(self):
        """Настройка интерфейса"""
        layout = QVBoxLayout(self)
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)
        
        # Заголовок
        title = QLabel("Регистрация нового пользователя")
        title.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("color: #000000; margin-bottom: 10px;")
        layout.addWidget(title)
        
        form_layout = QFormLayout()
        form_layout.setSpacing(15)
        
        # Имя пользователя
        self.username_edit = QLineEdit()
        self.username_edit.setPlaceholderText("Введите имя пользователя")
        self.username_edit.setStyleSheet("padding: 8px; border: 1px solid #CCCCCC; border-radius: 5px;")
        form_layout.addRow("Имя пользователя:", self.username_edit)
        
        # Email
        self.email_edit = QLineEdit()
        self.email_edit.setPlaceholderText("example@mail.ru")
        self.email_edit.setStyleSheet("padding: 8px; border: 1px solid #CCCCCC; border-radius: 5px;")
        form_layout.addRow("Email:", self.email_edit)
        
        # ФИО
        self.full_name_edit = QLineEdit()
        self.full_name_edit.setPlaceholderText("Иванов Иван Иванович")
        self.full_name_edit.setStyleSheet("padding: 8px; border: 1px solid #CCCCCC; border-radius: 5px;")
        form_layout.addRow("ФИО:", self.full_name_edit)
        
        # Пароль
        self.password_edit = QLineEdit()
        self.password_edit.setPlaceholderText("Минимум 6 символов")
        self.password_edit.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_edit.setStyleSheet("padding: 8px; border: 1px solid #CCCCCC; border-radius: 5px;")
        form_layout.addRow("Пароль:", self.password_edit)
        
        # Подтверждение пароля
        self.password_confirm_edit = QLineEdit()
        self.password_confirm_edit.setPlaceholderText("Повторите пароль")
        self.password_confirm_edit.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_confirm_edit.setStyleSheet("padding: 8px; border: 1px solid #CCCCCC; border-radius: 5px;")
        form_layout.addRow("Подтверждение пароля:", self.password_confirm_edit)
        
        layout.addLayout(form_layout)
        
        # Кнопки
        buttons_layout = QHBoxLayout()
        buttons_layout.addStretch()
        
        cancel_btn = QPushButton("Отмена")
        cancel_btn.setFixedHeight(40)
        cancel_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        cancel_btn.setStyleSheet("""
            QPushButton {
                background-color: #FFFFFF;
                color: #000000;
                border: 1px solid #CCCCCC;
                border-radius: 5px;
                padding: 8px 20px;
            }
            QPushButton:hover {
                background-color: #F4E8D3;
            }
        """)
        cancel_btn.clicked.connect(self.reject)
        buttons_layout.addWidget(cancel_btn)
        
        register_btn = QPushButton("Зарегистрироваться")
        register_btn.setFixedHeight(40)
        register_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        register_btn.setStyleSheet("""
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
        register_btn.clicked.connect(self._register)
        buttons_layout.addWidget(register_btn)
        
        layout.addLayout(buttons_layout)
    
    def _register(self):
        """Регистрация нового пользователя"""
        username = self.username_edit.text().strip()
        email = self.email_edit.text().strip()
        full_name = self.full_name_edit.text().strip()
        password = self.password_edit.text()
        password_confirm = self.password_confirm_edit.text()
        
        # Валидация
        if not username:
            QMessageBox.warning(self, "Ошибка", "Введите имя пользователя")
            return
        
        if not email or "@" not in email:
            QMessageBox.warning(self, "Ошибка", "Введите корректный email")
            return
        
        if len(password) < 6:
            QMessageBox.warning(self, "Ошибка", "Пароль должен содержать минимум 6 символов")
            return
        
        if password != password_confirm:
            QMessageBox.warning(self, "Ошибка", "Пароли не совпадают")
            return
        
        try:
            user = AuthService.create_user(username, email, password, full_name)
            QMessageBox.information(self, "Успех", "Регистрация успешна!")
            self.accept()
        except ValueError as e:
            QMessageBox.warning(self, "Ошибка", str(e))
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Ошибка при регистрации:\n{str(e)}")

