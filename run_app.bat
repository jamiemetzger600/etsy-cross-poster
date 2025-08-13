@echo off
echo Starting Etsy Cross-Poster...

REM Navigate to the app directory
cd /d "%~dp0"

REM Activate virtual environment
call etsy_env\Scripts\activate.bat

REM Run the application
python etsy_cross_poster.py

pause