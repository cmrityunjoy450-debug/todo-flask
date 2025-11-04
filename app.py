from flask import Flask, render_template, request, redirect, url_for
import sqlite3
from datetime import datetime

app = Flask(__name__)

# ---------- HOME PAGE ----------
@app.route('/')
def home():
    return render_template('home.html')

# ---------- MAIN TODO PAGE ----------
@app.route('/start')
def start():
    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()
    cursor.execute('CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY, task TEXT, date TEXT, time TEXT)')
    conn.commit()
    cursor.execute('SELECT * FROM tasks ORDER BY date, time')
    tasks = cursor.fetchall()
    conn.close()

    now = datetime.now()
    current_date = now.strftime('%Y-%m-%d')
    current_time = now.strftime('%H:%M')
    tasks_sorted = []
    for row in tasks:
        id_, task, date_str, time_str = row
        overdue = (date_str < current_date) or (date_str == current_date and time_str < current_time)
        tasks_sorted.append((id_, task, date_str, time_str, overdue))

    return render_template('index.html', tasks=tasks_sorted)

# ---------- ADD TASK ----------
@app.route('/add', methods=['POST'])
def add_task():
    task = request.form['task']
    date_str = request.form['date']
    time_str = request.form['time']

    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO tasks (task, date, time) VALUES (?, ?, ?)', (task, date_str, time_str))
    conn.commit()
    conn.close()

    return redirect(url_for('start'))

# ---------- DELETE TASK ----------
@app.route('/delete/<int:task_id>')
def delete_task(task_id):
    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM tasks WHERE id=?', (task_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('start'))

if __name__ == '__main__':
    app.run(debug=True)
