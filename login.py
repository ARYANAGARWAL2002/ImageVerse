import streamlit as st
import database
import re

def load_css(file_name):
    with open(file_name, "r") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

def login_page():
    load_css("style.css")
    st.title("Login")
    st.write("Welcome back! Please enter your credentials to continue.")

    username = st.text_input("Username", placeholder="Your Username")
    password = st.text_input("Password", type="password", placeholder="Your Password")

    login_button = st.button("Login")

    if login_button:
        username_regex = r'^\w{3,15}$'
        password_regex = r'^(?=.*\d)(?=.*[a-z])(?=.*[A-Z])(?=.*[@#$!%^&+=]).{8,}$'

        if not re.match(username_regex, username):
            st.warning("Username must be between 3 and 15 characters long and can only contain letters, numbers, and underscores.")
        elif not re.match(password_regex, password):
            st.warning("Password must be at least 8 characters long and contain at least one uppercase letter, one lowercase letter, one digit, and one special character.")
        else:
            if not username or not password:
                st.error("Please enter both username and password.")
            elif database.authenticate_user(username, password):
                st.session_state.user_authenticated = True
                st.session_state.username = username
                st.success("Login successful!")
                st.rerun()
            else:
                st.error("Invalid username or password.")

if __name__ == "__main__":
    if 'user_authenticated' not in st.session_state:
        st.session_state.user_authenticated = False
    if 'username' not in st.session_state:
        st.session_state.username = ''

    login_page()
