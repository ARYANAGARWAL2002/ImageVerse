import streamlit as st
from PIL import Image
from pathlib import Path
import os
import pickle
import sqlite3
from io import BytesIO

HISTORY_DIR = "user_data"

def load_user_history(username):
    user_file = os.path.join(HISTORY_DIR, f"{username}_history.pkl")
    if os.path.exists(user_file):
        with open(user_file, "rb") as f:
            history = pickle.load(f)
        return history
    return []

def get_feature_captions(username):
    """Returns a list of (feature_used, caption) from the SQL table, ordered by timestamp ASC"""
    conn = sqlite3.connect("user_history.db")
    cursor = conn.cursor()
    cursor.execute("SELECT feature_used, caption FROM history WHERE username=? ORDER BY timestamp ASC", (username,))
    rows = cursor.fetchall()
    conn.close()
    return rows

def show_history_page(username):
    st.title(f"📂 {username}'s Activity History")
    st.write("Your activity is grouped by feature type:")

    image_caption_pairs = load_user_history(username)
    feature_caption_list = get_feature_captions(username)

    if not image_caption_pairs or not feature_caption_list:
        st.warning("No history found.")
        return

    # Segregate entries using most recent feature match
    captioner_entries = []
    ocr_entries = []
    compression_entries = []

    for (image_bytes, caption) in image_caption_pairs:
        # Get all matching feature entries for this caption
        matching_features = [f for f, c in feature_caption_list if c == caption]

        # Pick the most recent match (last in DB order)
        matched_feature = matching_features[-1] if matching_features else "Image Captioner"

        entry = {
            "image": Image.open(BytesIO(image_bytes)),
            "caption": caption
        }

        if matched_feature == "Image Captioner":
            captioner_entries.append(entry)
        elif matched_feature == "OCR":
            ocr_entries.append(entry)
        elif matched_feature == "Image Compression":
            compression_entries.append(entry)
        else:
            captioner_entries.append(entry)  # fallback

    def render_section(title, entries, show_caption=True):
        with st.expander(title, expanded=True):
            if entries:
                cols = st.columns(2)
                col_idx = 0
                for i, entry in enumerate(entries, 1):
                    with cols[col_idx]:
                        st.image(entry["image"], caption=f"Image {i}", use_column_width=True)
                        if show_caption:
                            st.markdown(f"**Caption:** {entry['caption']}")
                    col_idx = (col_idx + 1) % 2
            else:
                st.info("No entries yet.")

    # Render sections by feature
    render_section("🧠 Image Captioner", captioner_entries)
    render_section("🔍 OCR", ocr_entries)
    render_section("🗜️ Image Compression", compression_entries)

    st.markdown("""
        <style>
        .stExpander > div:first-child {
            background-color: #f0f2f6;
            padding: 6px 12px;
            border-radius: 6px;
            font-weight: 600;
        }
        </style>
    """, unsafe_allow_html=True)
