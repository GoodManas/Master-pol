"""
Сервис для логирования доступа сотрудников через турникеты
"""
from database.database import SessionLocal
from models import EmployeeAccessLog, Employee
from datetime import datetime
from typing import List, Optional


class AccessLogService:
    """Сервис для работы с логами доступа сотрудников"""
    
    @staticmethod
    def log_access(employee_id: int, access_card_id: str, access_type: str, door_location: str = None) -> EmployeeAccessLog:
        """Записать факт прохода через турникет"""
        db = SessionLocal()
        try:
            log_entry = EmployeeAccessLog(
                employee_id=employee_id,
                access_card_id=access_card_id,
                access_type=access_type,  # 'entry' или 'exit'
                door_location=door_location
            )
            db.add(log_entry)
            db.commit()
            db.refresh(log_entry)
            return log_entry
        finally:
            db.close()
    
    @staticmethod
    def get_employee_logs(employee_id: int, date_from: datetime = None, date_to: datetime = None) -> List[EmployeeAccessLog]:
        """Получить логи доступа сотрудника за период"""
        db = SessionLocal()
        try:
            query = db.query(EmployeeAccessLog).filter(EmployeeAccessLog.employee_id == employee_id)
            
            if date_from:
                query = query.filter(EmployeeAccessLog.access_time >= date_from)
            if date_to:
                query = query.filter(EmployeeAccessLog.access_time <= date_to)
            
            return query.order_by(EmployeeAccessLog.access_time.desc()).all()
        finally:
            db.close()
    
    @staticmethod
    def get_all_logs(date_from: datetime = None, date_to: datetime = None, limit: int = 1000) -> List[EmployeeAccessLog]:
        """Получить все логи доступа за период (для аналитики)"""
        db = SessionLocal()
        try:
            query = db.query(EmployeeAccessLog)
            
            if date_from:
                query = query.filter(EmployeeAccessLog.access_time >= date_from)
            if date_to:
                query = query.filter(EmployeeAccessLog.access_time <= date_to)
            
            return query.order_by(EmployeeAccessLog.access_time.desc()).limit(limit).all()
        finally:
            db.close()

