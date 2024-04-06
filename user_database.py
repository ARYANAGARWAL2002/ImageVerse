import sqlite3
from pathlib import Path
import streamlit as st


db_path = Path(__file__).parent / "user_history.db"


conn = None

@st.cache_resource
def get_connection():
    global conn
    if not conn:
        conn = sqlite3.connect(str(db_path), check_same_thread=False)
        create_table()
    return conn


def store_user_history(username, image, caption):
    conn = get_connection()
    c = conn.cursor()
    c.execute("INSERT INTO user_history (username, image, caption) VALUES (?, ?, ?)",
              (username, image.tobytes(), caption))
    conn.commit()


def load_user_history(username):
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT image, caption FROM user_history WHERE username=?", (username,))
    user_history = c.fetchall()
    return user_history


def create_table():
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS user_history
                 (username TEXT, image BLOB, caption TEXT)""")
    conn.commit()


get_connection()