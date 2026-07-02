@echo off
REM Quick Start Script for Face Mask Detection Web App

echo.
echo ====================================
echo 😷 Face Mask Detection Web App
echo ====================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.7+ from https://www.python.org
    pause
    exit /b 1
)

echo ✅ Python is installed

REM Check if requirements are installed
echo.
echo Installing dependencies...
pip install -r requirements.txt --quiet

if errorlevel 1 (
    echo ❌ Failed to install dependencies
    pause
    exit /b 1
)

echo ✅ Dependencies installed

REM Start the app
echo.
echo 🚀 Starting Streamlit app...
echo.
echo The app will open in your browser at: http://localhost:8501
echo Press Ctrl+C to stop the server
echo.

streamlit run app.py

pause
