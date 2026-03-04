from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Database connection
def get_db_connection():
    conn = sqlite3.connect('gym.db')
    conn.row_factory = sqlite3.Row
    return conn

# Create table
conn = get_db_connection()
conn.execute('''
CREATE TABLE IF NOT EXISTS members (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    phone TEXT,
    plan TEXT
)
''')
conn.commit()
conn.close()

@app.route('/')
def index():
    conn = get_db_connection()
    members = conn.execute('SELECT * FROM members').fetchall()
    conn.close()
    return render_template('index.html', members=members)

@app.route('/add', methods=('GET', 'POST'))
def add_member():
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        phone = request.form['phone']
        plan = request.form['plan']

        conn = get_db_connection()
        conn.execute(
            'INSERT INTO members (name, age, phone, plan) VALUES (?, ?, ?, ?)',
            (name, age, phone, plan)
        )
        conn.commit()
        conn.close()
        return redirect('/')

    return render_template('add_member.html')

@app.route('/delete/<int:id>')
def delete_member(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM members WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
