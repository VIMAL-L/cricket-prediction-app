# PostgreSQL Migration - Quick Reference

## 🚀 Quick Start (3 minutes)

```bash
# 1. Setup environment
cp .env.example .env

# 2. Edit .env - Add your Supabase PostgreSQL connection string
# DATABASE_URL=postgresql://postgres:password@db.supabase.co:5432/postgres

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run application
python app.py

# 5. Open browser
http://localhost:5000
```

## 🔧 What Changed

| Aspect | Before (SQLite) | After (PostgreSQL) |
|--------|-----------------|-------------------|
| Database Type | File-based (.db) | Supabase Cloud |
| Connection | `sqlite3.connect()` | `psycopg2.connect(DATABASE_URL)` |
| Boolean Fields | TEXT ('Yes'/'No') | BOOLEAN (true/false) |
| Configuration | None (hardcoded) | .env file (secure) |
| Placeholders | ? | %s |
| Last Insert ID | cursor.lastrowid | RETURNING clause |
| Production Ready | No | ✅ Yes |

## 📋 Setup Checklist

### Supabase Project Setup
- [ ] Create account at https://supabase.com
- [ ] Create new project
- [ ] Wait for database initialization (2-3 min)
- [ ] Go to Settings → Database → Connection String (URI)

### Local Configuration
- [ ] Copy .env.example to .env
- [ ] Paste connection string into .env
- [ ] Replace password in connection string
- [ ] Save .env file

### Application Setup
- [ ] Run `pip install -r requirements.txt`
- [ ] Run `python app.py`
- [ ] Check for connection errors in terminal
- [ ] Open http://localhost:5000

### Verification
- [ ] Register test user
- [ ] Check Supabase Editor → Tables (verify data created)
- [ ] Create match as admin
- [ ] Make prediction
- [ ] Everything working? ✅

## 🔑 Key Differences

### Code Examples

#### Database Connection
```python
# OLD (SQLite)
conn = sqlite3.connect('database.db')

# NEW (PostgreSQL)
conn = psycopg2.connect(os.getenv('DATABASE_URL'))
```

#### SQL Queries
```python
# OLD (SQLite)
cursor.execute('INSERT INTO users (username) VALUES (?)', (name,))

# NEW (PostgreSQL)
cursor.execute('INSERT INTO users (username) VALUES (%s)', (name,))
```

#### Boolean Fields
```python
# OLD (SQLite)
wicket = 'Yes'  # stored as text

# NEW (PostgreSQL)
wicket = True   # stored as boolean
# Convert in code: 'Yes' → True, 'No' → False
```

#### Exception Handling
```python
# OLD (SQLite)
except sqlite3.IntegrityError:

# NEW (PostgreSQL)
except psycopg2.IntegrityError:
    conn.rollback()
```

## 🐛 Troubleshooting

### Error: "DATABASE_URL not set"
```
❌ ValueError: DATABASE_URL environment variable not set
```
**Fix**: Create .env file and add DATABASE_URL

### Error: "could not connect to server"
```
❌ psycopg2.OperationalError: could not connect to server
```
**Causes**:
1. Wrong connection string
2. Password incorrect
3. IP not whitelisted

**Fix**:
1. Verify .env DATABASE_URL
2. Check Supabase Settings → Network (add your IP)
3. Test connection string from Supabase UI

### Error: "relation does not exist"
```
❌ psycopg2.ProgrammingError: relation "users" does not exist
```
**Fix**: Restart app - tables auto-create on first run

### Error: "password authentication failed"
```
❌ psycopg2.OperationalError: password authentication failed
```
**Fix**:
1. Go to Supabase Settings → Database
2. Reset password
3. Update .env with correct password

## 📚 Documentation

- **Setup Guide**: `SUPABASE_SETUP.md` (comprehensive)
- **Quick Start**: `QUICK_START.txt` (original)
- **Migration Info**: `MIGRATION_SUMMARY.md` (technical details)
- **Main Docs**: `README.md` (updated for v2.0)

## 🔒 Security Notes

1. **Never commit .env** - It's in .gitignore ✅
2. **Change admin password** - Default is admin/admin123
3. **Use strong DB password** - Supabase generates good ones
4. **Whitelist your IP** - In Supabase Network Settings
5. **Environment variables** - Use for all secrets in production

## 🌐 Deployment

### Heroku
```bash
# Set environment variable
heroku config:set DATABASE_URL=postgresql://...

# Deploy
git push heroku main
```

### Railway
1. Connect GitHub repo
2. Add `DATABASE_URL` environment variable
3. Deploy automatically

### Render
1. Connect GitHub repo
2. Add `DATABASE_URL` as secret
3. Deploy

## 📊 Database Monitoring

**Supabase Dashboard**:
- Project → Database Usage
- View storage, connections, performance
- Download backups
- Monitor queries

## ✨ New Features

✅ Cloud-ready infrastructure
✅ Secure environment configuration
✅ Better scalability
✅ Production-grade database
✅ Automatic backups
✅ Zero-downtime deployments enabled

## 🎯 What Stayed the Same

✅ All application logic identical
✅ All user features unchanged
✅ All HTML templates unchanged
✅ All CSS/JavaScript unchanged
✅ Same leaderboard/ranking system
✅ Same points calculation
✅ Same UI experience

## 📞 Support Resources

- **Supabase**: https://supabase.com/docs
- **psycopg2**: https://www.psycopg.org
- **PostgreSQL**: https://www.postgresql.org/docs
- **Flask**: https://flask.palletsprojects.com/

## ✅ Verify Installation

```bash
# Test database connection
python -c "
import os
from dotenv import load_dotenv
load_dotenv()
import psycopg2
conn = psycopg2.connect(os.getenv('DATABASE_URL'))
print('✅ Connected to PostgreSQL!')
conn.close()
"

# Run application
python app.py

# Should see:
# * Running on http://localhost:5000
```

## 🚀 Deploy to Production

1. Push code to GitHub
2. Connect to Heroku/Railway/Render
3. Add DATABASE_URL environment variable
4. Deploy
5. Done! Your app is live ☁️

---

**Version**: 2.0 - PostgreSQL Edition
**Status**: Production Ready ✅
**Database**: Supabase PostgreSQL
**Deployment**: Cloud-Ready 🎯
