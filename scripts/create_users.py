"""
Скрипт для создания пользователей
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from database.database import init_database
from services.auth_service import AuthService

def create_users():
    """Создать тестовых пользователей"""
    init_database()
    
    print("Создание пользователей...")
    
    # Администратор
    try:
        admin = AuthService.create_user(
            username="admin",
            email="admin@masterpol.ru",
            password="admin123",
            full_name="Администратор системы",
            is_admin=True
        )
        print(f"[OK] Создан администратор: {admin.username}")
    except Exception as e:
        print(f"[INFO] Администратор: {str(e)}")
    
    # Менеджер
    try:
        manager = AuthService.create_user(
            username="manager",
            email="manager@masterpol.ru",
            password="manager123",
            full_name="Менеджер по продажам"
        )
        print(f"[OK] Создан менеджер: {manager.username}")
    except Exception as e:
        print(f"[INFO] Менеджер: {str(e)}")
    
    print("\nГотово! Пользователи созданы.")
    print("\nУчетные данные:")
    print("Администратор: admin / admin123")
    print("Менеджер: manager / manager123")

if __name__ == "__main__":
    create_users()

