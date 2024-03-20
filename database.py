import sqlite3
import streamlit as st

a = '''
<style> #MainMenu {visibility: hidden;} footer {visibility: hidden;} </style>
'''

st.markdown(a, unsafe_allow_html=True)

# Create a connection pool
conn_pool = None

# Function to get a connection from the pool
@st.experimental_singleton
def get_connection():
    global conn_pool
    if conn_pool is None:
        conn_pool = sqlite3.connect('database.db', check_same_thread=False)
        conn_pool.row_factory = sqlite3.Row
        create_tables(conn_pool)
        add_users(conn_pool)
    return conn_pool

# Create the users table
def create_tables(conn):
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users
                 (username TEXT PRIMARY KEY, password TEXT)''')
    conn.commit()

# Add initial user data
def add_users(conn):
    c = conn.cursor()
    users = [
        ('user1', 'password1'),
        ('user2', 'password2'),
        # Add more users as needed
    ]
    c.executemany("INSERT INTO users VALUES (?, ?)", users)
    conn.commit()

# Authenticate user function
def authenticate_user(username, password):
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT password FROM users WHERE username = ?", (username,))
    result = c.fetchone()
    if result and result['password'] == password:
        return True
    return False

# Add new user function
def add_user(username, password):
    conn = get_connection()
    c = conn.cursor()
    try:
        c.execute("INSERT INTO users VALUES (?, ?)", (username, password))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False