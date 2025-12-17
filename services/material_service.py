"""
Сервис для работы с материалами
"""
from database.database import SessionLocal
from models import Material, MaterialStockHistory, Supplier
from typing import List, Optional
from sqlalchemy.orm import joinedload


class MaterialService:
    """Сервис для работы с материалами"""
    
    @staticmethod
    def get_all() -> List[Material]:
        """Получить весь список материалов"""
        db = SessionLocal()
        try:
            return (
                db.query(Material)
                .options(joinedload(Material.supplier))
                .all()
            )
        finally:
            db.close()
    
    @staticmethod
    def get_by_id(material_id: int) -> Optional[Material]:
        """Получить материал по ID"""
        db = SessionLocal()
        try:
            return (
                db.query(Material)
                .options(joinedload(Material.supplier))
                .filter(Material.id == material_id)
                .first()
            )
        finally:
            db.close()
    
    @staticmethod
    def create(material_data: dict) -> Material:
        """Создать новый материал"""
        db = SessionLocal()
        try:
            material = Material(**material_data)
            db.add(material)
            db.commit()
            db.refresh(material)
            return material
        finally:
            db.close()
    
    @staticmethod
    def update(material_id: int, material_data: dict) -> Optional[Material]:
        """Обновить материал"""
        db = SessionLocal()
        try:
            material = db.query(Material).filter(Material.id == material_id).first()
            if material:
                for key, value in material_data.items():
                    setattr(material, key, value)
                db.commit()
                db.refresh(material)
                return material
            return None
        finally:
            db.close()
    
    @staticmethod
    def delete(material_id: int) -> bool:
        """Удалить материал"""
        db = SessionLocal()
        try:
            material = db.query(Material).filter(Material.id == material_id).first()
            if material:
                db.delete(material)
                db.commit()
                return True
            return False
        finally:
            db.close()
    
    @staticmethod
    def update_stock(material_id: int, new_quantity: float, operation_type: str, comment: str = None) -> Optional[Material]:
        """Обновить количество материала на складе с записью в историю"""
        db = SessionLocal()
        try:
            material = db.query(Material).filter(Material.id == material_id).first()
            if material:
                old_quantity = material.quantity_in_stock
                material.quantity_in_stock = new_quantity
                
                # Записываем в историю
                history = MaterialStockHistory(
                    material_id=material_id,
                    previous_quantity=old_quantity,
                    new_quantity=new_quantity,
                    operation_type=operation_type,
                    comment=comment
                )
                db.add(history)
                db.commit()
                db.refresh(material)
                return material
            return None
        finally:
            db.close()


class SupplierService:
    """Сервис для работы с поставщиками"""
    
    @staticmethod
    def get_all() -> List[Supplier]:
        """Получить весь список поставщиков"""
        db = SessionLocal()
        try:
            return db.query(Supplier).all()
        finally:
            db.close()
    
    @staticmethod
    def create(supplier_data: dict) -> Supplier:
        """Создать нового поставщика"""
        db = SessionLocal()
        try:
            supplier = Supplier(**supplier_data)
            db.add(supplier)
            db.commit()
            db.refresh(supplier)
            return supplier
        finally:
            db.close()

