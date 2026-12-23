@echo off
setlocal
cd /d "%~dp0"
echo ================================================
echo  Syntecxhub Task 3 - E-commerce Funnel Analysis
echo ================================================
if not exist .venv\Scripts\python.exe (
    echo Creating Python 3.12 virtual environment...
    py -3.12 -m venv .venv
    if errorlevel 1 (
        echo ERROR: Python 3.12 was not found. Install Python 3.12 and try again.
        pause
        exit /b 1
    )
)
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
if errorlevel 1 goto error
pip install -r requirements.txt
if errorlevel 1 goto error
python SourceCode\run_analysis.py
if errorlevel 1 goto error
echo.
echo SUCCESS: Setup and analysis completed.
echo Now double-click OPEN_DASHBOARD.bat to open the dashboard.
pause
exit /b 0
:error
echo.
echo ERROR: Setup or analysis failed. Read the message above.
pause
exit /b 1
