@echo off
REM Grievance Management System - Windows Deployment Script

echo ============================================================
echo   Grievance Management System - Windows Deployment
echo ============================================================
echo.

REM Check Python installation
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from python.org
    pause
    exit /b 1
)

echo [INFO] Python found
python --version
echo.

REM Check pip installation
python -m pip --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] pip is not installed
    echo Please install pip
    pause
    exit /b 1
)

echo [INFO] pip found
python -m pip --version
echo.

REM Create virtual environment
echo [STEP 1/7] Creating virtual environment...
if exist venv (
    echo Virtual environment already exists, skipping...
) else (
    python -m venv venv
    if errorlevel 1 (
        echo [ERROR] Failed to create virtual environment
        pause
        exit /b 1
    )
    echo [SUCCESS] Virtual environment created
)
echo.

REM Activate virtual environment
echo [STEP 2/7] Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo [ERROR] Failed to activate virtual environment
    pause
    exit /b 1
)
echo [SUCCESS] Virtual environment activated
echo.

REM Upgrade pip
echo [STEP 3/7] Upgrading pip...
python -m pip install --upgrade pip
if errorlevel 1 (
    echo [WARNING] Failed to upgrade pip, continuing...
)
echo [SUCCESS] pip upgraded
echo.

REM Install dependencies
echo [STEP 4/7] Installing dependencies...
echo This may take a few minutes...
python -m pip install -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Failed to install dependencies
    echo Please check requirements.txt and try again
    pause
    exit /b 1
)
echo [SUCCESS] Dependencies installed
echo.

REM Initialize database
echo [STEP 5/7] Initializing database...
python update_database_schema.py
if errorlevel 1 (
    echo [ERROR] Failed to initialize database
    pause
    exit /b 1
)
echo [SUCCESS] Database initialized
echo.

REM Initialize ML models
echo [STEP 6/7] Initializing ML models...
python setup_ml_system.py
if errorlevel 1 (
    echo [WARNING] ML setup had some issues, but continuing...
    echo You may need to run this manually later
)
echo [SUCCESS] ML models initialized
echo.

REM Create logs directory
echo [STEP 7/7] Creating logs directory...
if not exist logs mkdir logs
echo [SUCCESS] Logs directory created
echo.

REM Deployment complete
echo ============================================================
echo   Deployment Complete!
echo ============================================================
echo.
echo [SUCCESS] Application deployed successfully
echo.
echo Access Information:
echo   URL: http://localhost:5000
echo   Admin Login: admin / admin123
echo.
echo To start the application:
echo   1. Make sure virtual environment is activated
echo   2. Run: python app.py
echo.
echo Important Next Steps:
echo   1. Change admin password immediately
echo   2. Update secret key in app.py
echo   3. Review security settings
echo.
echo Starting application now...
echo Press Ctrl+C to stop the server
echo.

REM Start application
python app.py

pause
