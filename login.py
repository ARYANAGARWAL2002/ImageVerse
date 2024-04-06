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

    
    username_regex = r'^\[\w\d_\]{3,15}$'
    username = st.text_input("Username", placeholder="Your Username")
    if not re.match(username_regex, username):
        st.warning("Username must be between 3 and 15 characters long and can only contain letters, numbers, and underscores.")

    
    password_regex = r'^(?=.*\d)(?=.*[a-z])(?=.*[A-Z])(?=.*[@#$!%^&+=]).{8,}$'
    password = st.text_input("Password", type="password", placeholder="Your Password")
    if not re.match(password_regex, password):
        st.warning("Password must be at least 8 characters long and contain at least one uppercase letter, one lowercase letter, one digit, and one special character.")

   
    login_button = st.button("Login")

    if login_button:
        if not username or not password:
            st.error("Please enter both username and password.")
        elif database.authenticate_user(username, password):
            st.session_state.user_authenticated = True
            st.session_state.username = username
            st.rerun()
        else:
            st.error("Invalid username or password.")

if __name__ == "__main__":
    if 'user_authenticated' not in st.session_state:
        st.session_state.user_authenticated = False
    if 'username' not in st.session_state:
        st.session_state.username = ''

    login_page()