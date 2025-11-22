@echo off
echo Installing Twitter/X Crawler dependencies and running the application...

echo Installing required Python packages...
python -m pip install -r requirements.txt

echo.
echo Please make sure Node.js is installed on your system.
echo If not, download it from: https://nodejs.org/
echo After installation, restart this script.
echo.

pause

echo.
echo Running the Twitter/X Crawler application...
python twitter_crawler_app.py

pause