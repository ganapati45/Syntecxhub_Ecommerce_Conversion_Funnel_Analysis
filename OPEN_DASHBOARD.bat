@echo off
setlocal
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe (
    echo Please run START_PROJECT.bat first.
    pause
    exit /b 1
)
call .venv\Scripts\activate.bat
python -m streamlit run dashboard.py
