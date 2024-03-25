import streamlit as st
from PIL import Image
from user_database import load_user_history

def show_history_page(username):
    st.title(f"{username}'s History")
    user_history = load_user_history(username)

    if user_history:
        col1, col2 = st.columns(2)

        with col1:
            for i, (image_bytes, caption) in enumerate(user_history):
                if i % 2 == 0:
                    image = Image.frombytes("RGB", (512, 512), image_bytes)
                    st.image(image, caption=f"Caption: {caption}", width=250)

        with col2:
            for i, (image_bytes, caption) in enumerate(user_history):
                if i % 2 != 0:
                    image = Image.frombytes("RGB", (512, 512), image_bytes)
                    st.image(image, caption=f"Caption: {caption}", width=250)
    else:
        st.warning("You don't have any history yet.")

from user_database import store_user_history