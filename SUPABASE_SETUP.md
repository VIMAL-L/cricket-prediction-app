# Supabase PostgreSQL Setup Guide

This guide will help you migrate the Cricket Prediction application from SQLite to Supabase PostgreSQL.

## What's Changed

- **Database**: SQLite → Supabase PostgreSQL
- **Connection**: `psycopg2-binary` for PostgreSQL connections
- **Data Types**: TEXT (Yes/No) → BOOLEAN for wicket and boundary fields
- **Configuration**: Environment variables via `.env` file

## Step 1: Create a Supabase Project

1. Go to [https://supabase.com](https://supabase.com)
2. Click **"Start your project"** or sign in
3. Create a new project:
   - Project name: `cricket-prediction` (or your choice)
   - Database password: Create a strong password
   - Region: Select closest to you
4. Wait for the database to initialize (2-3 minutes)

## Step 2: Get Your Connection String

1. Go to your Supabase project dashboard
2. Click **Settings** (bottom left)
3. Click **Database**
4. Look for **Connection String** section
5. Select **URI** tab
6. Copy the connection string (looks like: `postgresql://postgres:[YOUR-PASSWORD]@db.supabase.co:5432/postgres`)

## Step 3: Configure Local Environment

1. In the project folder, create a `.env` file:
   ```bash
   cp .env.example .env
   ```

2. Open `.env` and paste your connection string:
   ```
   DATABASE_URL=postgresql://postgres:YourPasswordHere@db.supabase.co:5432/postgres
   ```

3. **Important**: Replace `YourPasswordHere` with the actual password you created

## Step 4: Update Dependencies

Install the new PostgreSQL dependency:

```bash
pip install -r requirements.txt
```

New packages:
- `psycopg2-binary==2.9.9` - PostgreSQL adapter for Python
- `python-dotenv==1.0.0` - Load environment variables from .env

## Step 5: Run the Application

```bash
python app.py
```

The application will:
1. Load the connection string from `.env`
2. Connect to Supabase PostgreSQL
3. Create tables if they don't exist
4. Start the Flask server

## Step 6: Test the Connection

1. Open browser to `http://localhost:5000`
2. Register a new user
3. Check Supabase dashboard → Editor → Tables to verify data was created

## Database Tables

The application creates these tables automatically:

### users
```sql
id (SERIAL PRIMARY KEY)
username (TEXT UNIQUE)
password (TEXT)
points (INTEGER DEFAULT 0)
```

### matches
```sql
id (SERIAL PRIMARY KEY)
team_a (TEXT)
team_b (TEXT)
total_overs (INTEGER)
status (TEXT DEFAULT 'active')
```

### predictions
```sql
id (SERIAL PRIMARY KEY)
user_id (INTEGER REFERENCES users(id))
match_id (INTEGER REFERENCES matches(id))
over_number (INTEGER)
runs_predicted (INTEGER)
wicket_predicted (BOOLEAN)
boundary_predicted (BOOLEAN)
points (INTEGER DEFAULT 0)
UNIQUE(user_id, match_id, over_number)
```

### actual_overs
```sql
id (SERIAL PRIMARY KEY)
match_id (INTEGER REFERENCES matches(id))
over_number (INTEGER)
runs (INTEGER)
wicket (BOOLEAN)
boundary (BOOLEAN)
UNIQUE(match_id, over_number)
```

## Important Changes from SQLite

### 1. Boolean Fields

**SQLite**: Used TEXT ('Yes'/'No')
```python
wicket = 'Yes'  # or 'No'
```

**PostgreSQL**: Uses BOOLEAN (True/False)
```python
wicket = True  # or False
```

The application automatically converts:
- Form input: 'Yes' → True, 'No' → False
- Database output: True → 'Yes', False → 'No' (for templates)

### 2. SQL Placeholders

**SQLite**:
```python
cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
```

**PostgreSQL**:
```python
cursor.execute('SELECT * FROM users WHERE id = %s', (user_id,))
```

### 3. Getting Last Insert ID

**SQLite**:
```python
match_id = cursor.lastrowid
```

**PostgreSQL**:
```python
cursor.execute('INSERT ... RETURNING id')
match_id = cursor.fetchone()[0]
```

## Environment Variables

The application requires `DATABASE_URL` to be set. If not found, it will raise:
```
ValueError: DATABASE_URL environment variable not set. Please add it to .env file.
```

### Optional Environment Variables

```env
# For development/production switching
FLASK_ENV=development
FLASK_DEBUG=True
```

## Troubleshooting

### Connection Error: "could not connect to server"

**Issue**: Connection string is incorrect or network access blocked

**Solution**:
1. Verify your DATABASE_URL in `.env`
2. Check if your IP is whitelisted in Supabase network settings
3. In Supabase Dashboard → Settings → Network → Add your IP

### Error: "relation does not exist"

**Issue**: Tables haven't been created yet

**Solution**:
1. Restart the application: `python app.py`
2. Tables will auto-create on startup
3. Check Supabase Editor to verify tables exist

### Error: "password authentication failed"

**Issue**: Wrong password in connection string

**Solution**:
1. Go to Supabase Dashboard → Settings → Database
2. Reset the database password
3. Update `.env` with correct password

### Error: "UNIQUE violation"

**Issue**: Trying to insert duplicate username/prediction

**Solution**: This is expected behavior. The app prevents duplicate predictions per over.

### Error: "IntegrityError" or "NOT NULL violation"

**Issue**: Missing required fields in form submission

**Solution**: Ensure all form fields are filled before submitting

## Migration from SQLite

If you have existing SQLite data and want to migrate:

### Export SQLite Data

```python
import sqlite3
import psycopg2

# Read from SQLite
sqlite_conn = sqlite3.connect('database.db')
sqlite_cursor = sqlite_conn.cursor()
sqlite_cursor.execute('SELECT * FROM users')
users = sqlite_cursor.fetchall()

# Write to PostgreSQL
pg_conn = psycopg2.connect(os.getenv('DATABASE_URL'))
pg_cursor = pg_conn.cursor()

for user in users:
    pg_cursor.execute(
        'INSERT INTO users (username, password, points) VALUES (%s, %s, %s)',
        user
    )

pg_conn.commit()
```

## Performance Tips

1. **Connection Pooling**: For production, use PgBouncer or similar
2. **Indexes**: Supabase creates indexes automatically on primary keys
3. **Query Optimization**: The app uses efficient queries with JOINs
4. **Caching**: Consider caching leaderboard for high traffic

## Security Best Practices

1. **Never commit .env file** - It's in .gitignore
2. **Use strong passwords** - Use generated passwords from Supabase
3. **IP Whitelisting** - Restrict access to your IP only
4. **Change admin password** - Update default admin/admin123 credentials
5. **Use environment variable for secrets** - Never hardcode passwords

## Production Deployment

For production deployment (e.g., Heroku, Railway, Render):

1. Set `DATABASE_URL` as environment variable in your hosting platform
2. Set `FLASK_ENV=production`
3. Use a production WSGI server:
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```

4. Create `Procfile`:
   ```
   web: gunicorn -w 4 -b 0.0.0.0:$PORT app:app
   ```

## Monitoring

Monitor your Supabase database:

1. **Supabase Dashboard** → **Database Usage**
   - Storage used
   - Connection count
   - Query analytics

2. **Check logs**:
   - `Supabase` → **Logs** → View queries and errors

3. **Performance insights**:
   - Monitor slow queries
   - Analyze connection patterns

## Backup and Recovery

Supabase automatically backs up your database. To restore:

1. Go to Supabase Dashboard → **Settings** → **Migration**
2. Download backup or restore from specific timestamp

For manual backups:
```bash
pg_dump $DATABASE_URL > backup.sql
```

To restore:
```bash
psql $DATABASE_URL < backup.sql
```

## Support

- **Supabase Docs**: https://supabase.com/docs
- **psycopg2 Documentation**: https://www.psycopg.org/
- **PostgreSQL Docs**: https://www.postgresql.org/docs/

## FAQ

### Q: Can I use Supabase free tier?
**A**: Yes! Free tier includes:
- 500MB database size
- 2GB bandwidth/month
- Good for development and testing

### Q: How do I change the database password?
**A**: In Supabase Dashboard → Settings → Database → Reset Password

### Q: What if Supabase goes down?
**A**: Supabase has 99.99% uptime SLA. Your data is safe and backed up.

### Q: Can I migrate back to SQLite?
**A**: Yes, the core logic remains the same. You'd just need to revert to the original app.py using sqlite3.

### Q: How many concurrent users can connect?
**A**: Default is 100 connections. Contact Supabase support to increase.

## Next Steps

1. ✅ Create Supabase project
2. ✅ Get connection string
3. ✅ Create .env file
4. ✅ Run `pip install -r requirements.txt`
5. ✅ Start application: `python app.py`
6. ✅ Test at http://localhost:5000

Enjoy your cloud-hosted cricket prediction game! 🏏☁️
