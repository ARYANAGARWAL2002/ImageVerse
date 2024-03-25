import sqlite3
from pathlib import Path
import streamlit as st

# Create the database file if it doesn't exist
db_path = Path(__file__).parent / "user_history.db"

# Use Streamlit's context manager to create a thread-safe SQLite connection
conn = None

@st.experimental_singleton
def get_connection():
    global conn
    if not conn:
        conn = sqlite3.connect(str(db_path), check_same_thread=False)
        create_table()
    return conn

# Function to store user history
def store_user_history(username, image, caption):
    conn = get_connection()
    c = conn.cursor()
    c.execute("INSERT INTO user_history (username, image, caption) VALUES (?, ?, ?)",
              (username, image.tobytes(), caption))
    conn.commit()

# Function to load user history
def load_user_history(username):
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT image, caption FROM user_history WHERE username=?", (username,))
    user_history = c.fetchall()
    return user_history

# Create the user_history table if it doesn't exist
def create_table():
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS user_history
                 (username TEXT, image BLOB, caption TEXT)""")
    conn.commit()

# Call the get_connection function to create the connection and table
get_connection()