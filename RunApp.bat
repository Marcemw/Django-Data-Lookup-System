@echo off
echo Iniciando Aplicacion...
set PATH=%CD%\venv\Scripts;%PATH%
start "" http://127.0.0.1:8000/
python manage.py runserver --noreload
pause