from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from datetime import datetime, timedelta
import psycopg2
from psycopg2.extras import RealDictCursor
import hashlib
import os
from functools import wraps
from dotenv import load_dotenv
import sys

load_dotenv()

app = Flask(__name__)
app.secret_key = 'cricket_prediction_secret_key_2024'

DATABASE_URL = os.getenv('DATABASE_URL')

if not DATABASE_URL:
    print("\n" + "="*70)
    print("ERROR: DATABASE_URL environment variable not set!")
    print("="*70)
    print("\nPlease create a .env file with the DATABASE_URL variable.")
    print("\nFormat: DATABASE_URL=postgresql://postgres:PASSWORD@host:port/database")
    print("\nExample (with URL-encoded password):")
    print("DATABASE_URL=postgresql://postgres:password@db.supabase.co:5432/postgres")
    print("\nSteps to fix:")
    print("1. Create a file named '.env' in your project directory")
    print("2. Add your Supabase PostgreSQL connection string")
    print("3. Ensure special characters in password are URL-encoded (e.g., @ = %40)")
    print("4. Run: python app.py")
    print("="*70)
    sys.exit(1)

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def init_db():
    try:
        print("\n" + "="*70)
        print("Attempting to connect to PostgreSQL database...")
        print("="*70)

        conn = psycopg2.connect(DATABASE_URL)
        cursor = conn.cursor()

        print("✓ Connection successful!")
        print("\nCreating database tables...")

        cursor.execute('''CREATE TABLE IF NOT EXISTS users
                         (id SERIAL PRIMARY KEY,
                          username TEXT UNIQUE NOT NULL,
                          password TEXT NOT NULL,
                          points INTEGER DEFAULT 0)''')
        print("✓ users table created/verified")

        cursor.execute('''CREATE TABLE IF NOT EXISTS matches
                         (id SERIAL PRIMARY KEY,
                          team_a TEXT NOT NULL,
                          team_b TEXT NOT NULL,
                          total_overs INTEGER NOT NULL,
                          status TEXT DEFAULT 'active')''')
        print("✓ matches table created/verified")

        cursor.execute('''CREATE TABLE IF NOT EXISTS predictions
                         (id SERIAL PRIMARY KEY,
                          user_id INTEGER NOT NULL REFERENCES users(id),
                          match_id INTEGER NOT NULL REFERENCES matches(id),
                          over_number INTEGER NOT NULL,
                          runs_predicted INTEGER NOT NULL,
                          wicket_predicted BOOLEAN NOT NULL,
                          boundary_predicted BOOLEAN NOT NULL,
                          points INTEGER DEFAULT 0,
                          UNIQUE(user_id, match_id, over_number))''')
        print("✓ predictions table created/verified")

        cursor.execute('''CREATE TABLE IF NOT EXISTS actual_overs
                         (id SERIAL PRIMARY KEY,
                          match_id INTEGER NOT NULL REFERENCES matches(id),
                          over_number INTEGER NOT NULL,
                          runs INTEGER NOT NULL,
                          wicket BOOLEAN NOT NULL,
                          boundary BOOLEAN NOT NULL,
                          UNIQUE(match_id, over_number))''')
        print("✓ actual_overs table created/verified")

        conn.commit()
        cursor.close()
        conn.close()

        print("\n" + "="*70)
        print("✓ Database initialization successful!")
        print("="*70 + "\n")

    except psycopg2.OperationalError as e:
        print("\n" + "="*70)
        print("ERROR: Failed to connect to PostgreSQL database!")
        print("="*70)
        print(f"\nConnection Error: {str(e)}")
        print("\nTroubleshooting steps:")
        print("1. Verify your DATABASE_URL is correct in .env file")
        print("2. Check that special characters are URL-encoded (@ = %40)")
        print("3. Ensure your Supabase project is running")
        print("4. Check your internet connection")
        print("5. Verify the connection string format:")
        print("   postgresql://postgres:PASSWORD@host:port/database")
        print("\nYour current DATABASE_URL (first 50 chars):")
        print(f"   {DATABASE_URL[:50]}...")
        print("="*70)
        sys.exit(1)

    except psycopg2.DatabaseError as e:
        print("\n" + "="*70)
        print("ERROR: Database error during table creation!")
        print("="*70)
        print(f"\nDatabase Error: {str(e)}")
        print("\nThis might indicate:")
        print("1. Insufficient permissions in the database")
        print("2. Schema conflicts or corruption")
        print("3. Connection was dropped during operation")
        print("="*70)
        sys.exit(1)

    except Exception as e:
        print("\n" + "="*70)
        print("ERROR: Unexpected error during database initialization!")
        print("="*70)
        print(f"\nError: {str(e)}")
        print(f"Error Type: {type(e).__name__}")
        print("="*70)
        sys.exit(1)

def get_db_connection():
    try:
        conn = psycopg2.connect(DATABASE_URL)
        return conn
    except psycopg2.OperationalError as e:
        print(f"Database connection error: {str(e)}")
        raise

def dict_from_row(cursor, row):
    """Convert cursor result row to dictionary"""
    if row is None:
        return None
    cursor_desc = cursor.description
    return dict(zip([col[0] for col in cursor_desc], row))

def rows_from_results(cursor, results):
    """Convert cursor results to list of dictionaries"""
    cursor_desc = cursor.description
    column_names = [col[0] for col in cursor_desc]
    return [dict(zip(column_names, row)) for row in results]

def calculate_points(predicted_runs, predicted_wicket, predicted_boundary, actual_runs, actual_wicket, actual_boundary):
    points = 0

    if abs(predicted_runs - actual_runs) <= 1:
        points += 10

    if predicted_wicket == actual_wicket:
        points += 25
    else:
        points -= 5

    if predicted_boundary == actual_boundary:
        points += 15
    else:
        points -= 5

    return points

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def admin_login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'admin_id' not in session:
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')

        if not username or not password or not confirm_password:
            return render_template('register.html', error='All fields are required')

        if password != confirm_password:
            return render_template('register.html', error='Passwords do not match')

        if len(password) < 6:
            return render_template('register.html', error='Password must be at least 6 characters')

        conn = get_db_connection()
        cursor = conn.cursor()

        try:
            hashed_password = hash_password(password)
            cursor.execute('INSERT INTO users (username, password) VALUES (%s, %s)',
                         (username, hashed_password))
            conn.commit()
            cursor.close()
            conn.close()
            return redirect(url_for('login'))
        except psycopg2.IntegrityError:
            conn.rollback()
            cursor.close()
            conn.close()
            return render_template('register.html', error='Username already exists')
        except Exception as e:
            conn.rollback()
            cursor.close()
            conn.close()
            return render_template('register.html', error='An error occurred. Please try again.')

    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        conn = get_db_connection()
        cursor = conn.cursor()

        try:
            cursor.execute('SELECT * FROM users WHERE username = %s', (username,))
            user_row = cursor.fetchone()
            user = dict_from_row(cursor, user_row) if user_row else None
            cursor.close()
            conn.close()

            if user and user['password'] == hash_password(password):
                session['user_id'] = user['id']
                session['username'] = user['username']
                return redirect(url_for('dashboard'))
            else:
                return render_template('login.html', error='Invalid username or password')
        except Exception as e:
            cursor.close()
            conn.close()
            return render_template('login.html', error='An error occurred. Please try again.')

    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute('SELECT * FROM users WHERE id = %s', (session['user_id'],))
        user_row = cursor.fetchone()
        user = dict_from_row(cursor, user_row) if user_row else None

        cursor.execute('''SELECT p.*, m.team_a, m.team_b, a.runs, a.wicket, a.boundary
                         FROM predictions p
                         JOIN matches m ON p.match_id = m.id
                         LEFT JOIN actual_overs a ON p.match_id = a.match_id AND p.over_number = a.over_number
                         WHERE p.user_id = %s
                         ORDER BY p.match_id DESC, p.over_number DESC''',
                      (session['user_id'],))
        predictions_rows = cursor.fetchall()
        predictions = rows_from_results(cursor, predictions_rows)

        # Convert boolean to Yes/No for template display
        for pred in predictions:
            pred['wicket'] = 'Yes' if pred['wicket'] else 'No' if pred['wicket'] is not None else None
            pred['boundary'] = 'Yes' if pred['boundary'] else 'No' if pred['boundary'] is not None else None
            pred['wicket_predicted'] = 'Yes' if pred['wicket_predicted'] else 'No'
            pred['boundary_predicted'] = 'Yes' if pred['boundary_predicted'] else 'No'

        cursor.execute('SELECT * FROM matches WHERE status = %s', ('active',))
        matches_rows = cursor.fetchall()
        matches = rows_from_results(cursor, matches_rows)

        cursor.close()
        conn.close()

        user_rank = get_user_rank(session['user_id'])

        return render_template('dashboard.html',
                             user=user,
                             predictions=predictions,
                             matches=matches,
                             rank=user_rank)
    except Exception as e:
        cursor.close()
        conn.close()
        return render_template('dashboard.html', error='An error occurred while loading dashboard.')

@app.route('/predict/<int:match_id>', methods=['GET', 'POST'])
@login_required
def predict(match_id):
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute('SELECT * FROM matches WHERE id = %s', (match_id,))
        match_row = cursor.fetchone()
        match = dict_from_row(cursor, match_row) if match_row else None

        if not match:
            cursor.close()
            conn.close()
            return redirect(url_for('dashboard'))

        if request.method == 'POST':
            over_number = request.form.get('over_number', type=int)
            runs_predicted = request.form.get('runs_predicted', type=int)
            wicket_predicted = request.form.get('wicket_predicted')
            boundary_predicted = request.form.get('boundary_predicted')

            if not all([over_number, runs_predicted is not None, wicket_predicted, boundary_predicted]):
                cursor.close()
                conn.close()
                return jsonify({'success': False, 'message': 'All fields are required'}), 400

            if runs_predicted < 0 or runs_predicted > 36:
                cursor.close()
                conn.close()
                return jsonify({'success': False, 'message': 'Invalid runs prediction'}), 400

            if wicket_predicted not in ['Yes', 'No'] or boundary_predicted not in ['Yes', 'No']:
                cursor.close()
                conn.close()
                return jsonify({'success': False, 'message': 'Invalid wicket or boundary prediction'}), 400

            # Convert Yes/No to boolean
            wicket_predicted_bool = wicket_predicted == 'Yes'
            boundary_predicted_bool = boundary_predicted == 'Yes'

            try:
                cursor.execute('''INSERT INTO predictions
                                 (user_id, match_id, over_number, runs_predicted, wicket_predicted, boundary_predicted)
                                 VALUES (%s, %s, %s, %s, %s, %s)''',
                              (session['user_id'], match_id, over_number, runs_predicted, wicket_predicted_bool, boundary_predicted_bool))
                conn.commit()
                cursor.close()
                conn.close()
                return jsonify({'success': True, 'message': 'Prediction submitted successfully'})
            except psycopg2.IntegrityError:
                conn.rollback()
                cursor.close()
                conn.close()
                return jsonify({'success': False, 'message': 'You have already predicted for this over'}), 400

        cursor.execute('''SELECT * FROM predictions
                         WHERE user_id = %s AND match_id = %s''',
                      (session['user_id'], match_id))
        predictions_rows = cursor.fetchall()
        predictions = rows_from_results(cursor, predictions_rows)

        # Convert boolean to Yes/No for template display
        for pred in predictions:
            pred['wicket_predicted'] = 'Yes' if pred['wicket_predicted'] else 'No'
            pred['boundary_predicted'] = 'Yes' if pred['boundary_predicted'] else 'No'

        cursor.execute('''SELECT * FROM actual_overs
                         WHERE match_id = %s''',
                      (match_id,))
        actual_overs_rows = cursor.fetchall()
        actual_overs = rows_from_results(cursor, actual_overs_rows)

        # Convert boolean to Yes/No for template display
        for over in actual_overs:
            over['wicket'] = 'Yes' if over['wicket'] else 'No'
            over['boundary'] = 'Yes' if over['boundary'] else 'No'

        cursor.close()
        conn.close()

        return render_template('predict.html',
                             match=match,
                             predictions=predictions,
                             actual_overs=actual_overs)
    except Exception as e:
        cursor.close()
        conn.close()
        return render_template('predict.html', error='An error occurred.')

@app.route('/leaderboard')
@login_required
def leaderboard():
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute('''SELECT u.id, u.username, u.points,
                         ROW_NUMBER() OVER (ORDER BY u.points DESC) as rank
                         FROM users u
                         ORDER BY u.points DESC''')
        leaderboard_rows = cursor.fetchall()
        leaderboard_data = rows_from_results(cursor, leaderboard_rows)

        cursor.close()
        conn.close()

        user_rank = get_user_rank(session['user_id'])

        return render_template('leaderboard.html', leaderboard=leaderboard_data, user_rank=user_rank)
    except Exception as e:
        cursor.close()
        conn.close()
        return render_template('leaderboard.html', error='An error occurred while loading leaderboard.')

def get_user_rank(user_id):
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute('''SELECT COUNT(*) + 1 as rank FROM users
                         WHERE points > (SELECT points FROM users WHERE id = %s)''',
                      (user_id,))
        result_row = cursor.fetchone()
        result = dict_from_row(cursor, result_row) if result_row else {'rank': 1}
        cursor.close()
        conn.close()
        return result['rank']
    except Exception as e:
        cursor.close()
        conn.close()
        return 1

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        if username == 'admin' and password == 'admin123':
            session['admin_id'] = 'admin'
            return redirect(url_for('admin_panel'))
        else:
            return render_template('admin_login.html', error='Invalid credentials')

    return render_template('admin_login.html')

@app.route('/admin/logout')
def admin_logout():
    session.pop('admin_id', None)
    return redirect(url_for('admin_login'))

@app.route('/admin/panel')
@admin_login_required
def admin_panel():
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute('SELECT * FROM matches ORDER BY id DESC')
        matches_rows = cursor.fetchall()
        matches = rows_from_results(cursor, matches_rows)

        cursor.close()
        conn.close()

        return render_template('admin_panel.html', matches=matches)
    except Exception as e:
        cursor.close()
        conn.close()
        return render_template('admin_panel.html', error='An error occurred.')

@app.route('/admin/create-match', methods=['GET', 'POST'])
@admin_login_required
def create_match():
    if request.method == 'POST':
        team_a = request.form.get('team_a')
        team_b = request.form.get('team_b')
        total_overs = request.form.get('total_overs', type=int)

        if not team_a or not team_b or not total_overs or total_overs <= 0:
            return render_template('create_match.html', error='All fields are required and overs must be positive')

        conn = get_db_connection()
        cursor = conn.cursor()

        try:
            cursor.execute('INSERT INTO matches (team_a, team_b, total_overs) VALUES (%s, %s, %s) RETURNING id',
                          (team_a, team_b, total_overs))
            match_id = cursor.fetchone()[0]
            conn.commit()
            cursor.close()
            conn.close()

            return redirect(url_for('enter_over_result', match_id=match_id))
        except Exception as e:
            conn.rollback()
            cursor.close()
            conn.close()
            return render_template('create_match.html', error='An error occurred while creating match.')

    return render_template('create_match.html')

@app.route('/admin/enter-over-result/<int:match_id>', methods=['GET', 'POST'])
@admin_login_required
def enter_over_result(match_id):
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute('SELECT * FROM matches WHERE id = %s', (match_id,))
        match_row = cursor.fetchone()
        match = dict_from_row(cursor, match_row) if match_row else None

        if not match:
            cursor.close()
            conn.close()
            return redirect(url_for('admin_panel'))

        if request.method == 'POST':
            over_number = request.form.get('over_number', type=int)
            runs = request.form.get('runs', type=int)
            wicket = request.form.get('wicket')
            boundary = request.form.get('boundary')

            if not all([over_number, runs is not None, wicket, boundary]):
                return render_template('enter_over_result.html', match=match, error='All fields are required')

            if over_number < 1 or over_number > match['total_overs']:
                return render_template('enter_over_result.html', match=match, error=f'Over must be between 1 and {match["total_overs"]}')

            if runs < 0 or runs > 36:
                return render_template('enter_over_result.html', match=match, error='Runs must be between 0 and 36')

            if wicket not in ['Yes', 'No'] or boundary not in ['Yes', 'No']:
                return render_template('enter_over_result.html', match=match, error='Invalid wicket or boundary value')

            # Convert Yes/No to boolean
            wicket_bool = wicket == 'Yes'
            boundary_bool = boundary == 'Yes'

            try:
                cursor.execute('''INSERT INTO actual_overs (match_id, over_number, runs, wicket, boundary)
                                 VALUES (%s, %s, %s, %s, %s)''',
                              (match_id, over_number, runs, wicket_bool, boundary_bool))
                conn.commit()

                cursor.execute('''SELECT * FROM predictions
                                 WHERE match_id = %s AND over_number = %s''',
                              (match_id, over_number))
                predictions_rows = cursor.fetchall()
                predictions = rows_from_results(cursor, predictions_rows)

                prediction_count = 0
                for pred in predictions:
                    points = calculate_points(
                        pred['runs_predicted'],
                        pred['wicket_predicted'],
                        pred['boundary_predicted'],
                        runs,
                        wicket_bool,
                        boundary_bool
                    )

                    cursor.execute('''UPDATE predictions SET points = %s WHERE id = %s''',
                                 (points, pred['id']))

                    cursor.execute('''UPDATE users SET points = points + %s WHERE id = %s''',
                                 (points, pred['user_id']))
                    prediction_count += 1

                conn.commit()
                cursor.close()
                conn.close()

                return render_template('enter_over_result.html', match=match,
                                     success=f'Over {over_number} result saved. {prediction_count} predictions scored.')
            except psycopg2.IntegrityError:
                conn.rollback()
                cursor.close()
                conn.close()
                return render_template('enter_over_result.html', match=match,
                                     error=f'Over {over_number} already exists for this match')
            except Exception as e:
                conn.rollback()
                cursor.close()
                conn.close()
                return render_template('enter_over_result.html', match=match,
                                     error='An error occurred while saving over result.')

        cursor.close()
        conn.close()
        return render_template('enter_over_result.html', match=match)

    except Exception as e:
        cursor.close()
        conn.close()
        return redirect(url_for('admin_panel'))

init_db()
@app.errorhandler(404)
def not_found(error):
    return redirect(url_for('login'))

if __name__ == '__main__':
    

    # Get port from environment variable (Render sets this)
    # Default to 5000 for local development
    port = int(os.getenv('PORT', 5000))

    # Get debug mode from environment variable
    # Set to False in production (FLASK_ENV=production on Render)
    debug_mode = os.getenv('FLASK_ENV') == 'development'

    # For production on Render:
    # - host='0.0.0.0' accepts connections from all interfaces
    # - port is from environment variable
    # - debug=False for security
    app.run(debug=debug_mode, host='0.0.0.0', port=port)
