@echo off
echo Setting up Twitter/X Crawler dependencies...

REM Check if Node.js is installed
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Node.js is not installed or not in PATH.
    echo Please install Node.js from https://nodejs.org/ first.
    pause
    exit /b 1
)

echo Installing Python dependencies...
python -m pip install -r requirements.txt

echo Installing tweet-harvest...
npm install -g tweet-harvest@2.2.8

echo Setup complete!
echo.
echo To run the application, execute: python twitter_crawler_app.py
pause