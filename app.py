import streamlit as st


import login
import signup
import image_captioning

def main():
    st.set_page_config(page_title="Image Captioning", page_icon=":camera:", layout="wide")

    # Initialize session state variables
    if 'user_authenticated' not in st.session_state:
        st.session_state.user_authenticated = False
    if 'username' not in st.session_state:
        st.session_state.username = ''

    # Navigation
    if st.session_state.user_authenticated:
        image_captioning.app(st.session_state.username)
    else:
        with st.sidebar:
            auth_option = st.radio("Choose an option", ["Login", "Sign Up"])

        if auth_option == "Login":
            username = login.login_page()
            if username:  # Assuming login_page() returns the username on successful login
                st.session_state.user_authenticated = True
                st.session_state.username = username
                st.experimental_rerun()
        elif auth_option == "Sign Up":
            signup_successful = signup.signup_page()  # Assuming signup_page() returns True on successful signup
            if signup_successful:
                # Automatically log in users after signup
                st.session_state.user_authenticated = True
                st.experimental_rerun()

if __name__ == "__main__":
    main()
