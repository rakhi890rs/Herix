@echo off
REM ============================================================
REM  Bharat Heritage Hub - one-click setup for Windows
REM  Double-click this file, or run it from the VS Code terminal.
REM ============================================================

cd /d "%~dp0"

IF NOT EXIST venv (
    echo Creating virtual environment...
    python -m venv venv
)

call venv\Scripts\activate

echo Installing requirements...
pip install -r requirements.txt

echo Applying migrations...
python manage.py migrate

echo Loading sample data...
python manage.py load_sample_data

IF NOT EXIST media\photo_credits.json (
    echo Downloading the India map and real photographs - this takes a few minutes the first time...
    python manage.py fetch_heritage_assets
)

echo.
echo Starting server at http://127.0.0.1:8000/
echo Press CTRL+C to stop.
python manage.py runserver
