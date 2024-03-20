import sqlite3
import streamlit as st


def create_tables():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()

    # Create the users table
    c.execute('''CREATE TABLE IF NOT EXISTS users
                 (username TEXT PRIMARY KEY, password TEXT)''')

    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_tables()