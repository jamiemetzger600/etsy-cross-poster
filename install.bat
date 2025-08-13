@echo off
echo 🎯 Installing Etsy Cross-Poster...
echo.

REM Check if Python 3 is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python 3 is not installed. Please install Python 3 first.
    pause
    exit /b 1
)

echo ✅ Python 3 found

REM Create virtual environment
echo 📦 Creating virtual environment...
python -m venv etsy_env

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call etsy_env\Scripts\activate.bat

REM Install requirements
echo 📥 Installing dependencies...
pip install -r requirements.txt

REM Create .env file from template
if not exist .env (
    echo ⚙️  Creating configuration file...
    copy config_template.env .env
    echo ✅ Created .env file - you can configure API keys in the Settings tab
)

echo.
echo 🎉 Installation complete!
echo.
echo To run the app:
echo   run_app.bat
echo.
echo Or manually:
echo   etsy_env\Scripts\activate.bat
echo   python etsy_cross_poster.py
echo.
pause