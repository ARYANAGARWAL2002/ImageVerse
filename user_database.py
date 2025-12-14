import sqlite3
import os
import pickle
from pathlib import Path
from io import BytesIO
from PIL import Image
import streamlit as st

# Directory where user data (image + caption) will be stored
HISTORY_DIR = "user_data"
db_path = Path(__file__).parent / "user_history.db"
conn = None

@st.cache_resource
def get_connection():
    global conn
    if not conn:
        conn = sqlite3.connect(str(db_path), check_same_thread=False)
        create_table()
    return conn

def create_table():
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            feature_used TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            caption TEXT,
            ocr_text TEXT,
            original_size INTEGER,
            compressed_size INTEGER
        )
    """)
    conn.commit()

def load_user_history(username):
    user_file = os.path.join(HISTORY_DIR, f"{username}_history.pkl")
    if os.path.exists(user_file):
        with open(user_file, "rb") as f:
            history = pickle.load(f)
        return history
    return []

# ✅ Final version: now supports all analytics fields + feature type
def store_user_history(username, image_obj, caption, feature_used="Image Captioner", ocr_text=None, original_size=None, compressed_size=None):
    # Convert image to PNG bytes
    image_buffer = BytesIO()
    image_obj.save(image_buffer, format="PNG")
    image_bytes = image_buffer.getvalue()

    # Save to pickle file (for User History tab)
    os.makedirs(HISTORY_DIR, exist_ok=True)
    user_file = os.path.join(HISTORY_DIR, f"{username}_history.pkl")
    try:
        if os.path.exists(user_file):
            with open(user_file, "rb") as f:
                history = pickle.load(f)
        else:
            history = []
        history.append((image_bytes, caption))
        with open(user_file, "wb") as f:
            pickle.dump(history, f)
    except Exception as e:
        print(f"[Pickle Save Error] for {username}: {e}")

    # Save to SQLite for analytics
    try:
        conn = sqlite3.connect("user_history.db")
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT,
                feature_used TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                caption TEXT,
                ocr_text TEXT,
                original_size INTEGER,
                compressed_size INTEGER
            )
        """)
        cursor.execute("""
            INSERT INTO history (
                username, feature_used, caption, ocr_text, original_size, compressed_size
            ) VALUES (?, ?, ?, ?, ?, ?)
        """, (
            username,
            feature_used,
            caption,
            ocr_text,
            original_size,
            compressed_size
        ))
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"[DB Save Error] for {username}: {e}")
