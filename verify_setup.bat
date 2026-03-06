@echo off
REM Database Connection Setup Verification Script for Windows
REM This script verifies your Supabase connection setup

echo.
echo ============================================================
echo     SUPABASE CONNECTION VERIFICATION SCRIPT
echo ============================================================
echo.

REM Check 1: .env file exists
echo 1. Checking if .env file exists...
if exist ".env" (
    echo    [OK] .env file found
) else (
    echo    [FAIL] .env file NOT found
    echo    Action: Copy .env.example to .env and add your connection string
    pause
    exit /b 1
)

REM Check 2: DATABASE_URL is set
echo.
echo 2. Checking if DATABASE_URL is defined...
for /f "tokens=2 delims==" %%A in ('findstr /R "DATABASE_URL=" .env') do (
    echo    [OK] DATABASE_URL found
    echo    First 50 chars: %%A
    goto :check3
)
echo    [FAIL] DATABASE_URL NOT found in .env
echo    Action: Add DATABASE_URL=postgresql://... to .env
pause
exit /b 1

:check3
REM Check 3: Python dependencies
echo.
echo 3. Checking Python dependencies...

REM Check psycopg2
python -c "import psycopg2; print('   [OK] psycopg2 installed')" 2>nul
if %errorlevel% neq 0 (
    echo    [FAIL] psycopg2 NOT installed
    echo    Action: Run 'pip install -r requirements.txt'
    pause
    exit /b 1
)

REM Check python-dotenv
python -c "import dotenv; print('   [OK] python-dotenv installed')" 2>nul
if %errorlevel% neq 0 (
    echo    [FAIL] python-dotenv NOT installed
    echo    Action: Run 'pip install -r requirements.txt'
    pause
    exit /b 1
)

REM Check Flask
python -c "import flask; print('   [OK] Flask installed')" 2>nul
if %errorlevel% neq 0 (
    echo    [FAIL] Flask NOT installed
    echo    Action: Run 'pip install -r requirements.txt'
    pause
   exit /b 1
)

REM Check 4: Try to connect to database
echo.
echo 4. Testing database connection...
python << 'PYEOF'
import os
from dotenv import load_dotenv
import psycopg2

load_dotenv()
DATABASE_URL = os.getenv('DATABASE_URL')

try:
    conn = psycopg2.connect(DATABASE_URL)
    print("   [OK] Database connection successful!")
    conn.close()
except psycopg2.OperationalError as e:
    print(f"   [FAIL] Connection failed")
    print(f"   Error: {str(e)[:100]}")
    print("   Action: Check your DATABASE_URL in .env file")
    exit(1)
except Exception as e:
    print(f"   [FAIL] Error: {str(e)}")
    exit(1)
PYEOF

if %errorlevel% neq 0 (
    pause
    exit /b 1
)

REM All checks passed
echo.
echo ============================================================
echo             [SUCCESS] ALL CHECKS PASSED!
echo ============================================================
echo.
echo Next steps:
echo   1. Run: python app.py
echo   2. Open: http://localhost:5000
echo   3. Register and start predicting!
echo.
pause
