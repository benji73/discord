import sqlite3

def init_db(db_name='videos.db'):
    conn = sqlite3.connect(db_name)
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS videos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                description TEXT,
                url TEXT
                )""")
    conn.commit()
    conn.close()

if __name__ == '__main__':
    init_db()
