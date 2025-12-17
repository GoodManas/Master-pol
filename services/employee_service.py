"""
Сервис для работы с сотрудниками
"""
from database.database import SessionLocal
from models import Employee, EquipmentAccess
from typing import List, Optional


class EmployeeService:
    """Сервис для работы с сотрудниками"""
    
    @staticmethod
    def get_all() -> List[Employee]:
        """Получить весь список сотрудников"""
        db = SessionLocal()
        try:
            return db.query(Employee).all()
        finally:
            db.close()
    
    @staticmethod
    def get_by_id(employee_id: int) -> Optional[Employee]:
        """Получить сотрудника по ID"""
        db = SessionLocal()
        try:
            return db.query(Employee).filter(Employee.id == employee_id).first()
        finally:
            db.close()
    
    @staticmethod
    def create(employee_data: dict) -> Employee:
        """Создать нового сотрудника"""
        db = SessionLocal()
        try:
            employee = Employee(**employee_data)
            db.add(employee)
            db.commit()
            db.refresh(employee)
            return employee
        finally:
            db.close()
    
    @staticmethod
    def update(employee_id: int, employee_data: dict) -> Optional[Employee]:
        """Обновить сотрудника"""
        db = SessionLocal()
        try:
            employee = db.query(Employee).filter(Employee.id == employee_id).first()
            if employee:
                for key, value in employee_data.items():
                    setattr(employee, key, value)
                db.commit()
                db.refresh(employee)
                return employee
            return None
        finally:
            db.close()
    
    @staticmethod
    def delete(employee_id: int) -> bool:
        """Удалить сотрудника"""
        db = SessionLocal()
        try:
            employee = db.query(Employee).filter(Employee.id == employee_id).first()
            if employee:
                db.delete(employee)
                db.commit()
                return True
            return False
        finally:
            db.close()
    
    @staticmethod
    def add_equipment_access(employee_id: int, equipment_id: int, equipment_name: str) -> Optional[EquipmentAccess]:
        """Добавить доступ к оборудованию"""
        db = SessionLocal()
        try:
            access = EquipmentAccess(
                employee_id=employee_id,
                equipment_id=equipment_id,
                equipment_name=equipment_name
            )
            db.add(access)
            db.commit()
            db.refresh(access)
            return access
        finally:
            db.close()

