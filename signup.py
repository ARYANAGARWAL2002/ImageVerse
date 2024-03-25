import streamlit as st
import database

def load_css(file_name):
    with open(file_name, "r") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

def signup_page():
    load_css("style.css")
    
    st.title("Join Us")
    st.write("Create an account to enjoy our services.")

    # Create a form for the signup process
    with st.form(key='signup_form', clear_on_submit=False):
        st.subheader("Sign Up")

        # Using columns to separate the input fields for aesthetics
        col1, col2 = st.columns([3, 2])

        with col1:
            username = st.text_input("Username", placeholder="Your username", help="This will be your unique identifier.")
        
        with col2:
            st.write("")  # Just to align vertically with the password field

        password = st.text_input("Password", type="password", placeholder="A strong password")
        confirm_password = st.text_input("Confirm Password", type="password", placeholder="Repeat your password")

        # Submit button
        submitted = st.form_submit_button("Create Account")

        # Handling form submission
        if submitted:
            if password != confirm_password:
                st.error("Passwords do not match.")
            elif database.add_user(username, password):
                st.success("You're all set! User registered successfully.")
                # Redirect or further action can be added here
            else:
                st.error("This username already exists. Please try another one.")

# Ensure the function runs only when the script is executed directly
if __name__ == "__main__":
    signup_page()
