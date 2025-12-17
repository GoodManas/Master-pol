@echo off
echo Создание виртуального окружения...
py -m venv venv

echo Активация виртуального окружения...
call venv\Scripts\activate.bat

echo Установка зависимостей...
pip install -r requirements.txt

echo.
echo Готово! Виртуальное окружение создано и зависимости установлены.
echo Для запуска приложения используйте: python main.py
echo.
pause

