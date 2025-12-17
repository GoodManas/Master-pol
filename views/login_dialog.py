"""
Диалог входа в систему
"""
from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QFormLayout,
    QLineEdit, QPushButton, QLabel, QMessageBox
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from services.auth_service import AuthService


class LoginDialog(QDialog):
    """Диалог входа в систему"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.user = None
        self.setWindowTitle("Вход в систему")
        self.setMinimumWidth(400)
        self.setModal(True)
        self._setup_ui()
    
    def _setup_ui(self):
        """Настройка интерфейса"""
        layout = QVBoxLayout(self)
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)
        
        # Заголовок
        title = QLabel("Вход в систему")
        title.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("color: #000000; margin-bottom: 10px;")
        layout.addWidget(title)
        
        form_layout = QFormLayout()
        form_layout.setSpacing(15)
        
        # Имя пользователя
        self.username_edit = QLineEdit()
        self.username_edit.setPlaceholderText("Введите имя пользователя")
        self.username_edit.setStyleSheet("""
            padding: 8px;
            border: 1px solid #CCCCCC;
            border-radius: 5px;
            font-size: 11pt;
        """)
        form_layout.addRow("Имя пользователя:", self.username_edit)
        
        # Пароль
        self.password_edit = QLineEdit()
        self.password_edit.setPlaceholderText("Введите пароль")
        self.password_edit.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_edit.setStyleSheet("""
            padding: 8px;
            border: 1px solid #CCCCCC;
            border-radius: 5px;
            font-size: 11pt;
        """)
        form_layout.addRow("Пароль:", self.password_edit)
        
        layout.addLayout(form_layout)
        
        # Кнопки
        buttons_layout = QHBoxLayout()
        buttons_layout.addStretch()
        
        register_btn = QPushButton("Регистрация")
        register_btn.setFixedHeight(40)
        register_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        register_btn.setStyleSheet("""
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
        register_btn.clicked.connect(self._show_register)
        buttons_layout.addWidget(register_btn)
        
        login_btn = QPushButton("Войти")
        login_btn.setFixedHeight(40)
        login_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        login_btn.setStyleSheet("""
            QPushButton {
                background-color: #67BA80;
                color: #FFFFFF;
                border: none;
                border-radius: 5px;
                padding: 8px 30px;
                font-weight: bold;
                font-size: 11pt;
            }
            QPushButton:hover {
                background-color: #5AA870;
            }
        """)
        login_btn.clicked.connect(self._login)
        buttons_layout.addWidget(login_btn)
        
        layout.addLayout(buttons_layout)
        
        # Устанавливаем фокус на поле имени пользователя
        self.username_edit.setFocus()
    
    def _login(self):
        """Вход в систему"""
        username = self.username_edit.text().strip()
        password = self.password_edit.text()
        
        if not username or not password:
            QMessageBox.warning(self, "Ошибка", "Заполните все поля")
            return
        
        user = AuthService.authenticate_user(username, password)
        if user:
            self.user = user
            self.accept()
        else:
            QMessageBox.warning(self, "Ошибка", "Неверное имя пользователя или пароль")
    
    def _show_register(self):
        """Показать диалог регистрации"""
        from views.register_dialog import RegisterDialog
        register_dialog = RegisterDialog(self)
        if register_dialog.exec():
            QMessageBox.information(self, "Успех", "Регистрация успешна! Теперь вы можете войти.")
    
    def get_user(self):
        """Получить авторизованного пользователя"""
        return self.user

