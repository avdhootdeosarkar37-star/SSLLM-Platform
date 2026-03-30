import csv
import sqlite3
import os
import json

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, '../data/database.db')
EXPORT_DIR = os.path.join(BASE_DIR, '../data/n8n_exports')

os.makedirs(EXPORT_DIR, exist_ok=True)

# 1. Users Registration Data
def export_users():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    users = conn.execute("SELECT * FROM users").fetchall()
    
    with open(os.path.join(EXPORT_DIR, '1_users.csv'), 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Name', 'Email', 'Department', 'Semester', 'Skills', 'Interests'])
        for u in users:
            # We don't have email/skills/interests in DB natively, so generating them
            name = u['username']
            email = f"{name}@student.ssllm.in"
            dept = u['department']
            sem = u['semester']
            skills = "Python, Communication" if dept == "IT" else "Business, Communication"
            interests = "Coding, Sports"
            writer.writerow([name, email, dept, sem, skills, interests])
    conn.close()

# 2. Timetable
def export_timetable():
    with open(os.path.join(EXPORT_DIR, '2_timetable.csv'), 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Email', 'Subjects', 'College_timing', 'Study_hours'])
        writer.writerow(['rahul_patil@student.ssllm.in', 'DSA, Python, OS', '10:00 AM - 4:00 PM', '4'])
        writer.writerow(['priya_sharma@student.ssllm.in', 'AI, Machine Learning', '09:00 AM - 2:00 PM', '5'])

# 3. Internships
def export_internships():
    all_internships = [
        {"title": "Frontend Developer Intern", "company": "TechNova Solutions", "location": "Remote", "stipend": "15,000/month", "required_skills": "html, css, javascript, react", "url": "#"},
        {"title": "Data Science Trainee", "company": "DataCorp Analytics", "location": "Bangalore", "stipend": "20,000/month", "required_skills": "python, machine learning, data science, sql", "url": "#"},
        {"title": "UI/UX Design Intern", "company": "Creative Minds Studio", "location": "Mumbai", "stipend": "12,000/month", "required_skills": "figma, ui/ux, wireframing, css, html", "url": "#"},
        {"title": "Backend Engineering Intern", "company": "CloudSys", "location": "Pune", "stipend": "18,000/month", "required_skills": "node.js, python, java, sql, api", "url": "#"},
        {"title": "HR Analytics Intern", "company": "PeopleTech HR", "location": "Delhi", "stipend": "10,000/month", "required_skills": "hr, analytics, business, excel", "url": "#"}
    ]
    with open(os.path.join(EXPORT_DIR, '3_internships.csv'), 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Role', 'Skills_required', 'Company_name', 'Apply_link'])
        for i in all_internships:
            writer.writerow([i['title'], i['required_skills'], i['company'], i['url']])

# 4. Competitions
def export_competitions():
    all_competitions = [
        {"title": "National Web Dev Hackathon", "type": "External", "level": "National", "required_skills": "html, css, javascript, react, js", "url": "#"},
        {"title": "College CodeFest", "type": "Internal", "level": "College", "required_skills": "python, c, c++, java, dsa", "url": "#"},
        {"title": "AI Innovation Challenge", "type": "External", "level": "Global", "required_skills": "python, machine learning, ai, data science", "url": "#"},
    ]
    with open(os.path.join(EXPORT_DIR, '4_competitions.csv'), 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Competition_name', 'Type', 'Required_skills', 'College_platform', 'Link'])
        for c in all_competitions:
            writer.writerow([c['title'], c['type'], c['required_skills'], c['level'], c['url']])

# 5. Aptitude
def export_aptitude():
    with open(os.path.join(EXPORT_DIR, '5_aptitude.csv'), 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Level', 'Questions_links'])
        writer.writerow(['Beginner', 'https://example.com/aptitude/basic'])
        writer.writerow(['Intermediate', 'https://example.com/aptitude/medium'])
        writer.writerow(['Advanced', 'https://example.com/aptitude/hard'])

# 6. Backlog
def export_backlogs():
    with open(os.path.join(EXPORT_DIR, '6_backlogs.csv'), 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Subject', 'PYQ_links', 'Important_topics'])
        writer.writerow(['Engineering Mathematics', 'https://example.com/math-pyq', 'Calculus, Matrices, Differential Equations'])
        writer.writerow(['Data Structures', 'https://example.com/dsa-pyq', 'Trees, Graphs, DP'])
        writer.writerow(['Operating Systems', 'https://example.com/os-pyq', 'Deadlocks, Process Scheduling'])

# 7. Sports
def export_sports():
    with open(os.path.join(EXPORT_DIR, '7_sports.csv'), 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Sport_name', 'Competition', 'Location', 'Company'])
        writer.writerow(['Cricket', 'State Level Championship', 'Mumbai', 'Western Railways (Sports Quota)'])
        writer.writerow(['Badminton', 'Inter-University Games', 'Pune', 'TATA Steel (Sports Quota)'])
        writer.writerow(['Football', 'National Games', 'Goa', 'ONGC (Sports Quota)'])

if __name__ == '__main__':
    export_users()
    export_timetable()
    export_internships()
    export_competitions()
    export_aptitude()
    export_backlogs()
    export_sports()
    print(f"Exported successfully to {EXPORT_DIR}")
