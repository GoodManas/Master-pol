"""
Сервис для расчета скидок партнеров
"""
from database.database import SessionLocal
from models import Partner
from typing import Optional


class DiscountService:
    """Сервис для расчета скидок на основе объема продаж"""
    
    # Пороги для скидок (в рублях)
    DISCOUNT_THRESHOLDS = {
        0: 0.0,           # 0% скидка при объеме < 100000
        100000: 2.0,      # 2% скидка при объеме >= 100000
        500000: 5.0,      # 5% скидка при объеме >= 500000
        1000000: 10.0,    # 10% скидка при объеме >= 1000000
        5000000: 15.0,    # 15% скидка при объеме >= 5000000
    }
    
    @staticmethod
    def calculate_discount(total_sales_volume: float) -> float:
        """Рассчитать скидку на основе общего объема продаж"""
        # Находим максимальный порог, который не превышает объем продаж
        discount = 0.0
        for threshold, discount_value in sorted(DiscountService.DISCOUNT_THRESHOLDS.items(), reverse=True):
            if total_sales_volume >= threshold:
                discount = discount_value
                break
        return discount
    
    @staticmethod
    def update_partner_discount(partner_id: int) -> Optional[Partner]:
        """Обновить скидку партнера на основе его объема продаж"""
        db = SessionLocal()
        try:
            partner = db.query(Partner).filter(Partner.id == partner_id).first()
            if partner:
                new_discount = DiscountService.calculate_discount(partner.total_sales_volume)
                partner.current_discount = new_discount
                db.commit()
                db.refresh(partner)
                return partner
            return None
        finally:
            db.close()
    
    @staticmethod
    def recalculate_all_discounts():
        """Пересчитать скидки для всех партнеров"""
        db = SessionLocal()
        try:
            partners = db.query(Partner).all()
            for partner in partners:
                partner.current_discount = DiscountService.calculate_discount(partner.total_sales_volume)
            db.commit()
        finally:
            db.close()

