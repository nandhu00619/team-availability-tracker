from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import sqlite3

app = Flask(__name__, static_folder='.')
CORS(app)

DB_NAME = 'availability.db'

TEAM_MEMBERS = [
    {"name": "Alex Rivers", "role": "Senior Developer", "available": 1},
    {"name": "Samantha Chen", "role": "UX Designer", "available": 0},
    {"name": "Jordan Taylor", "role": "Project Manager", "available": 1},
    {"name": "Maria Garcia", "role": "Marketing Lead", "available": 0},
    {"name": "Chris Johnson", "role": "Backend Engineer", "available": 1},
    {"name": "Priya Patel", "role": "Data Analyst", "available": 1},
]

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS team (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            role TEXT NOT NULL,
            available INTEGER DEFAULT 1
        )
    ''')
    cursor.execute('SELECT COUNT(*) FROM team')
    if cursor.fetchone()[0] == 0:
        for member in TEAM_MEMBERS:
            cursor.execute(
                'INSERT INTO team (name, role, available) VALUES (?, ?, ?)',
                (member['name'], member['role'], member['available'])
            )
    conn.commit()
    conn.close()

def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/api/team', methods=['GET'])
def get_team():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM team ORDER BY name')
    members = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return jsonify(members)

@app.route('/api/toggle/<int:member_id>', methods=['POST'])
def toggle_availability(member_id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT available FROM team WHERE id = ?', (member_id,))
    row = cursor.fetchone()
    if not row:
        conn.close()
        return jsonify({'error': 'Member not found'}), 404
    new_status = 0 if row['available'] else 1
    cursor.execute('UPDATE team SET available = ? WHERE id = ?', (new_status, member_id))
    conn.commit()
    conn.close()
    return jsonify({'id': member_id, 'available': new_status})

if __name__ == '__main__':
    init_db()
    print("✅ Team Availability Tracker running at http://localhost:5000")
    app.run(debug=True, port=5000)
