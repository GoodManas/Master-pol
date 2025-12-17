"""
Модуль для работы с базой данных
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Базовый класс для моделей
Base = declarative_base()

# Создание движка базы данных (SQLite для начала)
DATABASE_URL = "sqlite:///master_pol.db"
# echo=False для продакшена, echo=True для отладки
engine = create_engine(DATABASE_URL, echo=False)

# Создание фабрики сессий
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def init_database():
    """Инициализация базы данных - создание всех таблиц"""
    # Импортируем все модели для регистрации их в Base.metadata
    import models  # noqa: F401
    Base.metadata.create_all(bind=engine)


def get_db():
    """Получение сессии базы данных"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

