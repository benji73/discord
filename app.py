from flask import Flask, render_template
import sqlite3

app = Flask(__name__)
# Set a default value for the database
app.config.setdefault('DATABASE', 'videos.db')

def get_db_connection():
    conn = sqlite3.connect(app.config['DATABASE'])
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    videos = conn.execute('SELECT * FROM videos').fetchall()
    conn.close()
    return render_template('index.html', videos=videos)

if __name__ == '__main__':
    app.run(debug=True)
