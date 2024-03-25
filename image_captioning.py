import streamlit as st
from transformers import BlipForConditionalGeneration, BlipProcessor
import torch
from PIL import Image
import requests
from io import BytesIO
from torchvision import transforms
from user_history import store_user_history
from history_page import show_history_page
from gtts import gTTS
import pygame
import threading

# Function to load the BLIP model and processor
@st.cache_resource
def load_model():
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base").to(device)
    processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
    return model, processor, device

# Function to preprocess the image
def preprocess_image(image):
    image_for_model = image.resize((384, 384))
    transform = transforms.Compose([
        transforms.ToTensor(),
        transforms.Normalize((0.48145466, 0.4578275, 0.40821073), (0.26862954, 0.26130258, 0.27577711))
    ])
    image_for_model = transform(image_for_model)
    return image_for_model.unsqueeze(0)

# Function to generate the image caption and speak it
@st.cache_data
def generate_caption_and_speak(image):
    model, processor, device = load_model()
    image_preprocessed = preprocess_image(image).to(device)
    inputs = {"pixel_values": image_preprocessed}

    # Create a progress bar
    progress_bar = st.progress(0)
    status_text = st.empty()

    for i in range(100):
        # Update the progress bar with each new iteration
        progress_bar.progress(i + 1)
        status_text.text(f"Generating caption... {i + 1}%")

    output = model.generate(**inputs, max_length=50, no_repeat_ngram_size=2)
    caption = processor.decode(output[0], skip_special_tokens=True)

    # Speak the caption
    tts = gTTS(text=caption, lang='en')
    audio_bytes = BytesIO()
    tts.write_to_fp(audio_bytes)
    audio_bytes.seek(0)

    # Clear the progress bar and status text
    progress_bar.empty()
    status_text.empty()

    return caption, audio_bytes

# Initialize pygame mixer
pygame.mixer.init()

# Function to asynchronously play the audio
def play_audio(audio_bytes):
    pygame.mixer.music.load(audio_bytes)
    pygame.mixer.music.play()

def app(username):
    st.title(f"Welcome, {username}, to VisionWords!")
    st.sidebar.title("Navigation")
    page = st.sidebar.radio("Go to", ["Image Captioner", "User History"])

    if page == "Image Captioner":
        image_captioner_page(username)
    elif page == "User History":
        show_history_page(username)

def image_captioner_page(username):
    st.subheader("Image Captioner")
    st.write("Upload an image or provide an image URL to generate a caption.")

    upload_method = st.selectbox("Upload image via", ["File", "URL"])
    image = None

    if upload_method == "File":
        uploaded_file = st.file_uploader("Choose an image file", type=["jpg", "jpeg", "png"])
        if uploaded_file:
            image = Image.open(uploaded_file).convert("RGB")
            image = image.resize((512, 512))
    elif upload_method == "URL":
        url = st.text_input("Enter an image URL")
        if url:
            try:
                response = requests.get(url)
                image = Image.open(BytesIO(response.content)).convert("RGB")
                image = image.resize((512, 512))
            except Exception as e:
                st.error(f"Error loading image: {e}")

    if image:
        st.image(image, caption="Uploaded Image", use_column_width=True)
        if st.button("Generate Caption"):
            with st.spinner("Generating caption..."):
                caption, audio_bytes = generate_caption_and_speak(image)
                st.success(f"Caption: {caption}")
                threading.Thread(target=play_audio, args=(audio_bytes,)).start()
            store_user_history(username, image, caption)

    # Feedback section
    st.subheader("Share Your Feedback")
    feedback = st.text_area("We'd love to hear your thoughts! Please share your feedback.")

    rating = st.slider("How would you rate your experience?", min_value=1, max_value=5, value=3, step=1)

    submit_feedback = st.button("Submit Feedback")
    if submit_feedback:
        if feedback and rating:
            st.success(f"Thank you for your feedback! You rated your experience {rating}/5.")
            # Here, you can add code to store or process the feedback and rating
            feedback = ""  # Clear the feedback text after submission
        else:
            st.error("Please provide your feedback and rating before submitting.")

if __name__ == "__main__":
    username = "Demo User"  # Placeholder username for demonstration purposes
    app(username)
