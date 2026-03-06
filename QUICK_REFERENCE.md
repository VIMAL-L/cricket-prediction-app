# ⚡ Quick Reference Card

## Your Connection String Format

```
postgresql://postgres:[PASSWORD]@db.fuamqjrrpdestjjmdmbc.supabase.co:5432/postgres
```

**Replace `[PASSWORD]` with your actual Supabase database password**

---

## URL Encoding Quick Reference

| Symbol | URL Code | Example |
|--------|----------|---------|
| `@` | `%40` | `pass@word` → `pass%40word` |
| `#` | `%23` | `pass#word` → `pass%23word` |
| `$` | `%24` | `pass$word` → `pass%24word` |
| `:` | `%3A` | `pass:word` → `pass%3Aword` |
| `/` | `%2F` | `pass/word` → `pass%2Fword` |

---

## Setup Checklist

- [ ] Copy `.env.example` to `.env`
- [ ] Add Supabase password (URL-encode if special chars)
- [ ] Run: `pip install -r requirements.txt`
- [ ] Run: `python app.py`
- [ ] Open: `http://localhost:5000`

---

## Connection String Examples

**Simple Password:**
```
DATABASE_URL=postgresql://postgres:mypassword@db.fuamqjrrpdestjjmdmbc.supabase.co:5432/postgres
```

**Password with @ symbol:**
```
DATABASE_URL=postgresql://postgres:Vimal%402032002@db.fuamqjrrpdestjjmdmbc.supabase.co:5432/postgres
```

**Using Pooler (if direct times out):**
```
DATABASE_URL=postgresql://postgres:mypassword@db.pooler.supabase.co:6543/postgres
```

---

## If Connection Fails

| Error | Fix |
|-------|-----|
| "DATABASE_URL not set" | Add DATABASE_URL to .env |
| "password authentication failed" | Check password is correct |
| "timeout expired" | Use pooler: `.pooler.supabase.co:6543` |
| "could not translate host" | Check internet connection |
| "could not connect to server" | Check if Supabase project is active |

---

## Key Commands

```bash
# Verify everything is working
verify_setup.bat              # Windows
bash verify_setup.sh          # macOS/Linux

# Start the app
python app.py

# Install dependencies
pip install -r requirements.txt

# Test connection directly
python -c "import psycopg2; psycopg2.connect('YOUR_DATABASE_URL'); print('✓ OK')"
```

---

## File Locations

| File | Purpose |
|------|---------|
| `.env` | Your configuration (PRIVATE - never share) |
| `app.py` | Main Flask application |
| `DATABASE_CONNECTION_GUIDE.md` | Detailed troubleshooting |
| `STARTUP_GUIDE.md` | Complete setup guide |
| `verify_setup.bat` | Windows verification script |
| `verify_setup.sh` | Unix verification script |

---

## Expected Startup Output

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

## Admin Login

**Username:** `admin`
**Password:** `admin123`

---

## Database URL Structure

```
postgresql://postgres:PASSWORD@HOST:PORT/DATABASE
├─ Protocol: postgresql://
├─ User: postgres
├─ Password: [YOUR PASSWORD]
├─ Host: db.fuamqjrrpdestjjmdmbc.supabase.co
├─ Port: 5432 (or 6543 for pooler)
└─ Database: postgres
```

---

## Common Special Characters - URL Encoding

```
@ = %40      ! = %21      # = %23      $ = %24
% = %25      & = %26      ( = %28      ) = %29
* = %2A      + = %2B      = = %3D      : = %3A
; = %3B      / = %2F      ? = %3F      [ = %5B
] = %5D      _ = (no encode)  - = (no encode)
```

---

## Application Features

✅ User Registration & Login
✅ Make Cricket Predictions
✅ Real-time Points Calculation
✅ Leaderboard Rankings
✅ Admin Panel
✅ 30-second Over Timer
✅ Secure Authentication
✅ Cloud Database (Supabase PostgreSQL)

---

## Port Mapping

| Service | Port | URL |
|---------|------|-----|
| Flask App | 5000 | http://localhost:5000 |
| PostgreSQL (Direct) | 5432 | - |
| PostgreSQL (Pooler) | 6543 | - |

---

## Documentation Files

1. **SETUP_SUMMARY.md** ← Current file summary
2. **STARTUP_GUIDE.md** ← Complete startup instructions
3. **DATABASE_CONNECTION_GUIDE.md** ← Troubleshooting & detailed guide
4. **.env.example** ← Configuration template

---

## Troubleshooting Flowchart

```
App won't start?
  ├─ Check .env exists
  │  └─ No? Copy .env.example to .env
  ├─ Check DATABASE_URL in .env
  │  └─ Empty? Add connection string
  ├─ Check dependencies installed
  │  └─ No? Run: pip install -r requirements.txt
  └─ Test connection directly
     └─ Fails? Check password and special characters
```

---

## Next Steps

1. **Configure .env** with your Supabase credentials
2. **Run verify_setup** to check everything
3. **Start app** with `python app.py`
4. **Register** and start using the application!

---

**Questions? See STARTUP_GUIDE.md or DATABASE_CONNECTION_GUIDE.md** 📚
