"""
Главный файл приложения "Мастер пол"
"""
import sys
from PyQt6.QtWidgets import QApplication, QMessageBox
from PyQt6.QtGui import QIcon
from PyQt6.QtCore import QTimer
from views.main_window import MainWindow
from views.login_dialog import LoginDialog
from database.database import init_database
from services.order_automation_service import OrderAutomationService


def main():
    """Точка входа в приложение"""
    app = QApplication(sys.argv)
    app.setApplicationName("Мастер пол")
    
    # Установка иконки приложения, если доступна
    try:
        app.setWindowIcon(QIcon("resources/Мастер пол.ico"))
    except:
        pass
    
    # Инициализация базы данных
    init_database()
    
    # Показываем диалог входа
    login_dialog = LoginDialog()
    if not login_dialog.exec():
        # Пользователь закрыл диалог входа
        sys.exit(0)
    
    user = login_dialog.get_user()
    if not user:
        sys.exit(0)
    
    # Создание и отображение главного окна
    window = MainWindow()
    window.set_current_user(user)
    window.show()
    
    # Настройка автоматической проверки заявок каждые 5 минут
    timer = QTimer()
    timer.timeout.connect(lambda: OrderAutomationService.check_prepayment_timeout())
    timer.timeout.connect(lambda: OrderAutomationService.start_production_for_orders())
    timer.timeout.connect(lambda: OrderAutomationService.check_ready_for_delivery())
    timer.start(300000)  # 5 минут
    
    # Первоначальная проверка
    OrderAutomationService.check_prepayment_timeout()
    OrderAutomationService.start_production_for_orders()
    OrderAutomationService.check_ready_for_delivery()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()

