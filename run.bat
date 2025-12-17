@echo off
echo Активация виртуального окружения...
call venv\Scripts\activate.bat

echo Запуск приложения...
python main.py

pause

