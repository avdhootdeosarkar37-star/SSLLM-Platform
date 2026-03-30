from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from flask_cors import CORS
import sqlite3
import os
from datetime import datetime

app = Flask(__name__, 
            template_folder='../frontend/templates',
            static_folder='../frontend/static')
app.secret_key = 'ssllm-secret-key-2024-change-in-production'
CORS(app)

# Database path - create data directory if it doesn't exist
DB_DIR = os.path.join(os.path.dirname(__file__), '../data')
DB_PATH = os.path.join(DB_DIR, 'database.db')

# Ensure data directory exists
os.makedirs(DB_DIR, exist_ok=True)

def get_db():
    """Get database connection"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize database tables and create default users"""
    conn = get_db()
    cursor = conn.cursor()
    
    # Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            department TEXT NOT NULL,
            year INTEGER DEFAULT 1,
            semester INTEGER DEFAULT 1,
            role TEXT DEFAULT 'student',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Skills table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS skills (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            department TEXT NOT NULL
        )
    ''')
    
    # User skills progress
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_skills (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            skill_id INTEGER NOT NULL,
            status TEXT DEFAULT 'pending',
            FOREIGN KEY (user_id) REFERENCES users(id),
            FOREIGN KEY (skill_id) REFERENCES skills(id)
        )
    ''')
    
    # Projects table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            required_skills TEXT,
            department TEXT NOT NULL
        )
    ''')
    
    # User projects progress
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            project_id INTEGER NOT NULL,
            status TEXT DEFAULT 'pending',
            FOREIGN KEY (user_id) REFERENCES users(id),
            FOREIGN KEY (project_id) REFERENCES projects(id)
        )
    ''')
    
    # Lectures table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS lectures (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            instructor TEXT,
            date TEXT,
            department TEXT NOT NULL
        )
    ''')
    
    # User lectures attendance
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_lectures (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            lecture_id INTEGER NOT NULL,
            attended BOOLEAN DEFAULT 0,
            FOREIGN KEY (user_id) REFERENCES users(id),
            FOREIGN KEY (lecture_id) REFERENCES lectures(id)
        )
    ''')
    
    # User tasks progress
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            task_id TEXT NOT NULL,
            completed BOOLEAN DEFAULT 0,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    ''')
    
    # User coding stats
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_coding_stats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            problems_solved INTEGER DEFAULT 0,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    ''')
    
    conn.commit()
    
    # Insert default users if they don't exist
    insert_default_users(cursor)
    
    # Insert other sample data
    insert_sample_data(cursor)
    
    conn.commit()
    conn.close()
    print("=" * 50)
    print("Database initialized successfully!")
    print("Default users created:")
    print("  - Student: rahul_patil / pass123")
    print("  - Student: priya_sharma / pass123")  
    print("  - Admin: admin / admin123")
    print("=" * 50)

def insert_default_users(cursor):
    """Insert default users if they don't exist"""
    
    # Check and insert rahul_patil
    cursor.execute('SELECT * FROM users WHERE username = "rahul_patil"')
    if not cursor.fetchone():
        cursor.execute('''
            INSERT INTO users (username, password, department, year, semester, role)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', ('rahul_patil', 'pass123', 'IT', 1, 1, 'student'))
        print("✓ Created user: rahul_patil")
    
    # Check and insert priya_sharma
    cursor.execute('SELECT * FROM users WHERE username = "priya_sharma"')
    if not cursor.fetchone():
        cursor.execute('''
            INSERT INTO users (username, password, department, year, semester, role)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', ('priya_sharma', 'pass123', 'CSE', 2, 3, 'student'))
        print("✓ Created user: priya_sharma")
    
    # Check and insert admin
    cursor.execute('SELECT * FROM users WHERE username = "admin"')
    if not cursor.fetchone():
        cursor.execute('''
            INSERT INTO users (username, password, department, year, semester, role)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', ('admin', 'admin123', 'Admin', 1, 1, 'admin'))
        print("✓ Created user: admin")

def insert_sample_data(cursor):
    """Insert sample data for testing"""
    
    # Insert skills
    skills_data = [
        ('Python Programming', 'programming', 'IT'),
        ('JavaScript', 'programming', 'IT'),
        ('React.js', 'frontend', 'IT'),
        ('Data Structures', 'algorithms', 'CSE'),
        ('Machine Learning', 'ai', 'CSE'),
        ('Business Analytics', 'analytics', 'HR'),
        ('SQL Databases', 'database', 'IT'),
        ('Node.js', 'backend', 'IT'),
    ]
    
    for skill in skills_data:
        cursor.execute('SELECT * FROM skills WHERE name = ?', (skill[0],))
        if not cursor.fetchone():
            cursor.execute('INSERT INTO skills (name, category, department) VALUES (?, ?, ?)', skill)
    
    # Insert projects
    projects_data = [
        ('E-Commerce Dashboard', 'Build a responsive dashboard with charts', 'React, JavaScript', 'IT'),
        ('AI Chatbot', 'Create a smart chatbot using Python', 'Python, NLP', 'CSE'),
        ('Market Analysis Tool', 'Analyze sales data and create visualizations', 'Python, Pandas', 'HR'),
        ('Portfolio Website', 'Create a professional portfolio', 'HTML, CSS, JS', 'IT'),
    ]
    
    for project in projects_data:
        cursor.execute('SELECT * FROM projects WHERE title = ?', (project[0],))
        if not cursor.fetchone():
            cursor.execute('INSERT INTO projects (title, description, required_skills, department) VALUES (?, ?, ?, ?)', project)
    
    # Insert lectures
    lectures_data = [
        ('Advanced Python Programming', 'Dr. Smith', '2025-01-15 10:00', 'IT'),
        ('React Hooks Deep Dive', 'Prof. Johnson', '2025-01-18 14:00', 'IT'),
        ('Neural Networks Fundamentals', 'Dr. Lee', '2025-01-20 11:00', 'CSE'),
        ('Business Strategy', 'Prof. Williams', '2025-01-22 09:00', 'HR'),
    ]
    
    for lecture in lectures_data:
        cursor.execute('SELECT * FROM lectures WHERE title = ?', (lecture[0],))
        if not cursor.fetchone():
            cursor.execute('INSERT INTO lectures (title, instructor, date, department) VALUES (?, ?, ?, ?)', lecture)

# Routes
@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        conn = get_db()
        user = conn.execute('SELECT * FROM users WHERE username = ? AND password = ?', 
                           (username, password)).fetchone()
        conn.close()
        
        if user:
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['role'] = user['role']
            session['year'] = user['year']
            session['semester'] = user['semester']
            session['department'] = user['department']
            return redirect(url_for('dashboard'))
        
        return render_template('login.html', error='Invalid credentials. Try: rahul_patil / pass123')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        department = request.form['department']
        year = int(request.form.get('year', 1))
        semester = int(request.form.get('semester', 1))
        
        conn = get_db()
        try:
            conn.execute('INSERT INTO users (username, password, department, year, semester) VALUES (?, ?, ?, ?, ?)',
                        (username, password, department, year, semester))
            conn.commit()
            
            user = conn.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
            conn.close()
            
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['role'] = user['role']
            session['year'] = user['year']
            session['semester'] = user['semester']
            session['department'] = user['department']
            
            return redirect(url_for('dashboard'))
        except sqlite3.IntegrityError:
            conn.close()
            return render_template('register.html', error='Username already exists')
    
    return render_template('register.html')

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    user = {
        'id': session['user_id'],
        'username': session['username'],
        'department': session.get('department', 'IT'),
        'year': session.get('year', 1),
        'semester': session.get('semester', 1)
    }
    return render_template('dashboard.html', user=user)

@app.route('/guidance')
def guidance():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('guidance.html')

@app.route('/resources')
def resources():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('resources.html')

@app.route('/ai-tutor')
def ai_tutor():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('ai_tutor.html')

@app.route('/timetable')
def timetable():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    user = {
        'id': session['user_id'],
        'username': session['username'],
        'department': session.get('department', 'IT'),
        'year': session.get('year', 1),
        'semester': session.get('semester', 1)
    }
    return render_template('timetable.html', user=user)

@app.route('/competitions')
def competitions():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    user = {
        'id': session['user_id'],
        'username': session['username'],
        'department': session.get('department', 'IT'),
        'year': session.get('year', 1),
        'semester': session.get('semester', 1)
    }
    return render_template('competitions.html', user=user)

@app.route('/internships')
def internships():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('internships.html')

@app.route('/aptitude')
def aptitude():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('aptitude.html')

@app.route('/backlogs')
def backlogs():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('backlogs.html')

@app.route('/sports')
def sports():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('sports.html')

@app.route('/admin')
def admin():
    if 'user_id' not in session or session.get('role') != 'admin':
        return redirect(url_for('dashboard'))
    
    conn = get_db()
    users = conn.execute('SELECT * FROM users WHERE role = "student"').fetchall()
    conn.close()
    
    return render_template('admin.html', users=users)

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

# API Routes
@app.route('/api/progress')
def get_progress():
    if 'user_id' not in session:
        return jsonify({'error': 'Unauthorized'}), 401
    
    user_id = session['user_id']
    completion = get_user_completion(user_id)
    return jsonify({'overall': completion})

@app.route('/api/internships')
def api_internships():
    if 'user_id' not in session:
        return jsonify({'error': 'Unauthorized'}), 401
    
    skills_param = request.args.get('skills', '').lower()
    user_skills = [s.strip() for s in skills_param.split(',') if s.strip()]
    
    all_internships = [
        {
            "id": 1,
            "title": "Frontend Developer Intern",
            "company": "TechNova Solutions",
            "location": "Remote",
            "stipend": "₹15,000/month",
            "required_skills": ["html", "css", "javascript", "react"],
            "url": "#"
        },
        {
            "id": 2,
            "title": "Data Science Trainee",
            "company": "DataCorp Analytics",
            "location": "Bangalore",
            "stipend": "₹20,000/month",
            "required_skills": ["python", "machine learning", "data science", "sql"],
            "url": "#"
        },
        {
            "id": 3,
            "title": "UI/UX Design Intern",
            "company": "Creative Minds Studio",
            "location": "Mumbai",
            "stipend": "₹12,000/month",
            "required_skills": ["figma", "ui/ux", "wireframing", "css", "html"],
            "url": "#"
        },
        {
            "id": 4,
            "title": "Backend Engineering Intern",
            "company": "CloudSys",
            "location": "Pune",
            "stipend": "₹18,000/month",
            "required_skills": ["node.js", "python", "java", "sql", "api"],
            "url": "#"
        },
        {
            "id": 5,
            "title": "HR Analytics Intern",
            "company": "PeopleTech HR",
            "location": "Delhi",
            "stipend": "₹10,000/month",
            "required_skills": ["hr", "analytics", "business", "excel"],
            "url": "#"
        }
    ]
    
    if not user_skills:
        return jsonify(all_internships)
        
    recommended = []
    for intern in all_internships:
        match = False
        for req in intern['required_skills']:
            if any(req in us or us in req for us in user_skills):
                match = True
                break
        if match:
            recommended.append(intern)
            
    return jsonify(recommended)

@app.route('/api/toggle_task/<task_id>', methods=['POST'])
def toggle_task(task_id):
    if 'user_id' not in session:
        return jsonify({'error': 'Unauthorized'}), 401
    
    conn = get_db()
    existing = conn.execute('SELECT * FROM user_tasks WHERE user_id = ? AND task_id = ?',
                           (session['user_id'], task_id)).fetchone()
    
    if existing:
        new_status = 0 if existing['completed'] else 1
        conn.execute('UPDATE user_tasks SET completed = ? WHERE id = ?',
                    (new_status, existing['id']))
    else:
        conn.execute('INSERT INTO user_tasks (user_id, task_id, completed) VALUES (?, ?, 1)',
                    (session['user_id'], task_id))
    
    conn.commit()
    conn.close()
    
    return jsonify({'success': True})

@app.route('/api/get_tasks')
def get_tasks():
    if 'user_id' not in session:
        return jsonify({'error': 'Unauthorized'}), 401
    
    conn = get_db()
    tasks = conn.execute('SELECT task_id, completed FROM user_tasks WHERE user_id = ?',
                        (session['user_id'],)).fetchall()
    conn.close()
    
    return jsonify([{'task_id': t['task_id'], 'completed': bool(t['completed'])} for t in tasks])

@app.route('/api/competitions')
def api_competitions():
    if 'user_id' not in session:
        return jsonify({'error': 'Unauthorized'}), 401
    
    skills_param = request.args.get('skills', '').lower()
    user_skills = [s.strip() for s in skills_param.split(',') if s.strip()]
    
    all_competitions = [
        {
            "id": 1,
            "title": "National Web Dev Hackathon",
            "type": "External",
            "level": "National",
            "description": "Build a responsive web app addressing climate change.",
            "required_skills": ["html", "css", "javascript", "react", "js"],
            "date": "2026-05-15",
            "url": "#"
        },
        {
            "id": 2,
            "title": "College CodeFest",
            "type": "Internal",
            "level": "College",
            "description": "Annual college programming competition.",
            "required_skills": ["python", "c", "c++", "java", "dsa"],
            "date": "2026-04-20",
            "url": "#"
        },
        {
            "id": 3,
            "title": "AI Innovation Challenge",
            "type": "External",
            "level": "Global",
            "description": "Create an innovative AI solution for healthcare.",
            "required_skills": ["python", "machine learning", "ai", "data science"],
            "date": "2026-06-10",
            "url": "#"
        },
        {
            "id": 4,
            "title": "Department UI/UX Contest",
            "type": "Internal",
            "level": "College",
            "description": "Design an intuitive interface for the new student portal.",
            "required_skills": ["html", "css", "figma", "ui", "ux", "design"],
            "date": "2026-04-05",
            "url": "#"
        },
        {
            "id": 5,
            "title": "HR Analytics Datathon",
            "type": "External",
            "level": "National",
            "description": "Analyze HR datasets to predict employee retention.",
            "required_skills": ["python", "sql", "analytics", "business", "hr"],
            "date": "2026-05-25",
            "url": "#"
        }
    ]
    
    if not user_skills:
        return jsonify(all_competitions)
        
    recommended = []
    for comp in all_competitions:
        match = False
        for req in comp['required_skills']:
            if any(req in user_skill or user_skill in req for user_skill in user_skills):
                match = True
                break
        if match:
            recommended.append(comp)
            
    return jsonify(recommended)

@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.json
    message = data.get('message', '')
    response = get_ai_response(message, session.get('semester', 1))
    return jsonify({'response': response})

@app.route('/api/all_users')
def all_users():
    if 'user_id' not in session or session.get('role') != 'admin':
        return jsonify({'error': 'Unauthorized'}), 401
    
    conn = get_db()
    users = conn.execute('SELECT id, username, department, year, semester FROM users WHERE role = "student"').fetchall()
    conn.close()
    
    result = []
    for user in users:
        completion = get_user_completion(user['id'])
        result.append({
            'id': user['id'],
            'username': user['username'],
            'department': user['department'],
            'completion': completion
        })
    
    return jsonify(result)

def get_user_completion(user_id):
    """Calculate user completion percentage"""
    conn = get_db()
    tasks = conn.execute('SELECT COUNT(*) as completed FROM user_tasks WHERE user_id = ? AND completed = 1',
                        (user_id,)).fetchone()
    conn.close()
    
    total_tasks = 30  # Approximate total tasks
    return min(100, int((tasks['completed'] / total_tasks) * 100)) if total_tasks > 0 else 0

def get_ai_response(message, semester=1):
    """Generate AI response based on user message"""
    msg = message.lower()
    
    if 'first year' in msg or '1st year' in msg:
        return "🎓 First Year Guide:\n\n• Focus on Programming Fundamentals (C/Python)\n• Master Mathematics and Logical Thinking\n• Build Communication Skills\n• Start solving 2 coding problems daily\n• Create accounts on HackerRank, LeetCode\n\nRemember: First year builds your foundation!"
    
    if 'dsa' in msg or 'data structure' in msg:
        return "📊 Data Structures & Algorithms Roadmap:\n\nPhase 1: Arrays, Strings, Linked Lists\nPhase 2: Stacks, Queues, Trees, Graphs\nPhase 3: Dynamic Programming, Advanced Algorithms\n\n🎯 Target: 100 problems in Year 1, 300 in Year 2, 500+ by Year 3\n\nResources: LeetCode, GeeksforGeeks, CodeWithHarry"
    
    if 'project' in msg:
        return "🛠️ Project Building Guide:\n\nBeginner: Calculator, To-Do App, Portfolio\nIntermediate: E-commerce site, Blog platform\nAdvanced: Full-stack app, AI/ML project\n\n💡 Tip: Start small, add features gradually. Quality over quantity!"
    
    if 'placement' in msg or 'job' in msg:
        return "💼 Placement Preparation Timeline:\n\nYear 1-2: Build DSA fundamentals\nYear 2-3: Projects + Core subjects\nYear 3-4: Mock interviews + Resume\n\nKey Areas: DSA (40%), Core Subjects (25%), Projects (20%), Communication (15%)"
    
    if 'semester' in msg:
        return f"📚 Semester {semester} Focus:\n\n• Complete all semester tasks\n• Practice coding daily\n• Build mini projects\n• Participate in hackathons\n• Network with seniors\n\nCheck 'Semester Guidance' for detailed roadmap!"
    
    return f"🤖 I'm your AI Mentor! Ask me about:\n• First Year Guide\n• DSA Roadmap\n• Projects\n• Placements\n• Semester {semester} Tips\n\nWhat would you like to know?"

# Initialize database when app starts
if __name__ == '__main__':
    print("\n" + "=" * 60)
    print("🔧 Initializing SSLLM Platform...")
    print("=" * 60)
    
    # Initialize database
    init_db()
    
    print("\n" + "=" * 60)
    print("🚀 SSLLM Platform - Engineering Guidance System")
    print("=" * 60)
    print(f"📁 Database location: {DB_PATH}")
    print(f"🌐 Server running at: http://localhost:5000")
    print("\n🔑 Login Credentials:")
    print("   👨‍🎓 Student 1: rahul_patil / pass123")
    print("   👩‍🎓 Student 2: priya_sharma / pass123")
    print("   👨‍💼 Admin: admin / admin123")
    print("=" * 60)
    print("Press Ctrl+C to stop the server\n")
    
    app.run(debug=True, port=5000)