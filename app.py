import streamlit as st
st.cache_data.clear()
import login
import signup
import image_captioning

st.set_page_config(page_title="Image Captioning", page_icon=":camera:", layout="wide")

def main():
    # Check if the user is already logged in
    query_params = st.query_params
    if "username" in query_params:
        username = query_params["username"][0]
        image_captioning.app(username)
    else:
        # Create a container for the login/signup section
        auth_container = st.container()

        with auth_container:
            # Display login and signup options
            option = st.sidebar.radio("Select an option", ["Login", "Sign Up"])

            if option == "Login":
                username = login.login_page()
                if username:
                    # User logged in successfully, redirect to the main app page
                    st.query_params = {"username": [username]}
                    st.experimental_rerun()
                else:
                    st.warning("Please log in to use the application.")
            elif option == "Sign Up":
                signup_successful = signup.signup_page()
                if signup_successful:
                    # After successful signup, redirect to the login page
                    username = login.login_page()
                    if username:
                        # User logged in successfully, redirect to the main app page
                        st.query_params = {"username": [username]}
                        st.experimental_rerun()
                    else:
                        st.warning("Please log in to use the application.")

if __name__ == "__main__":
    main()