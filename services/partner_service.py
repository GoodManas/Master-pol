"""
Сервис для работы с партнерами
"""
from database.database import SessionLocal
from models import Partner, SalesHistory, PartnerSalesPlace, PartnerRatingHistory
from typing import List, Optional
from datetime import datetime


class PartnerService:
    """Сервис для работы с партнерами"""
    
    @staticmethod
    def get_all() -> List[Partner]:
        """Получить весь список партнеров"""
        db = SessionLocal()
        try:
            return db.query(Partner).all()
        finally:
            db.close()
    
    @staticmethod
    def get_by_id(partner_id: int) -> Optional[Partner]:
        """Получить партнера по ID"""
        db = SessionLocal()
        try:
            return db.query(Partner).filter(Partner.id == partner_id).first()
        finally:
            db.close()
    
    @staticmethod
    def create(partner_data: dict, sales_places_data: List[dict] = None) -> Partner:
        """Создать нового партнера"""
        db = SessionLocal()
        try:
            sales_places = sales_places_data or []
            partner_data_clean = {k: v for k, v in partner_data.items() if k != 'sales_places'}
            partner = Partner(**partner_data_clean)
            db.add(partner)
            db.flush()
            
            # Добавляем места продаж
            for place_data in sales_places:
                place = PartnerSalesPlace(
                    partner_id=partner.id,
                    **place_data
                )
                db.add(place)
            
            db.commit()
            db.refresh(partner)
            return partner
        finally:
            db.close()
    
    @staticmethod
    def update(partner_id: int, partner_data: dict) -> Optional[Partner]:
        """Обновить партнера"""
        db = SessionLocal()
        try:
            partner = db.query(Partner).filter(Partner.id == partner_id).first()
            if partner:
                for key, value in partner_data.items():
                    setattr(partner, key, value)
                db.commit()
                db.refresh(partner)
                return partner
            return None
        finally:
            db.close()
    
    @staticmethod
    def delete(partner_id: int) -> bool:
        """Удалить партнера"""
        db = SessionLocal()
        try:
            partner = db.query(Partner).filter(Partner.id == partner_id).first()
            if partner:
                db.delete(partner)
                db.commit()
                return True
            return False
        finally:
            db.close()
    
    @staticmethod
    def update_rating(partner_id: int, new_rating: int, manager_id: int, reason: str = None) -> Optional[Partner]:
        """Обновить рейтинг партнера с записью в историю"""
        db = SessionLocal()
        try:
            partner = db.query(Partner).filter(Partner.id == partner_id).first()
            if partner:
                old_rating = partner.rating
                partner.rating = new_rating
                
                # Записываем в историю
                rating_history = PartnerRatingHistory(
                    partner_id=partner_id,
                    manager_id=manager_id,
                    old_rating=old_rating,
                    new_rating=new_rating,
                    reason=reason
                )
                db.add(rating_history)
                
                db.commit()
                db.refresh(partner)
                return partner
            return None
        finally:
            db.close()
    
    @staticmethod
    def update_sales_places(partner_id: int, sales_places_data: List[dict]):
        """Обновить места продаж партнера"""
        db = SessionLocal()
        try:
            partner = db.query(Partner).filter(Partner.id == partner_id).first()
            if partner:
                # Удаляем старые места продаж
                db.query(PartnerSalesPlace).filter(PartnerSalesPlace.partner_id == partner_id).delete()
                
                # Добавляем новые
                for place_data in sales_places_data:
                    place = PartnerSalesPlace(
                        partner_id=partner_id,
                        **place_data
                    )
                    db.add(place)
                
                db.commit()
        finally:
            db.close()

