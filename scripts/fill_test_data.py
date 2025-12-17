"""
Скрипт для заполнения базы данных тестовыми данными
"""
import sys
import os
from datetime import datetime, timedelta
from pathlib import Path

# Добавляем корневую директорию в путь
sys.path.insert(0, str(Path(__file__).parent.parent))

from database.database import init_database, SessionLocal, engine
import logging

# Отключаем логирование SQLAlchemy для избежания проблем с кодировкой
logging.getLogger('sqlalchemy.engine').setLevel(logging.WARNING)
from models import (
    Partner, PartnerSalesPlace, Product, Material, Supplier,
    Employee, SalesHistory, Order, OrderItem, OrderStatus
)
from services.auth_service import AuthService
from services.discount_service import DiscountService


def fill_test_data():
    """Заполнить базу данных тестовыми данными"""
    db = SessionLocal()
    try:
        print("Начало заполнения тестовыми данными...")
        
        # 1. Создание администратора
        print("Создание пользователей...")
        try:
            admin = AuthService.create_user(
                username="admin",
                email="admin@masterpol.ru",
                password="admin123",
                full_name="Администратор системы",
                is_admin=True
            )
            print(f"[OK] Создан администратор: {admin.username}")
        except Exception as e:
            print(f"[INFO] Администратор уже существует или ошибка: {str(e)}")
        
        try:
            manager = AuthService.create_user(
                username="manager",
                email="manager@masterpol.ru",
                password="manager123",
                full_name="Менеджер по продажам"
            )
            print(f"[OK] Создан менеджер: {manager.username}")
        except Exception as e:
            print(f"[INFO] Менеджер уже существует или ошибка: {str(e)}")
        
        # 2. Создание партнеров
        print("\nСоздание партнеров...")
        partners_data = [
            {
                "type": "ЗАО",
                "company_name": "База Строитель",
                "legal_address": "652050, Кемеровская область, город Юрга, ул. Лесная, 15",
                "inn": "2222455179",
                "director_full_name": "Иванова Александра Ивановна",
                "phone": "493 123 45 67",
                "email": "aleksandraivanova@ml.ru",
                "rating": 7,
                "sales_places": [
                    {"place_type": "розничный магазин", "place_name": "Магазин на ул. Лесной, 15"},
                    {"place_type": "интернет-магазин", "place_name": "stroitel-online.ru"}
                ]
            },
            {
                "type": "ООО",
                "company_name": "Паркет 29",
                "legal_address": "164500, Архангельская область, город Северодвинск, ул. Строителей, 10",
                "inn": "3333888520",
                "director_full_name": "Петров Василий Петрович",
                "phone": "987 123 56 78",
                "email": "vppetrov@vl.ru",
                "rating": 7,
                "sales_places": [
                    {"place_type": "оптовый магазин", "place_name": "Склад на ул. Строителей"},
                    {"place_type": "розничный магазин", "place_name": "Магазин Паркет 29"}
                ]
            },
            {
                "type": "ПАО",
                "company_name": "Стройсервис",
                "legal_address": "188910, Ленинградская область, город Приморск, ул. Парковая, 21",
                "inn": "4440391035",
                "director_full_name": "Соловьев Андрей Николаевич",
                "phone": "812 223 32 00",
                "email": "ansolovev@st.ru",
                "rating": 7,
                "sales_places": [
                    {"place_type": "компания", "place_name": "Офис продаж"},
                    {"place_type": "интернет-магазин", "place_name": "stroyservis.ru"}
                ]
            },
            {
                "type": "ОАО",
                "company_name": "Ремонт и отделка",
                "legal_address": "143960, Московская область, город Реутов, ул. Свободы, 51",
                "inn": "1111520857",
                "director_full_name": "Воробьева Екатерина Валерьевна",
                "phone": "444 222 33 11",
                "email": "ekaterina.vorobeva@ml.ru",
                "rating": 5,
                "sales_places": [
                    {"place_type": "розничный магазин", "place_name": "Магазин на ул. Свободы"},
                    {"place_type": "компания", "place_name": "Офис компании"}
                ]
            },
            {
                "type": "ЗАО",
                "company_name": "МонтажПро",
                "legal_address": "309500, Белгородская область, город Старый Оскол, ул. Рабочая, 122",
                "inn": "5552431140",
                "director_full_name": "Степанов Степан Сергеевич",
                "phone": "912 888 33 33",
                "email": "stepanov@stepan.ru",
                "rating": 10,
                "sales_places": [
                    {"place_type": "оптовый магазин", "place_name": "Склад МонтажПро"},
                    {"place_type": "интернет-магазин", "place_name": "montazhpro.ru"},
                    {"place_type": "розничный магазин", "place_name": "Магазин на ул. Рабочей"}
                ]
            }
        ]
        
        partners = []
        for p_data in partners_data:
            sales_places = p_data.pop("sales_places", [])
            partner = Partner(**p_data)
            db.add(partner)
            db.flush()
            
            for place_data in sales_places:
                place = PartnerSalesPlace(partner_id=partner.id, **place_data)
                db.add(place)
            
            partners.append(partner)
            print(f"[OK] Создан партнер: {partner.company_name}")
        
        # 3. Создание поставщиков
        print("\nСоздание поставщиков...")
        suppliers_data = [
            {"type": "ООО", "company_name": "Древесные материалы", "inn": "1234567890", "quality_rating": 8.5},
            {"type": "ООО", "company_name": "Покрытия Премиум", "inn": "2345678901", "quality_rating": 9.2},
            {"type": "ЗАО", "company_name": "Сырье и компоненты", "inn": "3456789012", "quality_rating": 7.8},
        ]
        
        suppliers = []
        for s_data in suppliers_data:
            supplier = Supplier(**s_data)
            db.add(supplier)
            suppliers.append(supplier)
            print(f"[OK] Создан поставщик: {supplier.company_name}")
        
        db.flush()
        
        # 4. Создание материалов
        print("\nСоздание материалов...")
        materials_data = [
            {
                "type": "Тип материала 1",
                "name": "Древесина ясень",
                "supplier_id": suppliers[0].id,
                "quantity_per_package": 10,
                "unit_of_measure": "м²",
                "cost": 500.0,
                "quantity_in_stock": 1000.0,
                "minimum_allowed_quantity": 100.0,
                "defect_percentage": 0.10
            },
            {
                "type": "Тип материала 2",
                "name": "Древесина дуб",
                "supplier_id": suppliers[0].id,
                "quantity_per_package": 10,
                "unit_of_measure": "м²",
                "cost": 800.0,
                "quantity_in_stock": 800.0,
                "minimum_allowed_quantity": 100.0,
                "defect_percentage": 0.95
            },
            {
                "type": "Тип материала 3",
                "name": "Пробковое сырье",
                "supplier_id": suppliers[1].id,
                "quantity_per_package": 5,
                "unit_of_measure": "м²",
                "cost": 600.0,
                "quantity_in_stock": 500.0,
                "minimum_allowed_quantity": 50.0,
                "defect_percentage": 0.28
            },
            {
                "type": "Тип материала 4",
                "name": "Клеевой состав",
                "supplier_id": suppliers[2].id,
                "quantity_per_package": 20,
                "unit_of_measure": "кг",
                "cost": 150.0,
                "quantity_in_stock": 2000.0,
                "minimum_allowed_quantity": 200.0,
                "defect_percentage": 0.55
            },
            {
                "type": "Тип материала 5",
                "name": "Защитное покрытие",
                "supplier_id": suppliers[1].id,
                "quantity_per_package": 15,
                "unit_of_measure": "л",
                "cost": 300.0,
                "quantity_in_stock": 1500.0,
                "minimum_allowed_quantity": 150.0,
                "defect_percentage": 0.34
            }
        ]
        
        materials = []
        for m_data in materials_data:
            material = Material(**m_data)
            db.add(material)
            materials.append(material)
            print(f"[OK] Создан материал: {material.name}")
        
        db.flush()
        
        # 5. Создание продукции
        print("\nСоздание продукции...")
        products_data = [
            {
                "article": "8758385",
                "type": "Паркетная доска",
                "name": "Паркетная доска Ясень темный однополосная 14 мм",
                "minimum_partner_price": 4456.90,
                "length": 120.0,
                "width": 20.0,
                "height": 1.4,
                "weight_without_package": 15.5,
                "weight_with_package": 16.2,
                "standard_number": "ГОСТ 862.1-2017",
                "production_time_hours": 48,
                "cost_price": 3000.0,
                "workshop_number": 1,
                "required_workers": 3,
                "quantity_in_stock": 500.0
            },
            {
                "article": "8858958",
                "type": "Паркетная доска",
                "name": "Инженерная доска Дуб Французская елка однополосная 12 мм",
                "minimum_partner_price": 7330.99,
                "length": 120.0,
                "width": 20.0,
                "height": 1.2,
                "weight_without_package": 18.0,
                "weight_with_package": 19.0,
                "standard_number": "ГОСТ 862.1-2017",
                "production_time_hours": 72,
                "cost_price": 5000.0,
                "workshop_number": 1,
                "required_workers": 4,
                "quantity_in_stock": 300.0
            },
            {
                "article": "7750282",
                "type": "Ламинат",
                "name": "Ламинат Дуб дымчато-белый 33 класс 12 мм",
                "minimum_partner_price": 1799.33,
                "length": 130.0,
                "width": 20.0,
                "height": 1.2,
                "weight_without_package": 12.0,
                "weight_with_package": 13.0,
                "standard_number": "EN 13329",
                "production_time_hours": 24,
                "cost_price": 1200.0,
                "workshop_number": 2,
                "required_workers": 2,
                "quantity_in_stock": 1000.0
            },
            {
                "article": "7028748",
                "type": "Ламинат",
                "name": "Ламинат Дуб серый 32 класс 8 мм с фаской",
                "minimum_partner_price": 3890.41,
                "length": 130.0,
                "width": 20.0,
                "height": 0.8,
                "weight_without_package": 10.0,
                "weight_with_package": 11.0,
                "standard_number": "EN 13329",
                "production_time_hours": 20,
                "cost_price": 2500.0,
                "workshop_number": 2,
                "required_workers": 2,
                "quantity_in_stock": 800.0
            },
            {
                "article": "5012543",
                "type": "Пробковое покрытие",
                "name": "Пробковое напольное клеевое покрытие 32 класс 4 мм",
                "minimum_partner_price": 5450.59,
                "length": 90.0,
                "width": 30.0,
                "height": 0.4,
                "weight_without_package": 8.0,
                "weight_with_package": 9.0,
                "standard_number": "EN 14041",
                "production_time_hours": 36,
                "cost_price": 4000.0,
                "workshop_number": 3,
                "required_workers": 2,
                "quantity_in_stock": 400.0
            }
        ]
        
        products = []
        for p_data in products_data:
            product = Product(**p_data)
            db.add(product)
            products.append(product)
            print(f"[OK] Создана продукция: {product.name}")
        
        db.flush()
        
        # 6. Создание сотрудников (менеджеров)
        print("\nСоздание сотрудников...")
        employees_data = [
            {
                "full_name": "Смирнов Иван Петрович",
                "birth_date": datetime(1985, 5, 15),
                "passport_series": "4501",
                "passport_number": "123456",
                "bank_account": "40817810099910004312",
                "has_family": True,
                "health_status": "Здоров",
                "employee_type": "manager",
                "access_card_id": "CARD001"
            },
            {
                "full_name": "Козлова Мария Сергеевна",
                "birth_date": datetime(1990, 8, 22),
                "passport_series": "4502",
                "passport_number": "234567",
                "bank_account": "40817810099910004313",
                "has_family": True,
                "health_status": "Здоров",
                "employee_type": "manager",
                "access_card_id": "CARD002"
            },
            {
                "full_name": "Петров Алексей Владимирович",
                "birth_date": datetime(1988, 3, 10),
                "passport_series": "4503",
                "passport_number": "345678",
                "bank_account": "40817810099910004314",
                "has_family": False,
                "health_status": "Здоров",
                "employee_type": "production_master",
                "workshop_number": 1,
                "access_card_id": "CARD003"
            }
        ]
        
        employees = []
        for e_data in employees_data:
            employee = Employee(**e_data)
            db.add(employee)
            employees.append(employee)
            print(f"[OK] Создан сотрудник: {employee.full_name}")
        
        db.flush()
        
        # 7. Создание истории продаж
        print("\nСоздание истории продаж...")
        sales_data = [
            {"partner": 0, "product": 0, "quantity": 15500, "date": "2023-03-23", "price": 4456.90},
            {"partner": 0, "product": 0, "quantity": 12350, "date": "2023-12-18", "price": 4456.90},
            {"partner": 0, "product": 2, "quantity": 37400, "date": "2024-06-07", "price": 1799.33},
            {"partner": 1, "product": 0, "quantity": 35000, "date": "2022-12-02", "price": 4456.90},
            {"partner": 1, "product": 1, "quantity": 1250, "date": "2023-05-17", "price": 7330.99},
            {"partner": 1, "product": 2, "quantity": 1000, "date": "2024-06-07", "price": 1799.33},
            {"partner": 1, "product": 3, "quantity": 7550, "date": "2024-07-01", "price": 3890.41},
            {"partner": 2, "product": 3, "quantity": 7250, "date": "2023-01-22", "price": 3890.41},
            {"partner": 2, "product": 4, "quantity": 2500, "date": "2024-07-05", "price": 5450.59},
            {"partner": 3, "product": 1, "quantity": 59050, "date": "2023-03-20", "price": 7330.99},
            {"partner": 3, "product": 2, "quantity": 37200, "date": "2024-03-12", "price": 1799.33},
            {"partner": 3, "product": 3, "quantity": 4500, "date": "2024-05-14", "price": 3890.41},
            {"partner": 4, "product": 0, "quantity": 50000, "date": "2023-09-19", "price": 4456.90},
            {"partner": 4, "product": 0, "quantity": 670000, "date": "2023-11-10", "price": 4456.90},
            {"partner": 4, "product": 1, "quantity": 35000, "date": "2024-04-15", "price": 7330.99},
            {"partner": 4, "product": 2, "quantity": 25000, "date": "2024-06-12", "price": 1799.33},
        ]
        
        total_sales = {}
        for sale in sales_data:
            partner = partners[sale["partner"]]
            product = products[sale["product"]]
            sale_date = datetime.strptime(sale["date"], "%Y-%m-%d")
            sales_volume = sale["price"] * sale["quantity"]
            
            sales_history = SalesHistory(
                partner_id=partner.id,
                product_id=product.id,
                quantity=sale["quantity"],
                sales_volume=sales_volume,
                date=sale_date
            )
            db.add(sales_history)
            
            # Подсчитываем общий объем продаж партнера
            if partner.id not in total_sales:
                total_sales[partner.id] = 0
            total_sales[partner.id] += sales_volume
        
        # Обновляем общий объем продаж и скидки партнеров
        for partner_id, total_volume in total_sales.items():
            partner = db.query(Partner).filter(Partner.id == partner_id).first()
            if partner:
                partner.total_sales_volume = total_volume
                partner.current_discount = DiscountService.calculate_discount(total_volume)
        
        print(f"[OK] Создано {len(sales_data)} записей истории продаж")
        
        db.commit()
        print("\n[OK] Все тестовые данные успешно добавлены!")
        
    except Exception as e:
        db.rollback()
        print(f"\n[ERROR] Ошибка при заполнении данными: {str(e)}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()


if __name__ == "__main__":
    # Инициализируем базу данных
    init_database()
    
    # Заполняем тестовыми данными
    fill_test_data()

