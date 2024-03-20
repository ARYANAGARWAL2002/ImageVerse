import streamlit as st
import login
import signup
import main_app

# Move this line to the top
st.set_page_config(page_title="Image Captioning", page_icon=":camera:", layout="wide")
a = '''
<style>
footer{
    visibility: hidden;
}
</style>
'''

st.markdown(a, unsafe_allow_html=True)
def main():
    # Check if the user is already logged in
    query_params = st.query_params
    if "username" in query_params:
        username = query_params["username"][0]
        main_app.app(username)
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
                    st.experimental_set_query_params(username=username)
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
                        st.experimental_set_query_params(username=username)
                        st.experimental_rerun()
                    else:
                        st.warning("Please log in to use the application.")

    # Feedback section
    st.sidebar.title("Feedback")
    feedback = st.sidebar.text_area("Please provide your feedback:")

    if st.sidebar.button("Submit Feedback"):
        if feedback:
            # You can add code here to handle the feedback submission
            # For example, you can send the feedback to an email or save it to a file
            st.success("Thank you for your feedback!")
        else:
            st.warning("Please enter some feedback before submitting.")

if __name__ == "__main__":
    main()