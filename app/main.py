from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

DB = "/data/students.db"

def run_sql_query(sql , values=[], fetch = False):

    with sqlite3.connect(DB) as conn:
        conn.row_factory = sqlite3.Row
        result = conn.execute(sql, values)
        return [dict(row) for row in result.fetchall()] if fetch else result.lastrowid

run_sql_query("""CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY, name VARCHAR(100),
       email VARCHAR(100), course VARCHAR(100), status VARCHAR(100) default 'new' )""")

@app.get('/students')
def students():

    return jsonify(run_sql_query('SELECT * from students', fetch = True))                           

@app.post('/students')
def add_student():

    data = request.get_json()

    student_query = 'INSERT into students (name, email, course) VALUES (?,?,?)'

    student_id = run_sql_query(student_query, (data['name'], data['email'], data['course']))

    return {'id' : student_id, 'message' : 'student_created'}, 201

@app.patch('/students/<int:student_id>')
def update_student(student_id):
    status = (request.get_json(silent=True) or {}).get('status')
    if status not in ('new', 'contacted', 'enrolled'):
        return {'error': 'Invalid status'}, 400
    if not run_sql_query('SELECT * FROM students WHERE id=?', (student_id,), True):
        return {'error': 'Student not found'}, 404
    run_sql_query('UPDATE students SET status=? WHERE id=?', (status, student_id))
    return {'message': 'Status updated'}

@app.get('/stats')
def stats():
    return jsonify(run_sql_query('SELECT course, COUNT(*) AS total FROM students GROUP BY course', fetch=True))


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)