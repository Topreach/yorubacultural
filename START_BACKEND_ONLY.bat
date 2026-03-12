@echo off
echo ========================================
echo YORUBA CULTURAL PLATFORM - BACKEND ONLY
echo ========================================
echo.

echo [1/3] Activating Python virtual environment...
cd c:\Users\Dell\IFA\yoruba-cultural-platform\backend
call venv\Scripts\activate.bat
set PYTHONPATH=%CD%
set PYTHONUNBUFFERED=1

echo.
echo [2/3] Starting FastAPI backend server...
echo Server will run at: http://localhost:8000
echo API Documentation: http://localhost:8000/docs
echo.
echo Press Ctrl+C to stop the server
echo.

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 --workers 1 --log-level info

echo.
echo ========================================
echo BACKEND SERVER STOPPED
echo ========================================
echo.
