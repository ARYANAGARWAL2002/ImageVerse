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

        
        username_regex = r'^\[\\w\\d\_\]{3,15}$'
        username = st.text_input("Username", placeholder="Your username", help="This will be your unique identifier.")
        if not re.match(username_regex, username):
            st.warning("Username must be between 3 and 15 characters long and can only contain letters, numbers, and underscores.")

        password_regex = r'^(?=.*\d)(?=.*[a-z])(?=.*[A-Z])(?=.*[@#$!%^&+=]).{8,}$'
        password = st.text_input("Password", type="password", placeholder="A strong password")
        if not re.match(password_regex, password):
            st.warning("Password must be at least 8 characters long and contain at least one uppercase letter, one lowercase letter, one digit, and one special character.")

        confirm_password = st.text_input("Confirm Password", type="password", placeholder="Repeat your password")

      
        submitted = st.form_submit_button("Create Account")

      
        if submitted:
            username = username.strip()
            password = password.strip()

            if not username or not password:
                st.error("Please enter a username and password.")
            elif password != confirm_password:
                st.error("Passwords do not match.")
            elif database.add_user(username, password):
                st.success("You're all set! User registered successfully.")
                
            else:
                st.error("This username already exists. Please try another one.")


if __name__ == "__main__":
    signup_page()