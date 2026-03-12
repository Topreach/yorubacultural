@echo off
echo ========================================
echo YORUBA CULTURAL PLATFORM - FRONTEND ONLY
echo ========================================
echo.

echo [1/4] Clearing frontend cache...
cd c:\Users\Dell\IFA\yoruba-cultural-platform\frontend
if exist ".next" (
    echo Removing .next directory...
    rmdir /s /q .next
    echo ✓ .next cleared
) else (
    echo ✓ .next already clean
)

if exist "node_modules\.cache" (
    echo Removing node_modules cache...
    rmdir /s /q node_modules\.cache
    echo ✓ node_modules cache cleared
) else (
    echo ✓ node_modules cache already clean
)

echo.
echo [2/4] Setting up memory-optimized environment...
set NODE_OPTIONS=--max-old-space-size=16384 --max-semi-space-size=128
set NODE_ENV=development
set NEXT_TELEMETRY_DISABLED=1
set ANALYZE=false
set TURBOPACK=1
set NODE_NO_WARNINGS=1
set NODE_DISABLE_COLORS=1

echo.
echo [3/4] Checking dependencies...
if not exist "node_modules" (
    echo Installing dependencies...
    npm install --no-audit --no-fund
    echo ✓ Dependencies installed
) else (
    echo ✓ Dependencies already installed
)

echo.
echo [4/4] Starting Next.js frontend server...
echo Frontend will run at: http://localhost:3002
echo Memory allocation: 16GB
echo Turbo Mode: Enabled (faster builds)
echo.
echo Press Ctrl+C to stop the server
echo.

npx next dev --port 3002

echo.
echo ========================================
echo FRONTEND SERVER STOPPED
echo ========================================
echo.
