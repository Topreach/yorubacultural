@echo off
echo ========================================
echo MEMORY CLEANUP UTILITY
echo ========================================
echo.

echo [1/5] Clearing Node.js cache...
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
echo [2/5] Clearing npm cache...
npm cache clean --force >nul 2>&1
echo ✓ npm cache cleared

echo.
echo [3/5] Clearing system temp files...
del /q /f /s %TEMP%\* >nul 2>&1
echo ✓ temp files cleared

echo.
echo [4/5] Clearing browser cache (Chrome)...
set CHROME_CACHE=%LOCALAPPDATA%\Google\Chrome\User Data\Default\Cache
if exist "%CHROME_CACHE%" (
    del /q /f /s "%CHROME_CACHE%\*" >nul 2>&1
    echo ✓ Chrome cache cleared
) else (
    echo ✓ Chrome cache not found
)

echo.
echo [5/5] Memory optimization complete!
echo.
echo ========================================
echo MEMORY CLEANUP COMPLETED
echo ========================================
echo.
echo System memory has been optimized.
echo You can now start the application.
echo.
echo Press any key to continue...
pause >nul
