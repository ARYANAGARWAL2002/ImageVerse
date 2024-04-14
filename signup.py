import streamlit as st
import database
import re

def load_css(file_name):
    with open(file_name, "r") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


def signup_page():
    load_css("style.css")
    st.title("Join Us")
    st.write("Create an account to enjoy our services.")

    with st.form(key='signup_form', clear_on_submit=False):
        st.subheader("Sign Up")

        username_regex = r'^[a-zA-Z0-9_]{3,15}$'
        password_regex = r'^(?=.*\d)(?=.*[a-z])(?=.*[A-Z])(?=.*[@#$!%^&+=]).{8,}$'

        username = st.text_input("Username", placeholder="Your username", help="This will be your unique identifier.")
        password = st.text_input("Password", type="password", placeholder="A password")
        confirm_password = st.text_input("Confirm Password", type="password", placeholder="Repeat your password")

        username_valid = re.match(username_regex, username) if username.strip() else None
        password_valid = re.match(password_regex, password) if password.strip() else None
        passwords_match = password == confirm_password if confirm_password.strip() else None

        if username and username_valid is None:
            st.warning("Username must be between 3 and 15 characters long and can only contain letters, numbers, and underscores.")

        if password_valid is None and password.strip():
            st.warning("Password must be at least 8 characters long and contain at least one uppercase letter, one lowercase letter, one digit, and one special character.")

        if passwords_match is False:
            st.warning("Passwords do not match.")

        if username.strip() == '' or password.strip() == '' or confirm_password.strip() == '':
            st.error("Please enter a username, password, and confirm password.")

        submitted = st.form_submit_button("Create Account")

        if submitted and username_valid is not None and password_valid and passwords_match:
            username = username.strip()
            password = password.strip()

            if not username or not password:
                st.error("Please enter a username and password.")
            elif database.add_user(username, password):
                st.success("You're all set! User registered successfully.")
            else:
                st.error("This username already exists. Please try another one.")

if __name__ == "__main__":
    signup_page()
