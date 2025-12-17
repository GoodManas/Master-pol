#!/bin/bash

echo "Создание виртуального окружения..."
python3 -m venv venv

echo "Активация виртуального окружения..."
source venv/bin/activate

echo "Установка зависимостей..."
pip install -r requirements.txt

echo ""
echo "Готово! Виртуальное окружение создано и зависимости установлены."
echo "Для запуска приложения используйте: python main.py"

