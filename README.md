# Cricket Prediction Web Application

A full-stack web application where users predict cricket over outcomes and compete on a leaderboard. Built with Flask, PostgreSQL, HTML, CSS, and JavaScript.

**Database Options:**
- ✅ **Supabase PostgreSQL** (recommended for cloud deployment)
- 📦 **SQLite** (available in legacy branch)

## Features

### User Features
- **User Registration & Login**: Create account with secure password hashing
- **Match Selection**: Browse and select active matches
- **Over Predictions**: Predict runs, wickets, and boundaries for each over
- **Prediction Timer**: 30-second countdown timer before predictions close
- **Points System**: Earn points based on prediction accuracy
- **Dashboard**: View total points, previous predictions, and current rank
- **Leaderboard**: See rankings of all users

### Admin Features
- **Admin Login**: Secure admin authentication
- **Match Creation**: Create new cricket matches
- **Enter Over Results**: Input actual match results
- **Automatic Scoring**: System automatically calculates and awards points to users

### Points System
- **Run Prediction**: ±1 accuracy = +10 points
- **Wicket Prediction**: Correct = +25 points, Wrong = -5 points
- **Boundary Prediction**: Correct = +15 points, Wrong = -5 points

## Technology Stack

- **Backend**: Python Flask
- **Database**: Supabase PostgreSQL (psycopg2-binary)
- **Frontend**: HTML, CSS, JavaScript
- **Template Engine**: Jinja2
- **Environment**: python-dotenv

## Project Structure

```
cricket_prediction/
├── app.py                          # Main Flask application (PostgreSQL)
├── requirements.txt                # Python dependencies
├── .env.example                    # Environment variables template
├── .env                            # Environment variables (local use only)
├── .gitignore                      # Git ignore rules
├── README.md                       # This file
├── SUPABASE_SETUP.md              # Supabase PostgreSQL setup guide
├── templates/
│   ├── login.html                 # User login page
│   ├── register.html              # User registration page
│   ├── dashboard.html             # User dashboard
│   ├── predict.html               # Prediction form page
│   ├── leaderboard.html           # Leaderboard page
│   ├── admin_login.html           # Admin login page
│   ├── admin_panel.html           # Admin control panel
│   ├── create_match.html          # Create new match page
│   └── enter_over_result.html     # Enter over results page
└── static/
    ├── style.css                  # CSS styling
    ├── script.js                  # Main JavaScript functions
    └── timer.js                   # Timer functionality
```

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)
- Supabase account (free at https://supabase.com)

### Quick Start (with Supabase)

1. **Create Supabase Project** (2 minutes)
   - Go to https://supabase.com and create a free project
   - Get your PostgreSQL connection string from Project Settings

2. **Clone/Extract Project**
   ```bash
   cd cricket_prediction
   ```

3. **Setup Environment**
   ```bash
   cp .env.example .env
   ```
   - Edit `.env` and paste your Supabase connection string
   - Example: `DATABASE_URL=postgresql://postgres:password@db.supabase.co:5432/postgres`

4. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run Application**
   ```bash
   python app.py
   ```

6. **Access Application**
   ```
   http://localhost:5000
   ```

**For detailed Supabase setup instructions, see [SUPABASE_SETUP.md](SUPABASE_SETUP.md)**

## Usage

### User Workflow

1. **Register**
   - Go to Registration page
   - Create username and password
   - Click Register

2. **Login**
   - Enter your credentials
   - Click Login

3. **Select Match**
   - View available matches on dashboard
   - Click "Make Predictions"

4. **Make Predictions**
   - Select over number
   - Predict runs (0-36)
   - Select wicket prediction (Yes/No)
   - Select boundary prediction (Yes/No)
   - Timer starts - you have 30 seconds
   - Submit before timer expires

5. **Check Results**
   - Dashboard shows your predictions
   - Points awarded after admin enters results
   - View rank and total points

6. **View Leaderboard**
   - See rankings of all players
   - Check your position

### Admin Workflow

1. **Login to Admin Panel**
   - Go to Admin Login
   - Default credentials: `admin / admin123`
   - Click Login

2. **Create Match**
   - Click "Create New Match"
   - Enter Team A, Team B
   - Enter total overs
   - Submit

3. **Enter Over Results**
   - Select match from list
   - Click "Enter Over Result"
   - Enter over number, runs, wicket, boundary
   - Submit

4. **Points Calculation**
   - System automatically:
     - Fetches all predictions for that over
     - Calculates points based on predictions
     - Updates user total points
     - Saves points in database

## Database Schema

### users
- `id`: Serial primary key
- `username`: Unique username (text)
- `password`: Hashed password (text)
- `points`: Total accumulated points (integer, default 0)

### matches
- `id`: Serial primary key
- `team_a`: Team A name (text)
- `team_b`: Team B name (text)
- `total_overs`: Total overs in match (integer)
- `status`: Match status (text, default 'active')

### predictions
- `id`: Serial primary key
- `user_id`: Foreign key to users
- `match_id`: Foreign key to matches
- `over_number`: Over number (integer)
- `runs_predicted`: Predicted runs (integer)
- `wicket_predicted`: Wicket prediction (boolean: true/false)
- `boundary_predicted`: Boundary prediction (boolean: true/false)
- `points`: Points awarded (integer, calculated after results entered)
- **Unique constraint**: (user_id, match_id, over_number)

### actual_overs
- `id`: Serial primary key
- `match_id`: Foreign key to matches
- `over_number`: Over number (integer)
- `runs`: Actual runs (integer)
- `wicket`: Actual wicket (boolean: true/false)
- `boundary`: Actual boundary (boolean: true/false)
- **Unique constraint**: (match_id, over_number)

**Note**: Boolean fields use PostgreSQL BOOLEAN type. The application automatically converts:
- Form input: 'Yes' → true, 'No' → false
- Database output: true → 'Yes', false → 'No'

## Points Calculation Logic

```python
def calculate_points(predicted_runs, predicted_wicket, predicted_boundary,
                     actual_runs, actual_wicket, actual_boundary):
    points = 0

    # Run prediction: ±1 accuracy
    if abs(predicted_runs - actual_runs) <= 1:
        points += 10

    # Wicket prediction
    if predicted_wicket == actual_wicket:
        points += 25
    else:
        points -= 5

    # Boundary prediction
    if predicted_boundary == actual_boundary:
        points += 15
    else:
        points -= 5

    return points
```

## Key Features Explained

### Timer System
- 30-second countdown timer on prediction page
- Form auto-disables when timer expires
- Visual warning when time running out (10 seconds)

### Points System
- Each prediction can earn 0-50 points
- Negative points possible for wrong predictions
- Total points determine ranking

### Secure Authentication
- Passwords hashed using SHA-256
- Session-based user authentication
- Admin login with default credentials (changeable)

## Browser Support
- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Troubleshooting

### DATABASE_URL not set
**Error**: `ValueError: DATABASE_URL environment variable not set`

**Solution**:
1. Create `.env` file: `cp .env.example .env`
2. Add your Supabase connection string
3. Restart the application

### Cannot connect to Supabase
**Error**: `psycopg2.OperationalError: could not connect to server`

**Solution**:
1. Verify DATABASE_URL is correct in `.env`
2. Check IP whitelisting in Supabase: Settings → Network
3. Restart Flask app: `python app.py`

**See [SUPABASE_SETUP.md](SUPABASE_SETUP.md) for detailed troubleshooting**

### Port already in use
If port 5000 is already in use, modify `app.py`:
```python
app.run(debug=True, host='localhost', port=5001)
```

### Module not found errors
Ensure all dependencies are installed:
```bash
pip install -r requirements.txt
```

### UNIQUE violation error
This is expected when trying to submit duplicate predictions for the same over. The application prevents this.

## Security Notes

- Change admin password in production
- Use HTTPS in production
- Implement CSRF protection for production
- Use environment variables for sensitive data

## Default Admin Credentials
- **Username**: admin
- **Password**: admin123

**⚠️ Change these credentials in production!**

## Example Test Flow

1. Register as user: `testuser` / `password123`
2. Login with credentials
3. Admin login with `admin` / `admin123`
4. Create match: India vs Australia (20 overs)
5. User makes prediction for Over 1
6. Admin enters Over 1 result
7. Points awarded automatically
8. Check leaderboard

## Version
2.0 - Supabase PostgreSQL Edition
- Migrated from SQLite to PostgreSQL
- Cloud-ready deployment with Supabase
- Enhanced scalability and performance

## What's New in v2.0
✨ **Supabase PostgreSQL Backend** - Cloud database instead of local SQLite
✨ **Environment Configuration** - Secure DATABASE_URL via .env
✨ **Better Error Handling** - Improved exception handling for database operations
✨ **Production Ready** - Suitable for cloud deployments (Heroku, Railway, etc.)
✨ **Auto-schema** - Tables automatically created on startup

## About
This is a fully-featured cricket prediction game built with Flask and PostgreSQL.

**Original v1.0**: SQLite edition (available in repository history)
**Current v2.0**: Supabase PostgreSQL edition (recommended)

## License
Open Source

## Support
- **Supabase Setup**: See [SUPABASE_SETUP.md](SUPABASE_SETUP.md)
- **Supabase Docs**: https://supabase.com/docs
- **Flask Docs**: https://flask.palletsprojects.com/
- **PostgreSQL**: https://www.postgresql.org/docs/

## Quick Links
- 📚 [Supabase Setup Guide](SUPABASE_SETUP.md)
- 🚀 [Quick Start Guide](QUICK_START.txt)
- 💡 [Development Guide](.cursorrules)
