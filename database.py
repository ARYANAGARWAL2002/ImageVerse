import sqlite3
import streamlit as st

# Adjusted to use st.cache_resource in newer versions of Streamlit
@st.cache_resource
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
    # Removed conn.close() as it's managed by Streamlit's caching.

def init_database():
    conn = get_connection()
    create_tables(conn)
    add_initial_users(conn)

# Streamlit app
def main():
    init_database()

    st.title("User Authentication")

    menu = ["Login", "Sign Up"]
    choice = st.sidebar.selectbox("Menu", menu)

    if choice == "Login":
        username = st.sidebar.text_input("Username")
        password = st.sidebar.text_input("Password", type="password")

        if st.sidebar.button("Login"):
            if authenticate_user(username, password):
                st.success(f"Welcome, {username}!")
            else:
                st.error("Invalid username or password")

    elif choice == "Sign Up":
        username = st.sidebar.text_input("Username")
        password = st.sidebar.text_input("Password", type="password")
        confirm_password = st.sidebar.text_input("Confirm Password", type="password")

        if st.sidebar.button("Sign Up"):
            if password != confirm_password:
                st.error("Passwords do not match")
            elif add_user(username, password):
                st.success("User registered successfully")
            else:
                st.error("Username already exists")

if __name__ == "__main__":
    main()
