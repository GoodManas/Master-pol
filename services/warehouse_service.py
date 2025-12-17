"""
Сервис для работы со складом
"""
from database.database import SessionLocal
from models import WarehouseOperation, WarehouseOperationType, Material, Product
from datetime import datetime
from typing import List, Optional


class WarehouseService:
    """Сервис для операций на складе"""
    
    @staticmethod
    def register_material_receipt(material_id: int, quantity: float, comment: str = None) -> WarehouseOperation:
        """Зарегистрировать поступление материалов"""
        db = SessionLocal()
        try:
            material = db.query(Material).filter(Material.id == material_id).first()
            if material:
                # Обновляем количество на складе
                material.quantity_in_stock += quantity
                
                # Создаем операцию
                operation = WarehouseOperation(
                    operation_type=WarehouseOperationType.MATERIAL_RECEIPT,
                    material_id=material_id,
                    quantity=quantity,
                    comment=comment or f"Поступление материала {material.name}"
                )
                db.add(operation)
                db.commit()
                db.refresh(operation)
                return operation
            raise ValueError(f"Материал с ID {material_id} не найден")
        finally:
            db.close()
    
    @staticmethod
    def reserve_materials_for_production(order_id: int, material_id: int, quantity: float) -> WarehouseOperation:
        """Резервировать материалы для производства"""
        db = SessionLocal()
        try:
            material = db.query(Material).filter(Material.id == material_id).first()
            if material:
                if material.quantity_in_stock < quantity:
                    raise ValueError(f"Недостаточно материала на складе. Доступно: {material.quantity_in_stock}")
                
                # Резервируем (можно вычесть из доступного количества или создать отдельное поле)
                operation = WarehouseOperation(
                    operation_type=WarehouseOperationType.MATERIAL_RESERVATION,
                    material_id=material_id,
                    order_id=order_id,
                    quantity=quantity,
                    comment=f"Резервирование для заявки №{order_id}"
                )
                db.add(operation)
                db.commit()
                db.refresh(operation)
                return operation
            raise ValueError(f"Материал с ID {material_id} не найден")
        finally:
            db.close()
    
    @staticmethod
    def release_materials_to_production(order_id: int, material_id: int, quantity: float) -> WarehouseOperation:
        """Отпустить материалы в производство"""
        db = SessionLocal()
        try:
            material = db.query(Material).filter(Material.id == material_id).first()
            if material:
                if material.quantity_in_stock < quantity:
                    raise ValueError(f"Недостаточно материала на складе")
                
                material.quantity_in_stock -= quantity
                
                operation = WarehouseOperation(
                    operation_type=WarehouseOperationType.MATERIAL_RELEASE,
                    material_id=material_id,
                    order_id=order_id,
                    quantity=quantity,
                    comment=f"Отпуск в производство для заявки №{order_id}"
                )
                db.add(operation)
                db.commit()
                db.refresh(operation)
                return operation
            raise ValueError(f"Материал с ID {material_id} не найден")
        finally:
            db.close()
    
    @staticmethod
    def write_off_materials(material_id: int, quantity: float, reason: str) -> WarehouseOperation:
        """Списать материалы со склада"""
        db = SessionLocal()
        try:
            material = db.query(Material).filter(Material.id == material_id).first()
            if material:
                if material.quantity_in_stock < quantity:
                    raise ValueError(f"Недостаточно материала на складе")
                
                material.quantity_in_stock -= quantity
                
                operation = WarehouseOperation(
                    operation_type=WarehouseOperationType.MATERIAL_WRITE_OFF,
                    material_id=material_id,
                    quantity=quantity,
                    comment=reason
                )
                db.add(operation)
                db.commit()
                db.refresh(operation)
                return operation
            raise ValueError(f"Материал с ID {material_id} не найден")
        finally:
            db.close()
    
    @staticmethod
    def register_product_receipt(product_id: int, quantity: float, comment: str = None) -> WarehouseOperation:
        """Зарегистрировать поступление готовой продукции"""
        db = SessionLocal()
        try:
            product = db.query(Product).filter(Product.id == product_id).first()
            if product:
                product.quantity_in_stock += quantity
                
                operation = WarehouseOperation(
                    operation_type=WarehouseOperationType.PRODUCT_RECEIPT,
                    product_id=product_id,
                    quantity=quantity,
                    comment=comment or f"Поступление продукции {product.name}"
                )
                db.add(operation)
                db.commit()
                db.refresh(operation)
                return operation
            raise ValueError(f"Продукция с ID {product_id} не найдена")
        finally:
            db.close()
    
    @staticmethod
    def release_product(order_id: int, product_id: int, quantity: float) -> WarehouseOperation:
        """Выбытие готовой продукции (отпуск партнеру)"""
        db = SessionLocal()
        try:
            product = db.query(Product).filter(Product.id == product_id).first()
            if product:
                if product.quantity_in_stock < quantity:
                    raise ValueError(f"Недостаточно продукции на складе")
                
                product.quantity_in_stock -= quantity
                
                operation = WarehouseOperation(
                    operation_type=WarehouseOperationType.PRODUCT_RELEASE,
                    product_id=product_id,
                    order_id=order_id,
                    quantity=quantity,
                    comment=f"Отпуск партнеру по заявке №{order_id}"
                )
                db.add(operation)
                db.commit()
                db.refresh(operation)
                return operation
            raise ValueError(f"Продукция с ID {product_id} не найдена")
        finally:
            db.close()
    
    @staticmethod
    def get_warehouse_movements(material_id: int = None, product_id: int = None, limit: int = 100) -> List[WarehouseOperation]:
        """Получить историю движений товарно-материальных ценностей"""
        db = SessionLocal()
        try:
            query = db.query(WarehouseOperation)
            
            if material_id:
                query = query.filter(WarehouseOperation.material_id == material_id)
            if product_id:
                query = query.filter(WarehouseOperation.product_id == product_id)
            
            return query.order_by(WarehouseOperation.date.desc()).limit(limit).all()
        finally:
            db.close()

