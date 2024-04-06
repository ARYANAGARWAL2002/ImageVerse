import streamlit as st

def show_about_page():
    st.title("About ImageVerse")

    st.write("""
        <div style="text-align: justify;">
            <p>
                ImageVerse is a versatile image processing application designed to cater to a variety of needs, ranging from image captioning to OCR (Optical Character Recognition) and image compression. With its intuitive interface and powerful features, ImageVerse aims to streamline image-related tasks for both personal and professional use.
            </p>
        </div>
    """, unsafe_allow_html=True)

    st.header("Key Functionalities")

    with st.container():
        st.subheader("Image Captioner")
        st.write("""
            <div style="text-align: justify;">
                <p>
                    The Image Captioner feature leverages advanced computer vision and natural language processing techniques
                    to generate concise, human-readable captions that accurately describe the contents of an uploaded image.
                    This powerful tool can be applied in various domains, such as image annotation, accessibility, and content
                    analysis.
                </p>
            </div>
        """, unsafe_allow_html=True)

        st.subheader("User History")
        st.write("""
            <div style="text-align: justify;">
                <p>
                    The User History feature provides a convenient way for users to keep track of their past activities within
                    the application. It maintains a record of the images and captions generated, allowing users to revisit and
                    review their work seamlessly.
                </p>
            </div>
        """, unsafe_allow_html=True)

    with st.container():
        st.subheader("OCR (Optical Character Recognition)")
        st.write("""
            <div style="text-align: justify;">
                <p>
                    The OCR feature harnesses the power of optical character recognition technology to extract text from
                    uploaded images. This functionality is particularly useful for digitizing printed documents, extracting
                    information from signs or labels, and converting image-based text into editable formats.
                </p>
            </div>
        """, unsafe_allow_html=True)

        st.subheader("Image Compression")
        st.write("""
            <div style="text-align: justify;">
                <p>
                    The Image Compression feature allows users to reduce the file size of their images while maintaining
                    the desired quality. This feature is invaluable for optimizing storage space, improving upload and
                    download speeds, and ensuring efficient image handling across various applications.
                </p>
            </div>
        """, unsafe_allow_html=True)

    st.write("""
        <div style="text-align: center; margin-top: 20px;">
            <p>
                Visit the respective pages to explore these functionalities and unlock the full potential of ImageVerse.
            </p>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("""
        <style>
            .container {
                display: flex;
                flex-wrap: wrap;
                justify-content: space-between;
            }

            .container > div {
                flex: 0 0 48%;
                margin-bottom: 20px;
            }

            @media (max-width: 768px) {
                .container > div {
                    flex: 0 0 100%;
                }
            }
        </style>
    """, unsafe_allow_html=True)