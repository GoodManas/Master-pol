"""
Сервис для работы с заявками
"""
from database.database import SessionLocal
from models import Order, OrderItem, OrderStatus
from typing import List, Optional


class OrderService:
    """Сервис для работы с заявками"""
    
    @staticmethod
    def get_all() -> List[Order]:
        """Получить весь список заявок"""
        db = SessionLocal()
        try:
            return db.query(Order).all()
        finally:
            db.close()
    
    @staticmethod
    def get_by_id(order_id: int) -> Optional[Order]:
        """Получить заявку по ID"""
        db = SessionLocal()
        try:
            return db.query(Order).filter(Order.id == order_id).first()
        finally:
            db.close()
    
    @staticmethod
    def create(order_data: dict, items_data: List[dict]) -> Order:
        """Создать новую заявку с элементами"""
        db = SessionLocal()
        try:
            order = Order(**order_data)
            db.add(order)
            db.flush()  # Получаем ID заявки
            
            # Добавляем элементы заявки
            total_cost = 0
            for item_data in items_data:
                item = OrderItem(order_id=order.id, **item_data)
                total_cost += item.unit_cost * item.quantity
                db.add(item)
            
            order.total_cost = total_cost
            db.commit()
            db.refresh(order)
            return order
        finally:
            db.close()
    
    @staticmethod
    def update_status(order_id: int, new_status: OrderStatus) -> Optional[Order]:
        """Обновить статус заявки"""
        db = SessionLocal()
        try:
            order = db.query(Order).filter(Order.id == order_id).first()
            if order:
                order.status = new_status
                db.commit()
                db.refresh(order)
                return order
            return None
        finally:
            db.close()

