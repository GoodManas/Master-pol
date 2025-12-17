"""
Главное окно приложения
"""
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QLabel, QPushButton, QStackedWidget, QFrame
)
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QPixmap, QFont
import os
from views.products_view import ProductsView
from views.partners_view import PartnersView
from views.employees_view import EmployeesView
from views.warehouse_view import WarehouseView
from views.orders_view import OrdersView


class MainWindow(QMainWindow):
    """Главное окно приложения"""
    
    def __init__(self):
        super().__init__()
        self.current_user = None
        self.setWindowTitle("Мастер пол")
        self.setMinimumSize(1200, 800)
        self._setup_ui()
        self._apply_styles()
    
    def set_current_user(self, user):
        """Установить текущего пользователя"""
        self.current_user = user
        if user:
            self.setWindowTitle(f"Мастер пол - {user.full_name or user.username}")
    
    def _setup_ui(self):
        """Настройка интерфейса"""
        # Центральный виджет
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Главный layout
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Заголовок с логотипом
        header = self._create_header()
        main_layout.addWidget(header)
        
        # Контентная область
        content_layout = QHBoxLayout()
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(0)
        
        # Боковая панель навигации
        sidebar = self._create_sidebar()
        content_layout.addWidget(sidebar)
        
        # Область контента
        self.content_stack = QStackedWidget()
        self.content_stack.setStyleSheet("background-color: #FFFFFF;")
        
        # Создаем виды для каждой подсистемы
        # Индекс 0: Продукция
        self.products_view = ProductsView()
        self.content_stack.addWidget(self.products_view)
        
        # Индекс 1: Склад и материалы
        self.warehouse_view = WarehouseView()
        self.content_stack.addWidget(self.warehouse_view)
        
        # Индекс 2: Производство (Заявки)
        self.orders_view = OrdersView()
        self.content_stack.addWidget(self.orders_view)
        
        # Индекс 3: Сотрудники
        self.employees_view = EmployeesView()
        self.content_stack.addWidget(self.employees_view)
        
        # Индекс 4: Партнеры
        self.partners_view = PartnersView()
        self.content_stack.addWidget(self.partners_view)
        
        content_layout.addWidget(self.content_stack, stretch=1)
        
        main_layout.addLayout(content_layout)
    
    def _create_header(self):
        """Создание заголовка с логотипом"""
        header_frame = QFrame()
        header_frame.setFixedHeight(80)
        header_frame.setStyleSheet("""
            QFrame {
                background-color: #FFFFFF;
                border-bottom: 2px solid #F4E8D3;
            }
        """)
        
        header_layout = QHBoxLayout(header_frame)
        header_layout.setContentsMargins(20, 10, 20, 10)
        
        # Логотип
        logo_label = QLabel()
        logo_path = "resources/Мастер пол.png"
        if os.path.exists(logo_path):
            pixmap = QPixmap(logo_path)
            logo_label.setPixmap(pixmap.scaled(60, 60, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
        else:
            logo_label.setText("Мастер пол")
            logo_label.setStyleSheet("font-size: 24px; font-weight: bold; color: #67BA80;")
        
        logo_label.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        header_layout.addWidget(logo_label)
        
        # Заголовок
        title_label = QLabel("Система управления производством")
        title_label.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        title_label.setStyleSheet("color: #000000;")
        title_label.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        header_layout.addWidget(title_label)
        
        header_layout.addStretch()
        
        return header_frame
    
    def _create_sidebar(self):
        """Создание боковой панели навигации"""
        sidebar = QFrame()
        sidebar.setFixedWidth(250)
        sidebar.setStyleSheet("""
            QFrame {
                background-color: #F4E8D3;
                border-right: 1px solid #CCCCCC;
            }
        """)
        
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(10, 20, 10, 20)
        sidebar_layout.setSpacing(10)
        
        # Заголовок навигации
        nav_title = QLabel("Навигация")
        nav_title.setFont(QFont("Segoe UI", 14, QFont.Weight.Bold))
        nav_title.setStyleSheet("color: #000000; margin-bottom: 10px;")
        sidebar_layout.addWidget(nav_title)
        
        # Кнопки навигации
        nav_buttons = [
            ("Продукция", self._show_products),
            ("Склад и материалы", self._show_warehouse),
            ("Производство", self._show_production),
            ("Сотрудники", self._show_employees),
            ("Партнеры", self._show_partners),
        ]
        
        for text, handler in nav_buttons:
            btn = QPushButton(text)
            btn.setFont(QFont("Segoe UI", 11))
            btn.setFixedHeight(45)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.clicked.connect(handler)
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #FFFFFF;
                    color: #000000;
                    border: 1px solid #CCCCCC;
                    border-radius: 5px;
                    text-align: left;
                    padding-left: 15px;
                }
                QPushButton:hover {
                    background-color: #67BA80;
                    color: #FFFFFF;
                    border: 1px solid #67BA80;
                }
            """)
            sidebar_layout.addWidget(btn)
        
        sidebar_layout.addStretch()
        
        return sidebar
    
    def _apply_styles(self):
        """Применение стилей к главному окну"""
        self.setStyleSheet("""
            QMainWindow {
                background-color: #FFFFFF;
            }
        """)
    
    
    def _show_products(self):
        """Показать раздел продукции"""
        self.content_stack.setCurrentIndex(0)
    
    def _show_warehouse(self):
        """Показать раздел склада и материалов"""
        self.content_stack.setCurrentIndex(1)
    
    def _show_production(self):
        """Показать раздел производства"""
        self.content_stack.setCurrentIndex(2)
    
    def _show_employees(self):
        """Показать раздел сотрудников"""
        self.content_stack.setCurrentIndex(3)
    
    def _show_partners(self):
        """Показать раздел партнеров"""
        self.content_stack.setCurrentIndex(4)

