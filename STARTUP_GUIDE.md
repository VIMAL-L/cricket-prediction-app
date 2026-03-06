# 🚀 Flask Cricket Prediction App - Startup Guide

## Overview

Your Flask application is fully configured to use **Supabase PostgreSQL** with enhanced error handling and connection validation.

---

## Prerequisites

- Python 3.7+ installed
- Supabase account with a PostgreSQL project
- Internet connection to access Supabase

---

## Step 1: Get Your Supabase Connection String

1. Visit [supabase.com](https://supabase.com)
2. Sign in or create an account
3. Create a new project (or select existing)
4. Click **Settings** → **Database**
5. Find **Connection string** section
6. Click **URI** tab to get the connection string
7. Copy the full connection string

**Format you'll see:**
```
postgresql://postgres:[YOUR-PASSWORD]@db.fuamqjrrpdestjjmdmbc.supabase.co:5432/postgres
```

---

## Step 2: Create .env File

### Option A: Using .env.example (Recommended)

```bash
# Copy the template
cp .env.example .env

# Edit .env with your favorite text editor
# Replace [YOUR-PASSWORD] with your actual Supabase password
```

### Option B: Manual Creation

1. Create a file named `.env` in your project directory
2. Add this line (replace PASSWORD with your actual password):
   ```
   DATABASE_URL=postgresql://postgres:PASSWORD@db.fuamqjrrpdestjjmdmbc.supabase.co:5432/postgres
   ```
3. Save the file

### Important: URL-Encode Special Characters

If your password contains special characters, you **MUST** URL-encode them:

**Example:**
- Password: `Vimal@2032002`
- URL-encoded: `Vimal%402032002` (@ = %40)
- Full string: `postgresql://postgres:Vimal%402032002@db.supabase.co:5432/postgres`

---

## Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- Flask (web framework)
- psycopg2-binary (PostgreSQL driver)
- python-dotenv (environment variable loader)
- Werkzeug (dependencies)

---

## Step 4: Verify Setup (Optional but Recommended)

### Windows:
```bash
verify_setup.bat
```

### macOS/Linux:
```bash
bash verify_setup.sh
```

This will check:
- .env file exists
- DATABASE_URL is defined
- All dependencies installed
- Database connection works

---

## Step 5: Start the Application

```bash
python app.py
```

### Expected Output:

```
======================================================================
Attempting to connect to PostgreSQL database...
======================================================================
✓ Connection successful!

Creating database tables...
✓ users table created/verified
✓ matches table created/verified
✓ predictions table created/verified
✓ actual_overs table created/verified

======================================================================
✓ Database initialization successful!
======================================================================

 * Running on http://localhost:5000
 * Debug mode: on
```

---

## Step 6: Access the Application

1. Open your web browser
2. Go to: `http://localhost:5000`
3. You'll see the login page
4. Click **Register** to create an account
5. Start making cricket predictions!

---

## What Happens on Startup

1. **Load Environment Variables** - app.py reads your .env file
2. **Validate DATABASE_URL** - ensures it's set and not empty
3. **Connect to PostgreSQL** - uses psycopg2 to connect to Supabase
4. **Create Tables** - auto-creates 4 tables if they don't exist:
   - `users` - stores user accounts
   - `matches` - cricket matches
   - `predictions` - user predictions per over
   - `actual_overs` - actual match results
5. **Start Flask Server** - web app accessible at localhost:5000

---

## Troubleshooting

### "DATABASE_URL environment variable not set"
- **Problem:** .env file missing or DATABASE_URL not defined
- **Fix:** See Database Connection Guide

### "FATAL: password authentication failed"
- **Problem:** Wrong password in connection string
- **Fix:**
  1. Make sure password is correctly copied
  2. Check if special characters are URL-encoded
  3. Update .env and restart

### "could not translate host name to address"
- **Problem:** Wrong hostname or network issue
- **Fix:**
  1. Verify hostname from Supabase
  2. Check internet connection
  3. Try using pooler connection (port 6543)

### "connect to server: Connection timed out"
- **Problem:** Connection timeout (firewall or network issue)
- **Fix:**
  1. Check internet connection
  2. Try pooler connection: `.pooler.supabase.co:6543`
  3. Check firewalls

### Application won't import modules
- **Problem:** Dependencies not installed
- **Fix:** Run `pip install -r requirements.txt`

For detailed troubleshooting, see: **DATABASE_CONNECTION_GUIDE.md**

---

## Key Files

| File | Purpose |
|------|---------|
| `app.py` | Main Flask application (620 lines) |
| `.env` | Your local configuration (created by you) |
| `.env.example` | Template for .env file |
| `requirements.txt` | Python dependencies |
| `DATABASE_CONNECTION_GUIDE.md` | Detailed troubleshooting guide |
| `verify_setup.bat` | Windows setup verification script |
| `verify_setup.sh` | Unix/Linux setup verification script |

---

## Features

✅ User Registration & Login
✅ Cricket Match Predictions
✅ Real-time Points Calculation
✅ Leaderboard Rankings
✅ Admin Panel (create matches, enter results)
✅ PostgreSQL Backend
✅ Cloud-hosted Database (Supabase)
✅ 30-second Over Timer
✅ Secure Password Hashing
✅ Session Management

---

## Admin Access

**Username:** admin
**Password:** admin123

(Change these in production!)

---

## Development Tips

- **Debug Mode:** Enabled by default (`debug=True`)
- **Auto-reload:** Code changes automatically restart the server
- **Hot Reloading:** Templates and static files refresh without restart
- **Console Debugging:** Print statements appear in terminal

---

## Next Steps

1. ✅ Setup complete
2. ✅ App running on localhost:5000
3. Register your account
4. Join an active match
5. Make predictions for each over
6. Check leaderboard
7. Admin: Create matches and enter results

---

## Need Help?

1. **Check DATABASE_CONNECTION_GUIDE.md** - Detailed troubleshooting
2. **Review your .env file** - Make sure DATABASE_URL is correct
3. **Run verify_setup.bat/sh** - Check all dependencies
4. **Look at console output** - Error messages help identify issues

---

## Security Notes

🔒 **Production Deployment:**
- Change admin credentials
- Use strong database passwords
- Set `debug=False` in production
- Use environment-based configuration
- Keep `.env` file private (never commit to git)

---

**Happy Predicting! 🏏** 🎉
