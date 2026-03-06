#!/bin/bash
# Database Connection Setup Verification Script
# This script verifies your Supabase connection setup

echo ""
echo "╔══════════════════════════════════════════════════════════════╗"
echo "║     SUPABASE CONNECTION VERIFICATION SCRIPT                  ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo ""

# Check 1: .env file exists
echo "1. Checking if .env file exists..."
if [ -f ".env" ]; then
    echo "   ✓ .env file found"
else
    echo "   ✗ .env file NOT found"
    echo "     Action: Copy .env.example to .env and add your connection string"
    exit 1
fi

# Check 2: DATABASE_URL is set
echo ""
echo "2. Checking if DATABASE_URL is defined..."
if grep -q "DATABASE_URL=" .env; then
    db_url=$(grep "DATABASE_URL=" .env | cut -d= -f2)
    echo "   ✓ DATABASE_URL found"
    echo "     First 50 chars: ${db_url:0:50}..."
else
    echo "   ✗ DATABASE_URL NOT found in .env"
    echo "     Action: Add DATABASE_URL=postgresql://... to .env"
    exit 1
fi

# Check 3: Python dependencies
echo ""
echo "3. Checking Python dependencies..."

# Check if psycopg2 is installed
if python -c "import psycopg2" 2>/dev/null; then
    psycopg2_version=$(python -c "import psycopg2; print(psycopg2.__version__)")
    echo "   ✓ psycopg2 installed (version: $psycopg2_version)"
else
    echo "   ✗ psycopg2 NOT installed"
    echo "     Action: Run 'pip install -r requirements.txt'"
    exit 1
fi

# Check if python-dotenv is installed
if python -c "import dotenv" 2>/dev/null; then
    echo "   ✓ python-dotenv installed"
else
    echo "   ✗ python-dotenv NOT installed"
    echo "     Action: Run 'pip install -r requirements.txt'"
    exit 1
fi

# Check if Flask is installed
if python -c "import flask" 2>/dev/null; then
    flask_version=$(python -c "import flask; print(flask.__version__)")
    echo "   ✓ Flask installed (version: $flask_version)"
else
    echo "   ✗ Flask NOT installed"
    echo "     Action: Run 'pip install -r requirements.txt'"
    exit 1
fi

# Check 4: Try to connect to database
echo ""
echo "4. Testing database connection..."
python << 'EOF'
import os
from dotenv import load_dotenv
import psycopg2

load_dotenv()
DATABASE_URL = os.getenv('DATABASE_URL')

try:
    conn = psycopg2.connect(DATABASE_URL)
    print("   ✓ Database connection successful!")
    conn.close()
except psycopg2.OperationalError as e:
    print(f"   ✗ Connection failed: {str(e)}")
    print("     Action: Check your DATABASE_URL in .env file")
    exit(1)
except Exception as e:
    print(f"   ✗ Error: {str(e)}")
    exit(1)
EOF

if [ $? -ne 0 ]; then
    exit 1
fi

# All checks passed
echo ""
echo "╔══════════════════════════════════════════════════════════════╗"
echo "║            ✓ ALL CHECKS PASSED - READY TO START!             ║"
echo "╚══════════════════════════════════════════════════════════════╝"
echo ""
echo "Next steps:"
echo "  1. Run: python app.py"
echo "  2. Open: http://localhost:5000"
echo "  3. Register and start predicting!"
echo ""
