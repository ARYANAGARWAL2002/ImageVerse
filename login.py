import streamlit as st
import database
a = '''
<style> #MainMenu {visibility: hidden;} footer {visibility: hidden;} </style>
'''

st.markdown(a, unsafe_allow_html=True)
def login_page():
    with st.form("login_form"):
        st.write("""
            <style>
            .stButton button {
                width: 100%;
                font-size: 16px;
            }
            </style>
        """, unsafe_allow_html=True)

        st.subheader("Login")
        username = st.text_input("Username", key="username_input")
        password = st.text_input("Password", type="password", key="password_input")
        login_button = st.form_submit_button("Login")

        if login_button:
            if database.authenticate_user(username, password):
                st.success(f"Welcome, {username}!")
                return username
            else:
                st.error("Invalid username or password")

    return None