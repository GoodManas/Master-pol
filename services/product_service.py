"""
Сервис для работы с продукцией
"""
from database.database import SessionLocal
from models import Product, PriceHistory
from sqlalchemy.orm import Session
from typing import List, Optional


class ProductService:
    """Сервис для работы с продукцией"""
    
    @staticmethod
    def get_all() -> List[Product]:
        """Получить весь список продукции"""
        db = SessionLocal()
        try:
            return db.query(Product).all()
        finally:
            db.close()
    
    @staticmethod
    def get_by_id(product_id: int) -> Optional[Product]:
        """Получить продукцию по ID"""
        db = SessionLocal()
        try:
            return db.query(Product).filter(Product.id == product_id).first()
        finally:
            db.close()
    
    @staticmethod
    def create(product_data: dict) -> Product:
        """Создать новую продукцию"""
        db = SessionLocal()
        try:
            product = Product(**product_data)
            db.add(product)
            db.commit()
            db.refresh(product)
            return product
        finally:
            db.close()
    
    @staticmethod
    def update(product_id: int, product_data: dict) -> Optional[Product]:
        """Обновить продукцию"""
        db = SessionLocal()
        try:
            product = db.query(Product).filter(Product.id == product_id).first()
            if product:
                # Сохраняем старую цену для истории
                old_price = product.minimum_partner_price
                
                for key, value in product_data.items():
                    setattr(product, key, value)
                
                # Если цена изменилась, добавляем запись в историю
                if 'minimum_partner_price' in product_data and product_data['minimum_partner_price'] != old_price:
                    price_history = PriceHistory(
                        product_id=product.id,
                        old_price=old_price,
                        new_price=product_data['minimum_partner_price']
                    )
                    db.add(price_history)
                
                db.commit()
                db.refresh(product)
                return product
            return None
        finally:
            db.close()
    
    @staticmethod
    def delete(product_id: int) -> bool:
        """Удалить продукцию"""
        db = SessionLocal()
        try:
            product = db.query(Product).filter(Product.id == product_id).first()
            if product:
                db.delete(product)
                db.commit()
                return True
            return False
        finally:
            db.close()

