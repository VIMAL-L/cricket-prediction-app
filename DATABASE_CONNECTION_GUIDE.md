# PostgreSQL Database Connection Guide

## Current Status

Your Flask Cricket Prediction application is configured to use **Supabase PostgreSQL**. This guide helps you fix any connection errors.

---

## Quick Setup (3 Steps)

### Step 1: Get Your Connection String from Supabase

1. Go to [supabase.com](https://supabase.com)
2. Sign in to your account
3. Select your project
4. Click **Settings** → **Database**
5. Copy the Connection String (URI format)
   - Format: `postgresql://postgres:PASSWORD@db.xxxxx.supabase.co:5432/postgres`

### Step 2: Update Your .env File

The connection string should look like:
```
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@db.fuamqjrrpdestjjmdmbc.supabase.co:5432/postgres
```

**Replace the following:**
- `YOUR_PASSWORD` with your actual Supabase database password

**Important:** If your password contains special characters, URL-encode them:
- `@` becomes `%40`
- `!` becomes `%21`
- `#` becomes `%23`
- `$` becomes `%24`
- `%` becomes `%25`
- `&` becomes `%26`

**Example with URL-encoded password:**
```
DATABASE_URL=postgresql://postgres:Vimal%402032002@db.fuamqjrrpdestjjmdmbc.supabase.co:5432/postgres
```

### Step 3: Install Dependencies and Run

```bash
# Install dependencies (if not already installed)
pip install -r requirements.txt

# Run the application
python app.py
```

---

## Troubleshooting Connection Errors

### Error: "DATABASE_URL environment variable not set"

**Cause:** The `.env` file is missing or DATABASE_URL is not defined.

**Fix:**
1. Create a `.env` file in your project directory
2. Add your connection string: `DATABASE_URL=postgresql://postgres:PASSWORD@db.supabase.co:5432/postgres`
3. Save the file
4. Run `python app.py` again

### Error: "FATAL: password authentication failed"

**Cause:** The password in your connection string is incorrect.

**Fix:**
1. Go to Supabase → Settings → Database
2. Copy the correct connection string
3. Verify the password is correct (check if it contains special characters)
4. If your password has special characters, URL-encode them
5. Update your `.env` file
6. Restart the application

### Error: "could not translate host name to address"

**Cause:** The hostname in your connection string is incorrect or network unreachable.

**Fix:**
1. Verify the host: `db.fuamqjrrpdestjjmdmbc.supabase.co`
2. Check your internet connection
3. Ensure Supabase website is accessible
4. Copy the connection string again from Supabase dashboard

### Error: "timeout expired"

**Cause:** Connection is timing out (network blocked or database is overloaded).

**Fix:**
1. Check your internet connection
2. Try a different network (e.g., corporate firewall might block 5432)
3. Use the pooler connection (port 6543) instead:
   ```
   DATABASE_URL=postgresql://postgres:PASSWORD@db.pooler.supabase.co:6543/postgres
   ```
4. Wait a few moments and try again

### Error: "could not connect to server"

**Cause:** Supabase project might be paused or offline.

**Fix:**
1. Go to Supabase dashboard
2. Check if your project is active (green status)
3. If paused, click to resume it
4. Wait 30 seconds for it to start
5. Try connecting again

---

## Understanding Connection String Format

```
postgresql://postgres:PASSWORD@db.fuamqjrrpdestjjmdmbc.supabase.co:5432/postgres
          ↑        ↑         ↑                              ↑    ↑
       Protocol  User     Password                       Host   Port
```

**Protocol:** `postgresql://` (standard PostgreSQL)
**User:** `postgres` (default Supabase user)
**Password:** Your database password
**Host:** Your Supabase database host
**Port:** `5432` (default) or `6543` (pooler connection)

---

## Password URL Encoding Reference

Common special characters that need encoding:

| Character | Code |
|-----------|------|
| `@` | %40 |
| `#` | %23 |
| `$` | %24 |
| `%` | %25 |
| `&` | %26 |
| `!` | %21 |
| `*` | %2A |
| `(` | %28 |
| `)` | %29 |
| `+` | %2B |
| `=` | %3D |
| `:` | %3A |
| `;` | %3B |
| `/` | %2F |
| `?` | %3F |
| `[` | %5B |
| `]` | %5D |

**Example:** If password is `Vimal@2032002`
- URL-encoded becomes: `Vimal%402032002`
- Full connection string: `postgresql://postgres:Vimal%402032002@db.supabase.co:5432/postgres`

---

## Verifying Your Setup

### Test 1: Check .env File Exists

```bash
# On Windows
dir .env

# On macOS/Linux
ls -la .env
```

You should see the file listed.

### Test 2: Verify DATABASE_URL Format

```bash
# On Windows PowerShell
Get-Content .env

# On macOS/Linux bash
cat .env
```

You should see:
```
DATABASE_URL=postgresql://postgres:...
FLASK_ENV=development
```

### Test 3: Check Dependencies

```bash
pip list | grep -E "psycopg2|python-dotenv|Flask"
```

You should see:
- `Flask` (2.3.3 or later)
- `psycopg2-binary` (2.9.9 or later)
- `python-dotenv` (1.0.0 or later)

---

## Direct Supabase Connection Test

If you want to test the connection directly without the Flask app:

```bash
python -c "import psycopg2; conn = psycopg2.connect('postgresql://postgres:PASSWORD@db.supabase.co:5432/postgres'); print('✓ Connection successful!'); conn.close()"
```

Replace `PASSWORD` with your actual password.

---

## Connection String Options

Supabase offers two connection methods:

### Option 1: Direct Connection (Default)
```
postgresql://postgres:PASSWORD@db.fuamqjrrpdestjjmdmbc.supabase.co:5432/postgres
```
- Better for scripts and applications
- Direct database connection
- Port: 5432

### Option 2: Connection Pooler
```
postgresql://postgres:PASSWORD@db.pooler.supabase.co:6543/postgres
```
- Better for high-traffic applications
- Uses PgBouncer for connection pooling
- Port: 6543
- Use this if you get timeout errors

---

## Need Help?

If you're still having issues:

1. **Check the error message** - Run `python app.py` and note the exact error
2. **Verify your Supabase project** - Make sure it's active and not paused
3. **Test the connection** - Use the direct connection test above
4. **Check credentials** - Copy connection string exactly from Supabase dashboard
5. **Review this guide** - Look for your specific error in the "Troubleshooting" section

---

## Next Steps

Once your connection is working:

1. You'll see: "✓ Database initialization successful!"
2. The app will start on `http://localhost:5000`
3. You can register and start using the application

Happy coding! 🚀
