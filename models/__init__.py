"""
Модели данных для базы данных
"""
from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, ForeignKey, Text, Enum as SQLEnum
from sqlalchemy.orm import relationship
from database.database import Base
from datetime import datetime
import enum

# Импортируем модель пользователя
from models.user import User


class OrderStatus(enum.Enum):
    """Статусы заявки"""
    CREATED = "created"
    PREPAYMENT_PENDING = "prepayment_pending"
    PREPAYMENT_RECEIVED = "prepayment_received"
    IN_PRODUCTION = "in_production"
    READY_FOR_DELIVERY = "ready_for_delivery"
    DELIVERED = "delivered"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class DeliveryType(enum.Enum):
    """Типы доставки"""
    DELIVERY = "delivery"
    SELF_PICKUP = "self_pickup"


class WarehouseOperationType(enum.Enum):
    """Типы операций на складе"""
    MATERIAL_RECEIPT = "material_receipt"
    MATERIAL_RESERVATION = "material_reservation"
    MATERIAL_RELEASE = "material_release"
    MATERIAL_WRITE_OFF = "material_write_off"
    PRODUCT_RECEIPT = "product_receipt"
    PRODUCT_RELEASE = "product_release"


class Partner(Base):
    """Партнер компании"""
    __tablename__ = "partners"
    
    id = Column(Integer, primary_key=True, index=True)
    type = Column(String(100), nullable=False)
    company_name = Column(String(200), nullable=False)
    legal_address = Column(Text, nullable=False)
    inn = Column(String(12), unique=True, nullable=False)
    director_full_name = Column(String(200), nullable=False)
    phone = Column(String(20), nullable=False)
    email = Column(String(100), nullable=False)
    logo_path = Column(String(500), nullable=True)
    rating = Column(Integer, default=0)
    total_sales_volume = Column(Float, default=0.0)
    current_discount = Column(Float, default=0.0)
    
    # Связи
    sales_history = relationship("SalesHistory", back_populates="partner", cascade="all, delete-orphan")
    orders = relationship("Order", back_populates="partner")
    sales_places = relationship("PartnerSalesPlace", back_populates="partner", cascade="all, delete-orphan")
    rating_history = relationship("PartnerRatingHistory", back_populates="partner", cascade="all, delete-orphan")


class PartnerSalesPlace(Base):
    """Места продаж партнера"""
    __tablename__ = "partner_sales_places"
    
    id = Column(Integer, primary_key=True, index=True)
    partner_id = Column(Integer, ForeignKey("partners.id"), nullable=False)
    place_type = Column(String(100), nullable=False)  # розничный магазин, оптовый магазин, интернет-магазин, компания
    place_name = Column(String(200), nullable=False)
    address = Column(Text, nullable=True)
    
    # Связи
    partner = relationship("Partner", back_populates="sales_places")


class PartnerRatingHistory(Base):
    """История изменений рейтинга партнера"""
    __tablename__ = "partner_rating_history"
    
    id = Column(Integer, primary_key=True, index=True)
    partner_id = Column(Integer, ForeignKey("partners.id"), nullable=False)
    manager_id = Column(Integer, ForeignKey("employees.id"), nullable=False)
    date = Column(DateTime, default=datetime.utcnow, nullable=False)
    old_rating = Column(Integer, nullable=False)
    new_rating = Column(Integer, nullable=False)
    reason = Column(Text, nullable=True)
    
    # Связи
    partner = relationship("Partner", back_populates="rating_history")
    manager = relationship("Employee")


class SalesHistory(Base):
    """История реализации продукции партнером"""
    __tablename__ = "sales_history"
    
    id = Column(Integer, primary_key=True, index=True)
    partner_id = Column(Integer, ForeignKey("partners.id"), nullable=False)
    date = Column(DateTime, default=datetime.utcnow, nullable=False)
    sales_volume = Column(Float, nullable=False)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    quantity = Column(Integer, nullable=False)
    
    # Связи
    partner = relationship("Partner", back_populates="sales_history")
    product = relationship("Product", back_populates="sales_history")


class Employee(Base):
    """Сотрудник компании"""
    __tablename__ = "employees"
    
    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(200), nullable=False)
    birth_date = Column(DateTime, nullable=False)
    passport_series = Column(String(4), nullable=False)
    passport_number = Column(String(6), nullable=False)
    bank_account = Column(String(20), nullable=False)
    has_family = Column(Boolean, default=False)
    health_status = Column(String(100), nullable=True)
    access_card_id = Column(String(50), nullable=True)
    employee_type = Column(String(50), nullable=False)  # 'manager', 'production_master', 'regular'
    workshop_number = Column(Integer, nullable=True)  # Для мастеров производства
    
    # Связи
    equipment_accesses = relationship("EquipmentAccess", back_populates="employee", cascade="all, delete-orphan")
    orders = relationship("Order", back_populates="manager")
    access_logs = relationship("EmployeeAccessLog", back_populates="employee", cascade="all, delete-orphan")


class EquipmentAccess(Base):
    """Доступ к оборудованию"""
    __tablename__ = "equipment_accesses"
    
    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"), nullable=False)
    equipment_id = Column(Integer, nullable=False)
    equipment_name = Column(String(200), nullable=False)
    access_granted_date = Column(DateTime, default=datetime.utcnow, nullable=False)
    
    # Связи
    employee = relationship("Employee", back_populates="equipment_accesses")


class EmployeeAccessLog(Base):
    """Лог перемещений сотрудников через турникеты"""
    __tablename__ = "employee_access_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"), nullable=False)
    access_card_id = Column(String(50), nullable=False)
    access_time = Column(DateTime, default=datetime.utcnow, nullable=False)
    access_type = Column(String(50), nullable=False)  # 'entry', 'exit'
    door_location = Column(String(200), nullable=True)
    
    # Связи
    employee = relationship("Employee", back_populates="access_logs")


class Order(Base):
    """Заявка от партнера"""
    __tablename__ = "orders"
    
    id = Column(Integer, primary_key=True, index=True)
    partner_id = Column(Integer, ForeignKey("partners.id"), nullable=False)
    manager_id = Column(Integer, ForeignKey("employees.id"), nullable=False)
    created_date = Column(DateTime, default=datetime.utcnow, nullable=False)
    status = Column(SQLEnum(OrderStatus), default=OrderStatus.CREATED, nullable=False)
    total_cost = Column(Float, default=0.0)
    prepayment_date = Column(DateTime, nullable=True)
    full_payment_date = Column(DateTime, nullable=True)
    delivery_date = Column(DateTime, nullable=True)
    delivery_type = Column(SQLEnum(DeliveryType), nullable=True)
    is_quality_checked = Column(Boolean, default=False)
    is_quantity_checked = Column(Boolean, default=False)
    notification_sent = Column(Boolean, default=False)  # Уведомление об отмене
    cancellation_reason = Column(Text, nullable=True)
    
    # Связи
    partner = relationship("Partner", back_populates="orders")
    manager = relationship("Employee", back_populates="orders")
    items = relationship("OrderItem", back_populates="order", cascade="all, delete-orphan")


class OrderItem(Base):
    """Элемент заявки"""
    __tablename__ = "order_items"
    
    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"), nullable=False)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    quantity = Column(Integer, nullable=False)
    unit_cost = Column(Float, nullable=False)
    production_date = Column(DateTime, nullable=True)
    is_in_production = Column(Boolean, default=False)
    is_ready = Column(Boolean, default=False)
    
    # Связи
    order = relationship("Order", back_populates="items")
    product = relationship("Product", back_populates="order_items")


class Material(Base):
    """Материал (сырье)"""
    __tablename__ = "materials"
    
    id = Column(Integer, primary_key=True, index=True)
    type = Column(String(100), nullable=False)
    name = Column(String(200), nullable=False)
    supplier_id = Column(Integer, ForeignKey("suppliers.id"), nullable=False)
    quantity_per_package = Column(Integer, nullable=False)
    unit_of_measure = Column(String(50), nullable=False)
    description = Column(Text, nullable=True)
    image_path = Column(String(500), nullable=True)
    cost = Column(Float, nullable=False)
    quantity_in_stock = Column(Float, default=0.0)
    minimum_allowed_quantity = Column(Float, default=0.0)
    defect_percentage = Column(Float, default=0.0)
    
    # Связи
    supplier = relationship("Supplier", back_populates="materials")
    stock_history = relationship("MaterialStockHistory", back_populates="material", cascade="all, delete-orphan")
    product_materials = relationship("ProductMaterial", back_populates="material")
    supply_history = relationship("SupplyHistory", back_populates="material")


class MaterialStockHistory(Base):
    """История изменений количества материалов на складе"""
    __tablename__ = "material_stock_history"
    
    id = Column(Integer, primary_key=True, index=True)
    material_id = Column(Integer, ForeignKey("materials.id"), nullable=False)
    date = Column(DateTime, default=datetime.utcnow, nullable=False)
    previous_quantity = Column(Float, nullable=False)
    new_quantity = Column(Float, nullable=False)
    operation_type = Column(String(50), nullable=False)
    comment = Column(Text, nullable=True)
    
    # Связи
    material = relationship("Material", back_populates="stock_history")


class Supplier(Base):
    """Поставщик материалов"""
    __tablename__ = "suppliers"
    
    id = Column(Integer, primary_key=True, index=True)
    type = Column(String(100), nullable=False)
    company_name = Column(String(200), nullable=False)
    inn = Column(String(12), unique=True, nullable=False)
    quality_rating = Column(Float, default=0.0)
    is_active = Column(Boolean, default=True)
    
    # Связи
    materials = relationship("Material", back_populates="supplier")
    supply_history = relationship("SupplyHistory", back_populates="supplier", cascade="all, delete-orphan")


class SupplyHistory(Base):
    """История поставок материалов"""
    __tablename__ = "supply_history"
    
    id = Column(Integer, primary_key=True, index=True)
    supplier_id = Column(Integer, ForeignKey("suppliers.id"), nullable=False)
    material_id = Column(Integer, ForeignKey("materials.id"), nullable=False)
    supply_date = Column(DateTime, default=datetime.utcnow, nullable=False)
    quantity = Column(Float, nullable=False)
    cost = Column(Float, nullable=False)
    quality_score = Column(Float, nullable=True)
    
    # Связи
    supplier = relationship("Supplier", back_populates="supply_history")
    material = relationship("Material", back_populates="supply_history")


class Product(Base):
    """Продукция компании"""
    __tablename__ = "products"
    
    id = Column(Integer, primary_key=True, index=True)
    article = Column(String(50), unique=True, nullable=False)
    type = Column(String(100), nullable=False)
    name = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    image_path = Column(String(500), nullable=True)
    minimum_partner_price = Column(Float, nullable=False)
    length = Column(Float, nullable=False)
    width = Column(Float, nullable=False)
    height = Column(Float, nullable=False)
    weight_without_package = Column(Float, nullable=False)
    weight_with_package = Column(Float, nullable=False)
    quality_certificate_path = Column(String(500), nullable=True)
    standard_number = Column(String(100), nullable=False)
    production_time_hours = Column(Integer, nullable=False)  # Время изготовления в часах
    cost_price = Column(Float, nullable=False)
    workshop_number = Column(Integer, nullable=False)
    required_workers = Column(Integer, nullable=False)
    quantity_in_stock = Column(Float, default=0.0)
    
    # Связи
    price_history = relationship("PriceHistory", back_populates="product", cascade="all, delete-orphan")
    required_materials = relationship("ProductMaterial", back_populates="product", cascade="all, delete-orphan")
    sales_history = relationship("SalesHistory", back_populates="product")
    order_items = relationship("OrderItem", back_populates="product")


class PriceHistory(Base):
    """История изменений минимальной стоимости для партнера"""
    __tablename__ = "price_history"
    
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    date = Column(DateTime, default=datetime.utcnow, nullable=False)
    old_price = Column(Float, nullable=False)
    new_price = Column(Float, nullable=False)
    
    # Связи
    product = relationship("Product", back_populates="price_history")


class ProductMaterial(Base):
    """Материал, необходимый для производства продукции"""
    __tablename__ = "product_materials"
    
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    material_id = Column(Integer, ForeignKey("materials.id"), nullable=False)
    quantity_required = Column(Float, nullable=False)
    
    # Связи
    product = relationship("Product", back_populates="required_materials")
    material = relationship("Material", back_populates="product_materials")


class WarehouseOperation(Base):
    """Операция на складе"""
    __tablename__ = "warehouse_operations"
    
    id = Column(Integer, primary_key=True, index=True)
    operation_type = Column(SQLEnum(WarehouseOperationType), nullable=False)
    date = Column(DateTime, default=datetime.utcnow, nullable=False)
    material_id = Column(Integer, ForeignKey("materials.id"), nullable=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=True)
    quantity = Column(Float, nullable=False)
    comment = Column(Text, nullable=True)
    order_id = Column(Integer, ForeignKey("orders.id"), nullable=True)
    production_id = Column(Integer, nullable=True)
    
    # Связи
    material = relationship("Material")
    product = relationship("Product")
    order = relationship("Order")
