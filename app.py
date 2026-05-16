#!/usr/bin/env python3
"""
Volunteer Matcher - A web-based tool for matching volunteers with local opportunities.
"""

import os
import sqlite3
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Mock data for offline testing
MOCK_VOLUNTEERS = [
    {"id": 1, "name": "Alice", "skills": "Teaching, Tutoring", "availability": "Weekends"},
    {"id": 2, "name": "Bob", "skills": "Construction, Carpentry", "availability": "Weekdays"},
    {"id": 3, "name": "Charlie", "skills": "Cooking, Food Prep", "availability": "Evenings"}
]

MOCK_OPPORTUNITIES = [
    {"id": 1, "title": "Food Bank Volunteer", "skills": "Cooking, Food Prep", "availability": "Evenings"},
    {"id": 2, "title": "Tutoring for Kids", "skills": "Teaching, Tutoring", "availability": "Weekends"},
    {"id": 3, "title": "Community Garden Build", "skills": "Construction, Carpentry", "availability": "Weekdays"}
]

# Initialize SQLite database
def init_db():
    conn = sqlite3.connect('volunteers.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS volunteers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            skills TEXT NOT NULL,
            availability TEXT NOT NULL
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS opportunities (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            skills TEXT NOT NULL,
            availability TEXT NOT NULL
        )
    ''')
    
    # Insert mock data
    for volunteer in MOCK_VOLUNTEERS:
        cursor.execute('''
            INSERT OR IGNORE INTO volunteers (id, name, skills, availability)
            VALUES (?, ?, ?, ?)
        ''', (volunteer["id"], volunteer["name"], volunteer["skills"], volunteer["availability"]))
    
    for opportunity in MOCK_OPPORTUNITIES:
        cursor.execute('''
            INSERT OR IGNORE INTO opportunities (id, title, skills, availability)
            VALUES (?, ?, ?, ?)
        ''', (opportunity["id"], opportunity["title"], opportunity["skills"], opportunity["availability"]))
    
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/match', methods=['POST'])
def match_volunteer():
    data = request.json
    skills = data.get('skills', 'Teaching, Tutoring')
    availability = data.get('availability', 'Weekends')
    
    # Fetch matching opportunities
    conn = sqlite3.connect('volunteers.db')
    cursor = conn.cursor()
    cursor.execute('''
        SELECT id, title, skills, availability FROM opportunities
        WHERE skills LIKE ? AND availability = ?
    ''', (f"%{skills}%", availability))
    opportunities = cursor.fetchall()
    conn.close()
    
    # Convert to list of dicts
    opportunities = [
        {
            "id": opp[0],
            "title": opp[1],
            "skills": opp[2],
            "availability": opp[3]
        }
        for opp in opportunities
    ]
    
    return jsonify({
        "opportunities": opportunities
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5012, debug=True)