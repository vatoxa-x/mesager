import sqlite3
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Инициализация базы данных
def init_db():
    with sqlite3.connect('chat.db') as conn:
        conn.execute('CREATE TABLE IF NOT EXISTS messages (id INTEGER PRIMARY KEY, user TEXT, text TEXT)')

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        user = request.form.get('user') or 'Аноним'
        text = request.form.get('text')
        if text:
            with sqlite3.connect('chat.db') as conn:
                conn.execute('INSERT INTO messages (user, text) VALUES (?, ?)', (user, text))
        return redirect('/') # Перезагрузка, чтобы увидеть сообщение

    with sqlite3.connect('chat.db') as conn:
        messages = conn.execute('SELECT user, text FROM messages ORDER BY id DESC').fetchall()
    return render_template('index.html', messages=messages)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)