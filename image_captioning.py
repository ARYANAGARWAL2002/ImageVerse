import streamlit as st
from PIL import Image
import requests
from io import BytesIO
from torchvision import transforms
import pyttsx3
from user_database import store_user_history
from transformers import BlipForConditionalGeneration, BlipProcessor
import torch
import os

def load_model():
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base").to(device)
    processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
    return model, processor, device

def preprocess_image(image):
    image_for_model = image.resize((384, 384))
    transform = transforms.Compose([
        transforms.ToTensor(),
        transforms.Normalize((0.48145466, 0.4578275, 0.40821073), (0.26862954, 0.26130258, 0.27577711))
    ])
    image_for_model = transform(image_for_model)
    return image_for_model.unsqueeze(0)

def generate_caption(_image):
    model, processor, device = load_model()
    image_preprocessed = preprocess_image(_image).to(device)
    inputs = {"pixel_values": image_preprocessed}

    with st.spinner("Generating caption..."):
        output = model.generate(**inputs, max_length=50, no_repeat_ngram_size=2)
        caption = processor.decode(output[0], skip_special_tokens=True)

    return caption

def speak_caption(caption):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)  
    engine.say(caption)
    engine.runAndWait()

def save_feedback(username, feedback):
    feedback_file = "user_feedback.txt"
    with open(feedback_file, "a") as file:
        file.write(f"Username: {username}, Feedback: {feedback}\n")

def app(username):
    st.title(f"Welcome {username}")
    st.write("Upload an image or provide an image URL to generate a caption.")

    upload_method = st.selectbox("Upload image via", ["File", "URL"])
    image = None
    original_size = None

    if upload_method == "File":
        uploaded_file = st.file_uploader("Choose an image file", type=["jpg", "jpeg", "png"])
        if uploaded_file:
            try:
                if uploaded_file.type.startswith('image/'):
                    image = Image.open(uploaded_file).convert("RGB")
                    image = image.resize((512, 512))
                    original_size = len(uploaded_file.getvalue())  # Get original image size in bytes
                else:
                    st.error("Unsupported file type. Please upload an image file.")
            except Exception as e:
                st.error(f"Error loading image: {e}")

    elif upload_method == "URL":
        url = st.text_input("Enter an image URL")
        if url:
            try:
                response = requests.get(url)
                if response.status_code == 200 and 'image' in response.headers['Content-Type']:
                    image = Image.open(BytesIO(response.content)).convert("RGB")
                    image = image.resize((512, 512))
                    original_size = len(response.content)  # Approximate original size
                else:
                    st.error("Unsupported content type or bad status code.")
            except Exception as e:
                st.error(f"Error loading image: {e}")

    if image:
        st.image(image, caption="Image", use_column_width=True)

        if st.button("Generate Caption"):
            caption = generate_caption(image)
            st.success(f"Caption: {caption}")
            speak_caption(caption)

            # Temporary values — replace with real OCR/compression later
            ocr_text = "Not available"
            compressed_size = original_size  # You can update this if compression is applied

            store_user_history(
                username=username,
                image_obj=image,
                caption=caption,
                ocr_text=ocr_text,
                original_size=original_size,
                compressed_size=compressed_size
            )

        st.subheader("Share Your Feedback")
        feedback = st.text_area("Please share your feedback.")
        submit_feedback = st.button("Submit Feedback")
        if submit_feedback:
            if feedback:
                st.success("Thank you for your feedback!")
                save_feedback(username, feedback)
                feedback = ""
            else:
                st.error("Please provide your feedback before submitting.")

if __name__ == "__main__":
    app()
