import streamlit as st
import database

a = '''
<style> #MainMenu {visibility: hidden;} footer {visibility: hidden;} </style>
'''

st.markdown(a, unsafe_allow_html=True)

def signup_page():
    with st.form("signup_form"):
        st.write("""
            <style>
            .stButton button {
                width: 100%;
                font-size: 16px;
            }
            </style>
        """, unsafe_allow_html=True)

        st.subheader("Sign Up")
        username = st.text_input("Username", key="signup_username_input")
        password = st.text_input("Password", type="password", key="signup_password_input")
        signup_button = st.form_submit_button("Sign Up")

        if signup_button:
            if database.add_user(username, password):
                st.success("Sign up successful!")
                return True
            else:
                st.error("Username already exists.")

    return False