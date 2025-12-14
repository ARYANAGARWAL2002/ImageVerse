import streamlit as st
st.set_page_config(
        page_title="ImageVerse",
        page_icon="📷",  
        layout="wide",
        initial_sidebar_state="expanded"
    )

import login
import signup
import image_captioning
import user_history
import ocr
from image_compression import main as image_compression_main
import about
import data_analysis  # ✅ NEW: Import the data insights module


def main():
    
    if 'user_authenticated' not in st.session_state:
        st.session_state.user_authenticated = False
    if 'username' not in st.session_state:
        st.session_state.username = ''

    if st.session_state.user_authenticated:
        with st.sidebar:
            st.header(f"Welcome, {st.session_state.username}!")
            page = st.radio("Go to", [
                "Image Captioner", 
                "User History", 
                "OCR", 
                "Image Compression", 
                "Data Insights",  # ✅ NEW PAGE
                "About"
            ])

        if page == "Image Captioner":
            image_captioning.app(st.session_state.username)
        elif page == "User History":
            user_history.show_history_page(st.session_state.username)
        elif page == "OCR":
            ocr.ocr_app()
        elif page == "Image Compression":
            image_compression_main()
        elif page == "Data Insights":  # ✅ Page logic
            data_analysis.show_data_dashboard()
        elif page == "About":
            about.show_about_page()
    else:
        with st.sidebar:
            st.header("Authentication")
            auth_option = st.radio("Choose an option", ["Login", "Sign Up"])

        if auth_option == "Login":
            username = login.login_page()
            if username:
                st.session_state.user_authenticated = True
                st.session_state.username = username
                st.rerun()
        elif auth_option == "Sign Up":
            signup_successful = signup.signup_page()
            if signup_successful:
                st.session_state.user_authenticated = True
                st.rerun()

        st.markdown("""
            <style>
                .stSidebar .sidebar-content {
                    background-color: #F0F2F6;
                    padding: 20px;
                    border-radius: 8px;
                }
            </style>
        """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
