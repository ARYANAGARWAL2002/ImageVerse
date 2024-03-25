import streamlit as st
import database

def load_css(file_name):
    with open(file_name, "r") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

def login_page():
    load_css("style.css")  # Use the same CSS file
    
    st.title("Login")
    st.write("Welcome back! Please enter your credentials to continue.")
    
    username = st.text_input("Username", placeholder="Your Username")
    password = st.text_input("Password", type="password", placeholder="Your Password")
    
    if st.button("Login"):
        if database.authenticate_user(username, password):
            st.session_state.user_authenticated = True
            st.session_state.username = username
            st.experimental_rerun()
        else:
            st.error("Invalid username or password")

if __name__ == "__main__":
    if 'user_authenticated' not in st.session_state:
        st.session_state.user_authenticated = False
    if 'username' not in st.session_state:
        st.session_state.username = ''
    login_page()
