import sqlite3

def get_connection():
    return sqlite3.connect("database.db", check_same_thread=False)

def create_tables(conn):
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            password TEXT
        )
    """)
    conn.commit()

def add_initial_users(conn):
    cur = conn.cursor()
    users = [
        ('user1', 'password1'),
        ('user2', 'password2'),
    ]
    cur.executemany("INSERT OR IGNORE INTO users VALUES (?, ?)", users)
    conn.commit()

def authenticate_user(username, password):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT password FROM users WHERE username = ?", (username,))
    result = cur.fetchone()
    if result and result[0] == password:
        return True
    return False

def add_user(username, password):
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("INSERT INTO users VALUES (?, ?)", (username, password))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
