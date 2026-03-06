#!/bin/bash
# SUPABASE SETUP COMPLETE - INSTALLATION & SETUP GUIDE
# ======================================================
# Your Flask Cricket Prediction Web App is fully configured for Supabase PostgreSQL

# STEP 1: CREATE SUPABASE ACCOUNT AND PROJECT
# =============================================
# 1. Go to https://supabase.com
# 2. Sign up (or sign in)
# 3. Create a new project:
#    - Project Name: cricket-prediction (or your choice)
#    - Database Password: Create a strong password (save this!)
#    - Region: Select closest to you
# 4. Wait for database initialization (2-3 minutes)

# STEP 2: GET YOUR CONNECTION STRING
# ===================================
# 1. In Supabase Dashboard, go to: Project Settings > Database
# 2. Look for "Connection String"
# 3. Select "URI" tab
# 4. Copy the entire connection string
# 5. Format: postgresql://postgres:PASSWORD@db.REGION.supabase.co:5432/postgres
# 6. Replace PASSWORD with your actual database password

# STEP 3: SET UP LOCAL ENVIRONMENT
# =================================

# Option A: Manual Setup
# ----------------------
# 1. Navigate to project directory:
#    cd /path/to/game

# 2. Create .env file from template:
#    cp .env.example .env

# 3. Edit .env file with your text editor and add:
#    DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@db.REGION.supabase.co:5432/postgres
#
#    Example:
#    DATABASE_URL=postgresql://postgres:MySecurePassword123@db.xyz123.supabase.co:5432/postgres

# Option B: Using Command Line (Linux/Mac)
# -----------------------------------------
# cd /path/to/game
# cp .env.example .env
# echo 'DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@db.REGION.supabase.co:5432/postgres' >> .env

# Option C: Using Command Line (Windows PowerShell)
# --------------------------------------------------
# cd \path\to\game
# Copy-Item .env.example .env
# Add-Content -Path .env -Value "`nDATABASE_URL=postgresql://postgres:YOUR_PASSWORD@db.REGION.supabase.co:5432/postgres"

# STEP 4: VERIFY .env FILE
# =========================
# Your .env file should look like:

# ---- .env file contents ----
# # Supabase PostgreSQL Configuration
# DATABASE_URL=postgresql://postgres:MyPassword@db.xyz123.supabase.co:5432/postgres
# FLASK_ENV=development
# ---- end of file ----

# STEP 5: INSTALL DEPENDENCIES
# =============================
pip install -r requirements.txt

# Output should show:
# Successfully installed Flask==2.3.3 Werkzeug==2.3.7 psycopg2-binary==2.9.9 python-dotenv==1.0.0

# STEP 6: RUN THE APPLICATION
# ============================
python app.py

# Expected output:
# * Running on http://localhost:5000
# * Debug mode: on
# * Debugger is active!

# STEP 7: ACCESS THE APPLICATION
# ===============================
# Open your browser and go to:
# http://localhost:5000

# STEP 8: FIRST TIME SETUP
# =========================
# The application will:
# 1. Load DATABASE_URL from .env
# 2. Connect to Supabase PostgreSQL
# 3. Automatically create all 4 tables:
#    ✓ users
#    ✓ matches
#    ✓ predictions
#    ✓ actual_overs
# 4. Start the Flask server

# USAGE
# =====
# 1. Register a new user account
# 2. Login with your credentials
# 3. Create a match (admin: admin/admin123)
# 4. Make predictions
# 5. Check leaderboard

# ADMIN CREDENTIALS (CHANGE IN PRODUCTION!)
# ==========================================
# Username: admin
# Password: admin123

# TROUBLESHOOTING
# ===============

# Issue: "DATABASE_URL environment variable not set"
# Solution:
#   1. Make sure .env file exists in same directory as app.py
#   2. Make sure DATABASE_URL is in the .env file
#   3. Make sure there's no space after DATABASE_URL=
#   4. Restart the application

# Issue: "could not connect to server"
# Solution:
#   1. Check if DATABASE_URL value is correct
#   2. Verify password is correct (check Supabase settings)
#   3. Check if your IP is whitelisted in Supabase:
#      - Supabase Dashboard > Settings > Network > Add your IP

# Issue: "psycopg2 module not found"
# Solution:
#   Run: pip install -r requirements.txt

# Issue: "Port 5000 already in use"
# Solution:
#   Edit app.py last line, change port=5000 to port=5001
#   Then run: python app.py

# FEATURES
# ========
# ✅ User Registration & Login
# ✅ Match Creation (Admin)
# ✅ Cricket Over Predictions
# ✅ 30-Second Timer
# ✅ Points Calculation
# ✅ Leaderboard with Rankings
# ✅ Dashboard with Stats
# ✅ Over Result Entry (Admin)
# ✅ Automatic Points Distribution
# ✅ PostgreSQL Backend
# ✅ Secure Parameterized Queries
# ✅ Session-Based Authentication
# ✅ Error Handling & Rollback

# PROJECT FILES
# =============
# app.py ........................ Main Flask application (548 lines)
# requirements.txt ............. Python dependencies
# .env .......................... Environment variables (create from .env.example)
# .env.example .................. Template for .env
# README.md ..................... Full documentation
# SUPABASE_SETUP.md ............ Supabase setup guide
# QUICK_START.txt .............. Quick start instructions
#
# templates/ .................... HTML templates
#   ├── login.html
#   ├── register.html
#   ├── dashboard.html
#   ├── predict.html
#   ├── leaderboard.html
#   ├── admin_login.html
#   ├── admin_panel.html
#   ├── create_match.html
#   └── enter_over_result.html
#
# static/ ....................... Frontend assets
#   ├── style.css
#   ├── script.js
#   └── timer.js

# DEPLOYMENT (OPTIONAL)
# =====================
# When ready to deploy to cloud:
#
# Heroku:
#   1. Create Heroku account
#   2. Set DATABASE_URL config var
#   3. git push heroku main
#
# Railway:
#   1. Connect GitHub repo
#   2. Add DATABASE_URL environment variable
#   3. Deploy automatically
#
# Render:
#   1. Connect GitHub repo
#   2. Add DATABASE_URL secret
#   3. Deploy automatically

# DATABASE SCHEMA
# ===============
# All tables automatically created on first run:
#
# users:
#  - id SERIAL PRIMARY KEY
#  - username TEXT UNIQUE NOT NULL
#  - password TEXT NOT NULL
#  - points INTEGER DEFAULT 0
#
# matches:
#  - id SERIAL PRIMARY KEY
#  - team_a TEXT NOT NULL
#  - team_b TEXT NOT NULL
#  - total_overs INTEGER NOT NULL
#  - status TEXT DEFAULT 'active'
#
# predictions:
#  - id SERIAL PRIMARY KEY
#  - user_id INTEGER NOT NULL (FK: users.id)
#  - match_id INTEGER NOT NULL (FK: matches.id)
#  - over_number INTEGER NOT NULL
#  - runs_predicted INTEGER NOT NULL
#  - wicket_predicted BOOLEAN NOT NULL
#  - boundary_predicted BOOLEAN NOT NULL
#  - points INTEGER DEFAULT 0
#  - UNIQUE(user_id, match_id, over_number)
#
# actual_overs:
#  - id SERIAL PRIMARY KEY
#  - match_id INTEGER NOT NULL (FK: matches.id)
#  - over_number INTEGER NOT NULL
#  - runs INTEGER NOT NULL
#  - wicket BOOLEAN NOT NULL
#  - boundary BOOLEAN NOT NULL
#  - UNIQUE(match_id, over_number)

# POINTS SYSTEM
# =============
# Run Prediction:     ±1 accuracy = +10 points
# Wicket Correct:                   +25 points
# Wicket Wrong:                     -5 points
# Boundary Correct:                 +15 points
# Boundary Wrong:                   -5 points
#
# Maximum: +50 points per over (all correct)
# Minimum: -10 points per over (all wrong)

# SECURITY FEATURES
# =================
# ✅ SQL Injection Prevention (Parameterized Queries)
# ✅ Password Hashing (SHA-256)
# ✅ Session-Based Authentication
# ✅ Input Validation
# ✅ Transaction Rollback on Errors
# ✅ Foreign Key Constraints
# ✅ UNIQUE Constraints
# ✅ Environment-Based Configuration

# QUICK TEST FLOW
# ===============
# 1. Register: username=testuser, password=test123
# 2. Login with testuser/test123
# 3. Admin login: admin/admin123
# 4. Create match: India vs Australia (20 overs)
# 5. User: Make prediction for Over 1
# 6. Admin: Enter Over 1 results
# 7. User: Check dashboard to see points
# 8. View leaderboard

# SUPPORT
# =======
# Documentation:
#   - README.md: Full documentation
#   - SUPABASE_SETUP.md: Detailed Supabase setup
#   - POSTGRES_QUICK_REF.md: Quick reference
#   - QUICK_START.txt: Quick start guide

# ========================================
# READY TO GO! 🚀
# ========================================
# Your application is fully set up and ready to use!
# Follow the steps above to get started.
