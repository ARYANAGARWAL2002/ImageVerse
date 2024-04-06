import streamlit as st
from PIL import Image
from user_database import load_user_history
from user_database import store_user_history

def show_history_page(username):
    st.title(f"{username}'s Image Captioning History")
    st.write("Here you can review the images you've captioned and their generated captions.")

    user_history = load_user_history(username)

    if user_history:
        cols = st.columns(2)  # Display images in 2 columns
        col_idx = 0
        for i, (image_bytes, caption) in enumerate(user_history, start=1):
            image = Image.frombytes("RGB", (512, 512), image_bytes)
            image.thumbnail((300, 300))  # Resize the image to a maximum of 300x300 pixels
            with cols[col_idx]:
                st.subheader(f"Image {i}")
                st.image(image, caption=f"Caption: {caption}", use_column_width=True)
            col_idx = (col_idx + 1) % 2  # Alternate between columns
    else:
        st.warning("You don't have any history yet. Start captioning images to see them here!")

    st.markdown("""
        <style>
            .stSubheader {
                font-size: 16px;
                font-weight: bold;
                margin-bottom: 10px;
            }
            .stImage {
                margin-bottom: 10px;
            }
        </style>
    """, unsafe_allow_html=True)