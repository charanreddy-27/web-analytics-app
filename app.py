from flask import Flask, render_template, request, jsonify, g
import sqlite3
import os
from datetime import datetime, timedelta
import uuid

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-in-production'

# Database configuration
DATABASE = 'analytics.db'

def get_db():
    """Get database connection"""
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
        db.row_factory = sqlite3.Row
    return db

@app.teardown_appcontext
def close_connection(exception):
    """Close database connection"""
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

def init_db():
    """Initialize the database with required tables"""
    with app.app_context():
        db = get_db()
        db.executescript('''
            CREATE TABLE IF NOT EXISTS page_views (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT NOT NULL,
                page TEXT NOT NULL,
                user_agent TEXT,
                ip_address TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            );
            
            CREATE TABLE IF NOT EXISTS sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT UNIQUE NOT NULL,
                start_time DATETIME DEFAULT CURRENT_TIMESTAMP,
                last_activity DATETIME DEFAULT CURRENT_TIMESTAMP,
                page_count INTEGER DEFAULT 1
            );
        ''')
        db.commit()

def track_page_view(page):
    """Track a page view for analytics"""
    try:
        # Get or create session ID
        session_id = request.cookies.get('analytics_session')
        if not session_id:
            session_id = str(uuid.uuid4())
        
        db = get_db()
        
        # Record page view
        db.execute('''
            INSERT INTO page_views (session_id, page, user_agent, ip_address)
            VALUES (?, ?, ?, ?)
        ''', (session_id, page, request.headers.get('User-Agent', ''), 
              request.remote_addr))
        
        # Update or create session
        existing_session = db.execute('''
            SELECT id, page_count FROM sessions WHERE session_id = ?
        ''', (session_id,)).fetchone()
        
        if existing_session:
            db.execute('''
                UPDATE sessions 
                SET last_activity = CURRENT_TIMESTAMP, page_count = page_count + 1
                WHERE session_id = ?
            ''', (session_id,))
        else:
            db.execute('''
                INSERT INTO sessions (session_id) VALUES (?)
            ''', (session_id,))
        
        db.commit()
        return session_id
    except Exception as e:
        print(f"Error tracking page view: {e}")
        return None

def get_analytics_data():
    """Get analytics data for dashboard"""
    db = get_db()
    
    # Total page views
    total_views = db.execute('SELECT COUNT(*) as count FROM page_views').fetchone()['count']
    
    # Bounce rate (sessions with only 1 page view)
    total_sessions = db.execute('SELECT COUNT(*) as count FROM sessions').fetchone()['count']
    bounce_sessions = db.execute('SELECT COUNT(*) as count FROM sessions WHERE page_count = 1').fetchone()['count']
    bounce_rate = (bounce_sessions / total_sessions * 100) if total_sessions > 0 else 0
    
    # Average session duration (simplified calculation)
    avg_duration = db.execute('''
        SELECT AVG(
            (julianday(last_activity) - julianday(start_time)) * 24 * 60
        ) as avg_minutes
        FROM sessions 
        WHERE page_count > 1
    ''').fetchone()['avg_minutes'] or 0
    
    # Most visited pages
    popular_pages = db.execute('''
        SELECT page, COUNT(*) as views 
        FROM page_views 
        GROUP BY page 
        ORDER BY views DESC 
        LIMIT 10
    ''').fetchall()
    
    return {
        'total_views': total_views,
        'bounce_rate': round(bounce_rate, 2),
        'avg_duration': round(avg_duration, 2),
        'popular_pages': [dict(page) for page in popular_pages]
    }

@app.route('/')
def home():
    """Home page"""
    session_id = track_page_view('Home')
    response = app.make_response(render_template('index.html'))
    if session_id:
        response.set_cookie('analytics_session', session_id, max_age=30*24*60*60)  # 30 days
    return response

@app.route('/about')
def about():
    """About page"""
    session_id = track_page_view('About')
    response = app.make_response(render_template('about.html'))
    if session_id:
        response.set_cookie('analytics_session', session_id, max_age=30*24*60*60)
    return response

@app.route('/services')
def services():
    """Services page"""
    session_id = track_page_view('Services')
    response = app.make_response(render_template('services.html'))
    if session_id:
        response.set_cookie('analytics_session', session_id, max_age=30*24*60*60)
    return response

@app.route('/contact')
def contact():
    """Contact page"""
    session_id = track_page_view('Contact')
    response = app.make_response(render_template('contact.html'))
    if session_id:
        response.set_cookie('analytics_session', session_id, max_age=30*24*60*60)
    return response

@app.route('/analytics')
def analytics():
    """Analytics dashboard"""
    session_id = track_page_view('Analytics')
    analytics_data = get_analytics_data()
    response = app.make_response(render_template('analytics.html', data=analytics_data))
    if session_id:
        response.set_cookie('analytics_session', session_id, max_age=30*24*60*60)
    return response

@app.route('/api/analytics')
def api_analytics():
    """API endpoint for analytics data"""
    return jsonify(get_analytics_data())

if __name__ == '__main__':
    # Initialize database on startup
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
