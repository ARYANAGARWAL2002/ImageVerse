import streamlit as st
from transformers import BlipForConditionalGeneration, BlipProcessor
import torch
from PIL import Image
import requests
from io import BytesIO

@st.cache_resource
def load_model():
    print("Loading model...")
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base").to(device)
    processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
    print("Model loaded successfully!")
    return model, processor, device

def predict_step(image, model, processor, device):
    print("Generating caption...")
    inputs = processor(images=image, return_tensors="pt").to(device)
    output = model.generate(**inputs, max_length=50)
    caption = processor.decode(output[0], skip_special_tokens=True)
    print("Caption generated successfully!")
    return caption

def app(username):
    st.title(f"Welcome, {username}!")

    # Image upload section
    image = None
    upload_option = st.sidebar.radio("Upload Image", ["Upload from Computer", "Enter Image URL"])

    if upload_option == "Upload from Computer":
        uploaded_file = st.file_uploader("Choose an image", type=["jpg", "jpeg", "png"], accept_multiple_files=False)
        if uploaded_file is not None:
            image = Image.open(uploaded_file)

    elif upload_option == "Enter Image URL":
        image_url = st.text_input("Enter Image URL", "")
        if image_url:
            try:
                response = requests.get(image_url)
                image = Image.open(BytesIO(response.content))
            except Exception as e:
                st.error(f"Error loading image from URL: {e}")

    # Display uploaded image
    if image is not None:
        st.image(image, caption='Uploaded Image', use_column_width=True)

        progress_bar = st.progress(0)
        status_text = st.empty()
        status_text.text("Loading model...")

        model, processor, device = load_model()

        caption = predict_step(image, model, processor, device)

        status_text.text("Caption generated!")
        st.success(f"Caption: {caption}")

        # Feedback section
        st.header("Feedback")
        feedback_rating = st.slider("Rate your experience", min_value=1, max_value=5, value=3)
        feedback_text = st.text_area("Please provide your feedback:")

        if st.button("Submit Feedback"):
            if feedback_text or feedback_rating != 3:
                # You can add code here to handle the feedback submission
                # For example, you can send the feedback to an email or save it to a file
                st.success(f"Thank you for your feedback! Rating: {feedback_rating}")
            else:
                st.warning("Please enter some feedback or adjust the rating before submitting.")

    else:
        st.warning("Please upload an image or enter an image URL to generate a caption.")