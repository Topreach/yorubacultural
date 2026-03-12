@echo off
echo 🌟 STARTING YORUBA CULTURAL PLATFORM
echo =====================================

echo.
echo 🗄️ Starting Backend Server...
start "Backend" cmd /k "cd c:\Users\Dell\IFA\yoruba-cultural-platform\backend && call venv\Scripts\activate.bat && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"

timeout /t 3 /nobreak >nul

echo.
echo 🌐 Starting Frontend Server...
start "Frontend" cmd /k "cd c:\Users\Dell\IFA\yoruba-cultural-platform\frontend && npx next dev --port 3002"

timeout /t 3 /nobreak >nul

echo.
echo 📱 Starting Mobile App...
start "Mobile" cmd /k "cd c:\Users\Dell\IFA\yoruba-cultural-platform\mobile && npm start"

echo.
echo 🎉 ALL SERVICES STARTING!
echo.
echo 📊 Access Points:
echo    🌐 Frontend: http://localhost:3002
echo    🗄️ Backend:  http://localhost:8000
echo    📱 Mobile:   http://localhost:19002
echo    📚 API Docs: http://localhost:8000/docs
echo.
echo Press any key to exit...
pause
