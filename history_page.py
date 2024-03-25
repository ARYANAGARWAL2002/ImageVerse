import streamlit as st
from user_history import load_user_history

def show_history_page(username):
    # Simplified title for the history page
    st.title(f"{username}'s History")

    history = load_user_history()
    user_history = history.get(username, [])

    if user_history:
        col1, col2 = st.columns(2)  # Adjust the number of columns as needed
        with col1:
            # Display user's image history in a smaller size
            for i, entry in enumerate(user_history):
                if i % 2 == 0:  # Display on the left column for even indices
                    st.image(entry["image"], caption=f"Caption: {entry['caption']}", width=250)
        with col2:
            for i, entry in enumerate(user_history):
                if i % 2 != 0:  # Display on the right column for odd indices
                    st.image(entry["image"], caption=f"Caption: {entry['caption']}", width=250)
    else:
        st.warning("You don't have any history yet.")
