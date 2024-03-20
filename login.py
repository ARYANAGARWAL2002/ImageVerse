# login.py
import streamlit as st
import database

def login_page():
    st.subheader("Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    if st.button("Login"):
        if database.authenticate_user(username, password):
            st.success(f"Welcome, {username}!")
            return username
        else:
            st.error("Invalid username or password")
    return None

# signup.py
import streamlit as st
import database

def signup_page():
    st.subheader("Sign Up")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    confirm_password = st.text_input("Confirm Password", type="password")
    if st.button("Sign Up"):
        if password != confirm_password:
            st.error("Passwords do not match")
            return False
        elif database.add_user(username, password):
            st.success("User registered successfully")
            return True
        else:
            st.error("Username already exists")
            return False
    return False
