"""
Сервис для авторизации пользователей
"""
from database.database import SessionLocal
from models.user import User
from typing import Optional
from datetime import datetime
import hashlib
import secrets


def hash_password(password: str) -> str:
    """Хеширование пароля с использованием SHA256 и соли"""
    salt = secrets.token_hex(16)
    password_hash = hashlib.sha256((password + salt).encode()).hexdigest()
    return f"{salt}:{password_hash}"


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Проверка пароля"""
    try:
        salt, password_hash = hashed_password.split(":", 1)
        computed_hash = hashlib.sha256((plain_password + salt).encode()).hexdigest()
        return computed_hash == password_hash
    except:
        return False


class AuthService:
    """Сервис для работы с авторизацией"""
    
    @staticmethod
    def verify_password(plain_password: str, hashed_password: str) -> bool:
        """Проверить пароль"""
        return verify_password(plain_password, hashed_password)
    
    @staticmethod
    def get_password_hash(password: str) -> str:
        """Получить хеш пароля"""
        return hash_password(password)
    
    @staticmethod
    def authenticate_user(username: str, password: str) -> Optional[User]:
        """Аутентификация пользователя"""
        db = SessionLocal()
        try:
            user = db.query(User).filter(User.username == username).first()
            if not user:
                return None
            if not user.is_active:
                return None
            if not AuthService.verify_password(password, user.hashed_password):
                return None
            
            # Обновляем время последнего входа
            user.last_login = datetime.utcnow()
            db.commit()
            db.refresh(user)
            
            return user
        finally:
            db.close()
    
    @staticmethod
    def create_user(username: str, email: str, password: str, full_name: str = None, is_admin: bool = False) -> User:
        """Создать нового пользователя"""
        db = SessionLocal()
        try:
            # Проверяем, существует ли пользователь
            existing_user = db.query(User).filter(
                (User.username == username) | (User.email == email)
            ).first()
            if existing_user:
                raise ValueError("Пользователь с таким именем или email уже существует")
            
            hashed_password = AuthService.get_password_hash(password)
            user = User(
                username=username,
                email=email,
                hashed_password=hashed_password,
                full_name=full_name,
                is_admin=is_admin
            )
            db.add(user)
            db.commit()
            db.refresh(user)
            return user
        finally:
            db.close()
    
    @staticmethod
    def get_user_by_username(username: str) -> Optional[User]:
        """Получить пользователя по имени"""
        db = SessionLocal()
        try:
            return db.query(User).filter(User.username == username).first()
        finally:
            db.close()

