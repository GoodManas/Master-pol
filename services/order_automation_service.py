"""
Сервис для автоматизации работы с заявками
"""
from database.database import SessionLocal
from models import Order, OrderStatus
from datetime import datetime, timedelta
from typing import List
from services.partner_service import PartnerService


class OrderAutomationService:
    """Сервис для автоматической обработки заявок"""
    
    @staticmethod
    def check_prepayment_timeout():
        """Проверить и отменить заявки без предоплаты более 3 дней"""
        db = SessionLocal()
        try:
            three_days_ago = datetime.utcnow() - timedelta(days=3)
            
            # Находим заявки в статусе "Ожидает предоплаты" старше 3 дней
            orders = db.query(Order).filter(
                Order.status == OrderStatus.PREPAYMENT_PENDING,
                Order.created_date < three_days_ago,
                Order.notification_sent == False
            ).all()
            
            cancelled_orders = []
            for order in orders:
                order.status = OrderStatus.CANCELLED
                order.cancellation_reason = "Автоматическая отмена: предоплата не поступила в течение 3 дней"
                order.notification_sent = True
                cancelled_orders.append(order)
            
            if cancelled_orders:
                db.commit()
                # Здесь можно добавить отправку уведомлений партнерам
                for order in cancelled_orders:
                    partner = PartnerService.get_by_id(order.partner_id)
                    if partner:
                        # В реальном приложении здесь была бы отправка email/SMS
                        print(f"Уведомление партнеру {partner.company_name}: заявка №{order.id} отменена")
            
            return cancelled_orders
        finally:
            db.close()
    
    @staticmethod
    def start_production_for_orders():
        """Запустить в производство продукцию после получения предоплаты"""
        db = SessionLocal()
        try:
            # Находим заявки с предоплатой, но еще не в производстве
            orders = db.query(Order).filter(
                Order.status == OrderStatus.PREPAYMENT_RECEIVED
            ).all()
            
            started_orders = []
            for order in orders:
                # Проверяем, нужно ли запускать в производство
                needs_production = False
                for item in order.items:
                    # Если товара нет на складе в нужном количестве
                    if item.product.quantity_in_stock < item.quantity:
                        needs_production = True
                        item.is_in_production = True
                
                if needs_production:
                    order.status = OrderStatus.IN_PRODUCTION
                    started_orders.append(order)
            
            if started_orders:
                db.commit()
            
            return started_orders
        finally:
            db.close()
    
    @staticmethod
    def check_ready_for_delivery():
        """Проверить готовность продукции к доставке"""
        db = SessionLocal()
        try:
            orders = db.query(Order).filter(
                Order.status == OrderStatus.IN_PRODUCTION
            ).all()
            
            ready_orders = []
            for order in orders:
                all_ready = all(item.is_ready for item in order.items)
                if all_ready:
                    order.status = OrderStatus.READY_FOR_DELIVERY
                    ready_orders.append(order)
            
            if ready_orders:
                db.commit()
            
            return ready_orders
        finally:
            db.close()

